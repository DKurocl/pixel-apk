package ua.olex.lab

import android.graphics.Bitmap
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.unit.dp
import java.io.File
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import ua.olex.family.*

/** Render shipping parts at the physical reference's width, density and font scale. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35], qualifiers = "w448dp-h850dp-xxhdpi")
@GraphicsMode(GraphicsMode.Mode.NATIVE)
class StaticReferenceTest {
    @get:Rule val compose = createComposeRule()

    private fun render(name: String, content: @Composable () -> Unit) {
        compose.setContent {
            check(LocalDensity.current.density == 3f && LocalDensity.current.fontScale == 1f)
            FamilyTheme(dark = true) {
                Box(Modifier.fillMaxSize().background(Surfaces.page)) { content() }
            }
        }
        compose.waitForIdle()
        val bitmap = compose.onRoot().captureToImage().asAndroidBitmap()
        check(bitmap.width == 1344)
        val out = File("build/reports/lab/pixel-parts").apply { mkdirs() }
        out.resolve("$name.png").outputStream().use { check(bitmap.compress(Bitmap.CompressFormat.PNG, 100, it)) }
    }

    @Test fun groupedRows() = render("rows") {
        Column(Modifier.fillMaxWidth().padding(horizontal = UiTokens.pageGutter, vertical = 16.dp),
            verticalArrangement = Arrangement.spacedBy(UiTokens.rowGap)) {
            FamilyRow(RowPlace(true, false), "Display", "Brightness and colour")
            FamilyRow(RowPlace(false, false), "Sound", "Playback volume")
            FamilyRow(RowPlace(false, true), "Appearance", "System default")
        }
    }

    @Test fun switches() = render("switches") {
        Column(Modifier.fillMaxWidth().padding(16.dp), verticalArrangement = Arrangement.spacedBy(UiTokens.rowGap)) {
            SwitchRow(RowPlace(true, false), "Automatic mode", "Use the device preference when the display changes", false) {}
            SwitchRow(RowPlace(false, true), "Reminders", "Notify when the next interval begins", true) {}
        }
    }

    @Test fun card() = render("card") {
        Box(Modifier.fillMaxWidth().padding(16.dp)) {
            HeroCard(container = Surfaces.card) { Text("Timer", style = MaterialTheme.typography.titleLarge) }
        }
    }

    private fun bar(name: String, index: Int) = render(name) {
        FamilyNavBar(listOf(NavItem("Alarm", "alarm"), NavItem("World", "language"), NavItem("Timers", "hourglass_empty"),
            NavItem("Watch", "timer"), NavItem("Night", "bedtime")), index, {})
    }

    @Test fun worldBar() = bar("world", 1)
    @Test fun timerBar() = bar("timer", 2)
    @Test fun stopwatchBar() = bar("stopwatch", 3)

    @Test fun search() = render("search") {
        DirectorySearch("Search settings", "", false, {}, {}, {}, Modifier.padding(16.dp))
    }

    @Test fun dialog() = render("dialog") {
        val style = contentTopics().single { it.id == "dialog" }.variants[1]
        Box(Modifier.fillMaxWidth().padding(24.dp)) { style.content(TuneValues(emptyMap())) }
    }

    @Test fun sheet() = render("sheet") {
        val style = contentTopics().single { it.id == "sheet" }.variants.first()
        Box(Modifier.fillMaxSize().background(androidx.compose.ui.graphics.Color.Black).padding(top = 16.dp)) { style.content(TuneValues(emptyMap())) }
    }

    @Test fun action() = render("action") {
        FamilyIconFab("Add", Glyph.ADD, {})
    }
}
