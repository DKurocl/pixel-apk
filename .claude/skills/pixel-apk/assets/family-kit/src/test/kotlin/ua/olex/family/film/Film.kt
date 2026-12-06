package ua.olex.family.film

import android.graphics.Bitmap
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.junit4.ComposeTestRule
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.onRoot
import org.json.JSONArray
import org.json.JSONObject
import java.io.File

internal data class FilmSpec(
    val name: String,
    val kind: String,
    val settleMs: Int,
    val page: Int,
    val region: String? = null,
    val stable: List<String> = emptyList(),
    val overshoot: Boolean = false,
    val holds: List<Pair<Int, Int>> = emptyList(),
    val static: Boolean = false,
)

/** Capture a settled reference, a sampled action and an independent final reference. */
internal fun ComposeTestRule.film(spec: FilmSpec, atTime: (Long) -> Unit = {}, trigger: () -> Unit) {
    require(spec.kind in listOf("cut", "move") && spec.settleMs > 0)
    require(!mainClock.autoAdvance)
    val folder = File("build/reports/film", spec.name).apply { mkdirs() }
    val target = spec.region?.let { onNodeWithTag(it, useUnmergedTree = true) } ?: onRoot()
    fun capture(name: String) {
        val time = mainClock.currentTime
        val root = onRoot().captureToImage().asAndroidBitmap()
        val bitmap = if (spec.region == null) root else {
            val rect = target.fetchSemanticsNode().boundsInRoot
            val x = rect.left.toInt().coerceIn(0, root.width - 1)
            val y = rect.top.toInt().coerceIn(0, root.height - 1)
            Bitmap.createBitmap(root, x, y, (rect.right.toInt() - x).coerceIn(1, root.width - x),
                (rect.bottom.toInt() - y).coerceIn(1, root.height - y))
        }
        check(mainClock.currentTime == time) { "Capture advanced the calibrated clock" }
        folder.resolve(name).outputStream().use { check(bitmap.compress(Bitmap.CompressFormat.PNG, 100, it)) }
    }
    capture("before.png")
    mainClock.advanceTimeByFrame()
    val origin = mainClock.currentTime
    val frames = JSONArray()
    fun record() {
        val index = frames.length()
        val bounds = JSONObject()
        for (tag in spec.stable) {
            val box = onNodeWithTag(tag, useUnmergedTree = true).fetchSemanticsNode().boundsInRoot
            bounds.put(tag, JSONArray(listOf(box.left, box.top, box.right, box.bottom)))
        }
        frames.put(JSONObject().put("index", index).put("t_ms", mainClock.currentTime - origin).put("bounds", bounds))
        capture(index.toString().padStart(4, '0') + ".png")
    }
    record()
    trigger()
    check(mainClock.currentTime == origin) { "Trigger consumed virtual frames" }
    do {
        mainClock.advanceTimeByFrame()
        record()
        atTime(mainClock.currentTime - origin)
    } while (mainClock.currentTime - origin < spec.settleMs + 32)
    mainClock.advanceTimeBy(160)
    capture("after.png")
    val rgb = listOf(16, 8, 0).map { spec.page ushr it and 255 }
    val metadata = JSONObject().put("name", spec.name).put("kind", spec.kind)
        .put("settle_ms", spec.settleMs).put("overshoot", spec.overshoot)
        .put("holds", JSONArray(spec.holds.map { (a, b) -> JSONArray(listOf(a, b)) })).put("static", spec.static)
        .put("region", spec.region ?: "page").put("density", density.density.toDouble()).put("page", JSONArray(rgb)).put("stable", JSONArray(spec.stable))
    folder.resolve("frames.json").writeText(frames.toString(2))
    folder.resolve("spec.json").writeText(metadata.toString(2))
}
