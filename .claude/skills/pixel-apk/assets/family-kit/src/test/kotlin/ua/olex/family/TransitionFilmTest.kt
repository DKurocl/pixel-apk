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
@Config(sdk = [35], qualifiers = "w360dp-h300dp-xxhdpi")
@GraphicsMode(GraphicsMode.Mode.NATIVE)
class TransitionFilmTest {
    @get:Rule val compose = createAndroidComposeRule<ComponentActivity>()
    private val probe = ua.olex.family.film.FilmProbe()
    private var pageColor = 0

    private fun scene(content: @Composable () -> Unit) {
        compose.mainClock.autoAdvance = false
        compose.setContent {
            FamilyTheme(dark = true) {
                pageColor = Surfaces.page.toArgb()
                CompositionLocalProvider(LocalMotionProbe provides probe, androidx.compose.material3.LocalContentColor provides MaterialTheme.colorScheme.onSurface) {
                    Box(Modifier.fillMaxSize().background(Surfaces.page)) { content() }
                }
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
                Box(Modifier.width(180.dp).testTag("bar")) {
                    FamilyNavBar(listOf(NavItem("Home", "home"), NavItem("Apps", "apps")), selected, { selected = it })
                }
            }
        }
        val page = region == "page"
        compose.film(FilmSpec("tab-" + region, if (page) "cut" else "move", if (page) 64 else 480,
            pageColor, region, listOf(region)), probe) { click("Apps") }
    }

    private fun click(label: String) {
        val action = compose.onNodeWithText(label).fetchSemanticsNode().config[SemanticsActions.OnClick].action
        compose.runOnUiThread { check(action?.invoke() == true) }
    }

    @Test fun tabPage() = tabs("page")
    @Test fun tabBar() = tabs("bar")

