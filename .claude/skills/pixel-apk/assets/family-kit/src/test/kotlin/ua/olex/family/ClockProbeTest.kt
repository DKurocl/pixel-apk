package ua.olex.family

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color as AndroidColor
import androidx.activity.ComponentActivity
import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas as ComposeCanvas
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onRoot
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import java.io.File
import kotlin.math.roundToInt

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35], qualifiers = "w500dp-h140dp-mdpi")
@GraphicsMode(GraphicsMode.Mode.NATIVE)
class ClockProbeTest {
    @get:Rule val compose = createAndroidComposeRule<ComponentActivity>()

    @Test fun measureCaptureShift() {
        var trial by mutableIntStateOf(0)
        var width = 0f
        compose.mainClock.autoAdvance = false
        compose.setContent {
            val progress = remember { Animatable(0f) }
            LaunchedEffect(trial) {
                progress.snapTo(0f)
                progress.animateTo(1f, tween(1000, easing = LinearEasing))
            }
            ComposeCanvas(Modifier.fillMaxSize()) {
                width = size.width
                drawRect(Color.Black)
                drawRect(Color.Magenta, size = Size(width * progress.value, size.height))
            }
        }
        val table = mutableListOf("method,requested_ms,repeat,clock_step_ms,clock_capture_ms,pixel_step_ms")
        fun grab(method: String): Bitmap {
            if (method == "compose") return compose.onRoot().captureToImage().asAndroidBitmap()
            return compose.runOnUiThread {
                val view = compose.activity.window.decorView
                Bitmap.createBitmap(view.width, view.height, Bitmap.Config.ARGB_8888).also { view.draw(Canvas(it)) }
            }
        }
        fun elapsed(image: Bitmap): Int {
            val pixels = IntArray(image.width)
            image.getPixels(pixels, 0, image.width, 0, image.height / 2, image.width, 1)
            val ink = pixels.count { it == AndroidColor.MAGENTA }
            assertTrue("Bar missing in calibration image", ink > 0 && width > 0)
            return (1000 * ink / width).roundToInt()
        }
        for (method in listOf("compose", "decor")) for (step in listOf(0L, 8L, 16L, 33L)) {
            compose.runOnUiThread { trial++ }
            compose.mainClock.advanceTimeBy(128)
            var previous = elapsed(grab(method))
            repeat(3) { index ->
                val start = compose.mainClock.currentTime
                if (step > 0) compose.mainClock.advanceTimeBy(step)
                val advanced = compose.mainClock.currentTime
                val pixel = elapsed(grab(method))
                val row = listOf(method, step, index, advanced - start, compose.mainClock.currentTime - advanced, pixel - previous).joinToString(",")
                println("CLOCK_PROBE $row")
                table += row
                previous = pixel
            }
        }
        File("build/reports/film/calibration.csv").apply {
            parentFile.mkdirs()
            writeText(table.joinToString("\n", postfix = "\n"))
        }
    }
}
