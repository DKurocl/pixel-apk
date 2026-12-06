package ua.olex.family

import androidx.activity.ComponentActivity
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.material3.Text
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.semantics.SemanticsActions
import androidx.compose.ui.unit.dp
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import ua.olex.family.film.FilmSpec
import ua.olex.family.film.film

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35], qualifiers = "w360dp-h300dp-mdpi")
@GraphicsMode(GraphicsMode.Mode.NATIVE)
class TransitionFilmTest {
    @get:Rule val compose = createAndroidComposeRule<ComponentActivity>()
    private var pageColor = 0

    private fun scene(content: @Composable () -> Unit) {
        compose.mainClock.autoAdvance = false
        compose.setContent {
            FamilyTheme(dark = false) {
                pageColor = Surfaces.page.toArgb()
                Box(Modifier.fillMaxSize().background(Surfaces.page)) { content() }
            }
        }
        compose.mainClock.advanceTimeBy(800)
    }

    private fun tabs(region: String) {
        var selected by mutableIntStateOf(0)
        scene {
            Column {
                Box(Modifier.weight(1f).fillMaxWidth().testTag("page")
                    .background(if (selected == 0) Color.White else Color.DarkGray)) {
                    Text(if (selected == 0) "First page" else "Second page")
                }
                Box(Modifier.fillMaxWidth().testTag("bar")) {
                    FamilyNavBar(listOf(NavItem("Home", "home"), NavItem("Apps", "apps")), selected, { selected = it })
                }
            }
        }
        val page = region == "page"
        compose.film(FilmSpec("tab-" + region, if (page) "cut" else "move", if (page) 64 else 480,
            pageColor, region, listOf(region))) { click("Apps") }
    }

    private fun click(label: String) {
        val action = compose.onNodeWithText(label).fetchSemanticsNode().config[SemanticsActions.OnClick].action
        compose.runOnUiThread { check(action?.invoke() == true) }
    }

    @Test fun tabPage() = tabs("page")
}