    private fun navigate(name: String) {
        val predictive = name.startsWith("predictive-")
        var finger = 0f
        var released = false
        var route by mutableStateOf(if (name == "page-forward") null else "Child")
        scene {
            if (predictive) probe.observe("gesture") { mapOf("input" to finger, "released" to if (released) 1 else 0) }
            PageHost(route, { null }, { if (it == null) 0 else 1 }, { route = null }) { key ->
                Column(Modifier.fillMaxSize().background(Surfaces.page).padding(16.dp)) {
                    Text(key ?: "Home", style = MaterialTheme.typography.titleLarge)
                    SwitchRow(RowPlace.Alone, key ?: "Root setting", "Allow notifications", key != null) {}
                    SwitchRow(RowPlace.Alone, if (key == null) "Sound" else "Vibration", "Use system settings", key == null) {}
                    SwitchRow(RowPlace.Alone, if (key == null) "Appearance" else "Dark theme", null, key != null) {}
                }
            }
        }
        val dispatcher = compose.activity.onBackPressedDispatcher
        val release: (Long) -> Unit = { time ->
            if (predictive && time in 16L..304L) compose.runOnUiThread {
                finger = time / 304f
                dispatcher.dispatchOnBackProgressed(BackEventCompat(180f * finger, 80f, finger, BackEventCompat.EDGE_LEFT))
            }
            if (predictive && time == 384L) compose.runOnUiThread {
                released = true
                if (name.endsWith("cancel")) dispatcher.dispatchOnBackCancelled() else dispatcher.onBackPressed()
            }
        }
        compose.film(FilmSpec(name, "move", if (predictive) 864 else 512, pageColor, overshoot = name.endsWith("cancel"), holds = if (predictive) listOf(320 to 400) else emptyList()), probe, release) {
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
            Box(Modifier.size(144.dp, 92.dp).testTag("fab-area").background(Surfaces.page).fabScroll(state)) {
                Box(Modifier.nestedScroll(remember { object : NestedScrollConnection {} }, dispatch)) {
                    FamilyFab("Add", Glyph.ADD, state, {})
                }
            }
        }
        compose.film(FilmSpec(if (expand) "fab-expand" else "fab-collapse", "move", 480, pageColor, region = "fab-area"), probe) {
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
        scene {
            Box(Modifier.width(180.dp)) {
                SwitchRow(RowPlace.Alone, "Alarm", null, on) { on = it }
                // Transparent fixed crop over the trailing switch. It does not intercept input.
                Spacer(Modifier.align(Alignment.CenterEnd).padding(end = 12.dp).size(60.dp, 44.dp).testTag("thumb"))
            }
        }
        compose.film(FilmSpec("switch-toggle", "move", 400, pageColor, "thumb"), probe) { click("Alarm") }
        check(on)
    }

    @Test fun symbolGesture() {
        var active by mutableStateOf(false)
        val icon = MorphIcons.of(MorphIcons.moving.sorted().first())
        check(icon.onMs > 0)
        scene { Box(Modifier.size(48.dp).testTag("symbol")) { MorphSymbol(icon, active, size = 48.dp) } }
        compose.film(FilmSpec("symbol-gesture", "move", icon.onMs + 80, pageColor, "symbol", overshoot = true), probe) {
            compose.runOnUiThread { active = true }
        }
    }

    private fun message(dismiss: Boolean) {
        val messages = Messages()
        scene {
            Box(Modifier.fillMaxSize()) {
                Spacer(Modifier.align(Alignment.BottomCenter).padding(bottom = 90.dp).fillMaxWidth().height(64.dp).testTag("message-area"))
                FamilyFab("Add", Glyph.ADD, rememberFabState(), {}, Modifier.align(Alignment.BottomEnd))
                MessageHost(messages, above = 90.dp, modifier = Modifier.align(Alignment.BottomCenter))
            }
        }
        if (dismiss) {
            compose.runOnUiThread { messages.show("Saved") }
            compose.mainClock.advanceTimeBy(400)
        }
        compose.film(FilmSpec(if (dismiss) "snackbar-out" else "snackbar-in", "move", 420, pageColor, "message-area"), probe) {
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
        scene { ConnectedChoice(listOf("One", "Two"), option, { option = it }, Modifier.testTag("choices")) }
        compose.film(FilmSpec("choice-change", "move", 420, pageColor, "choices"), probe) { click("Two") }
        check(option == 1)
    }

    @Test fun numberTick() {
        var number by mutableStateOf("19")
        scene { Box(Modifier.size(84.dp, 72.dp).testTag("digits")) { RollingNumber(number, MaterialTheme.typography.displayLarge) } }
        compose.film(FilmSpec("number-tick", "move", 420, pageColor, "digits", overshoot = true), probe) {
            compose.runOnUiThread { number = "20" }
        }
    }

    private fun loadFilm(refresh: Boolean) {
        var load by mutableStateOf<Load<String>>(if (refresh) Load.Ready("Cached") else Load.Loading)
        val messages = Messages()
        scene {
            LoadHost(load, messages, Modifier.size(144.dp, 64.dp).testTag("result-area"),
                skeleton = { Box(Modifier.padding(8.dp).size(80.dp, 24.dp).background(Surfaces.control)) },
                empty = { Text("No results") }) { title ->
                Text(title, Modifier.padding(8.dp), style = MaterialTheme.typography.titleLarge)
            }
        }
        val name = if (refresh) "load-refresh" else "load-first"
        compose.film(FilmSpec(name, if (refresh) "move" else "cut", if (refresh) 688 else 96, pageColor,
            region = "result-area", stable = listOf("result-area")), probe, atTime = { time ->
            if (refresh && time == 416L) compose.runOnUiThread { load = Load.Ready("Updated") }
        }) {
            compose.runOnUiThread { load = if (refresh) Load.Ready("Cached", refreshing = true) else Load.Ready("Updated") }
        }
    }

    @Test fun skeletonToContent() = loadFilm(false)
    @Test fun refreshContent() = loadFilm(true)

    @Test fun busyButton() {
        var busy by mutableStateOf(false)
        var glyph by mutableStateOf(Glyph.REFRESH)
        scene {
            Box(Modifier.size(118.dp, 56.dp).testTag("busy-area")) {
                FamilyButton("Save", {}, Modifier.testTag("action"), glyph = glyph, busy = busy)
            }
        }
        compose.film(FilmSpec("load-busy", "move", 688, pageColor, region = "busy-area",
            stable = listOf("action")), probe, atTime = { time ->
            if (time == 416L) compose.runOnUiThread { glyph = Glyph.CHECK; busy = false }
        }) { compose.runOnUiThread { busy = true } }
    }
}
