package ua.olex.family

import androidx.activity.ComponentActivity
import androidx.activity.BackEventCompat
import androidx.compose.material3.MaterialTheme
import androidx.compose.ui.Alignment
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.input.nestedscroll.*
import androidx.compose.ui.test.SemanticsMatcher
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
    @Test fun tabBar() = tabs("bar")

    private fun navigate(name: String) {
        val predictive = name.startsWith("predictive-")
        var route by mutableStateOf(if (name == "page-forward") null else "Child")
        scene {
            PageHost(route, { null }, { if (it == null) 0 else 1 }, { route = null }) { key ->
                Column(Modifier.fillMaxSize().background(Surfaces.page).padding(16.dp)) {
                    Text(key ?: "Home", style = MaterialTheme.typography.titleLarge)
                    SwitchRow(RowPlace.Alone, key ?: "Root setting", null, key != null) {}
                }
            }
        }
        val dispatcher = compose.activity.onBackPressedDispatcher
        val release: (Long) -> Unit = { time ->
            if (predictive && time == 32L) compose.runOnUiThread {
                dispatcher.dispatchOnBackProgressed(BackEventCompat(20f, 80f, 0.3f, BackEventCompat.EDGE_LEFT))
            }
            if (predictive && time == 112L) compose.runOnUiThread {
                if (name.endsWith("cancel")) dispatcher.dispatchOnBackCancelled() else dispatcher.onBackPressed()
            }
        }
        compose.film(FilmSpec(name, "move", 512, pageColor, overshoot = name.endsWith("cancel")), release) {
            compose.runOnUiThread {
                if (predictive) dispatcher.dispatchOnBackStarted(BackEventCompat(0f, 80f, 0f, BackEventCompat.EDGE_LEFT))
                else route = if (name == "page-forward") "Child" else null
            }
        }
        check((route == null) == (name == "page-back" || name.endsWith("commit")))
    }

    @Test fun pageForward() = navigate("page-forward")
    @Test fun pageBack() = navigate("page-back")
    @Test fun predictiveCommit() = navigate("predictive-back-commit")
    @Test fun predictiveCancel() = navigate("predictive-back-cancel")

    private fun fab(expand: Boolean) {
        val state = FabState().apply { expanded = !expand }
        val dispatch = NestedScrollDispatcher()
        scene {
            Box(Modifier.fillMaxSize().fabScroll(state)) {
                Box(Modifier.nestedScroll(remember { object : NestedScrollConnection {} }, dispatch)) {
                    FamilyFab("Add", Glyph.ADD, state, {})
                }
            }
        }
        compose.film(FilmSpec(if (expand) "fab-expand" else "fab-collapse", "move", 480, pageColor)) {
            compose.runOnUiThread {
                dispatch.dispatchPreScroll(Offset(0f, if (expand) 24f else -24f), NestedScrollSource.UserInput)
            }
        }
        check(state.expanded == expand)
    }

    @Test fun fabCollapse() = fab(false)
    @Test fun fabExpand() = fab(true)

    @Test fun switchToggle() {
        var on by mutableStateOf(false)
        scene { SwitchRow(RowPlace.Alone, "Alarm", null, on) { on = it } }
        compose.film(FilmSpec("switch-toggle", "move", 400, pageColor)) { click("Alarm") }
        check(on)
    }

    @Test fun symbolGesture() {
        var active by mutableStateOf(false)
        val icon = MorphIcons.of(MorphIcons.moving.sorted().first())
        check(icon.onMs > 0)
        scene { MorphSymbol(icon, active, size = 48.dp) }
        compose.film(FilmSpec("symbol-gesture", "move", icon.onMs + 80, pageColor, overshoot = true)) {
            compose.runOnUiThread { active = true }
        }
    }

    private fun message(dismiss: Boolean) {
        val messages = Messages()
        scene {
            Box(Modifier.fillMaxSize()) {
                FamilyFab("Add", Glyph.ADD, rememberFabState(), {}, Modifier.align(Alignment.BottomEnd))
                MessageHost(messages, above = 90.dp, modifier = Modifier.align(Alignment.BottomCenter))
            }
        }
        if (dismiss) {
            compose.runOnUiThread { messages.show("Saved") }
            compose.mainClock.advanceTimeBy(400)
        }
        compose.film(FilmSpec(if (dismiss) "snackbar-out" else "snackbar-in", "move", 420, pageColor)) {
            if (dismiss) {
                val action = compose.onNode(SemanticsMatcher.keyIsDefined(SemanticsActions.Dismiss))
                    .fetchSemanticsNode().config[SemanticsActions.Dismiss].action
                compose.runOnUiThread { check(action?.invoke() == true) }
            } else compose.runOnUiThread { messages.show("Saved") }
        }
    }

    @Test fun snackbarIn() = message(false)
    @Test fun snackbarOut() = message(true)

    @Test fun choiceChange() {
        var option by mutableIntStateOf(0)
        scene { ConnectedChoice(listOf("One", "Two"), option, { option = it }) }
        compose.film(FilmSpec("choice-change", "move", 420, pageColor)) { click("Two") }
        check(option == 1)
    }

    @Test fun numberTick() {
        var number by mutableStateOf("19")
        scene { RollingNumber(number, MaterialTheme.typography.displayLarge) }
        compose.film(FilmSpec("number-tick", "move", 420, pageColor, overshoot = true)) {
            compose.runOnUiThread { number = "20" }
        }
    }
}
