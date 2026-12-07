package ua.olex.lab

import android.content.Intent
import android.os.Bundle
import android.os.SystemClock
import android.view.WindowManager
import androidx.activity.BackEventCompat
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import kotlinx.coroutines.delay
import ua.olex.family.*

/** A debug-only staging activity. A second singleTop intent plays the prepared scene. */
class BlindSceneActivity : ComponentActivity() {
    private var take by mutableIntStateOf(0)
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
        val scene = intent.getStringExtra("scene") ?: "open"
        setContent { FamilyTheme(dark = true) { Scene(scene) } }
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        if (intent.getBooleanExtra("play", false)) take++
    }

    private fun gesture(progress: Float) = BackEventCompat(
        resources.displayMetrics.widthPixels * (1f - .55f * progress),
        resources.displayMetrics.heightPixels * .5f, progress,
        BackEventCompat.EDGE_RIGHT, SystemClock.uptimeMillis()
    )

    @Composable
    private fun Scene(scene: String) {
        var route by remember { mutableStateOf(if (scene in setOf("back", "cancel")) "detail" else null) }
        var shown by remember { mutableStateOf(false) }
        val messages = remember { Messages() }
        val reveal = remember { RevealState(0f) }
        LaunchedEffect(scene) {
            if (scene == "cancel") {
                delay(350)
                onBackPressedDispatcher.dispatchOnBackStarted(gesture(0f))
                repeat(24) { withFrameNanos {}; onBackPressedDispatcher.dispatchOnBackProgressed(gesture((it+1)/24f)) }
            }
        }
        LaunchedEffect(take) {
            if (take == 0) return@LaunchedEffect
            when (scene) {
                "open" -> route = "detail"
                "cancel" -> onBackPressedDispatcher.dispatchOnBackCancelled()
                "back" -> {
                    onBackPressedDispatcher.dispatchOnBackStarted(gesture(0f))
                    repeat(4) { withFrameNanos {}; onBackPressedDispatcher.dispatchOnBackProgressed(gesture((it + 1) * .017f)) }
                    onBackPressedDispatcher.onBackPressed()
                }
                "snack" -> messages.show("Alarm deleted", "Undo") {}
                "launch" -> SplashHandoff.revealContent(reveal)
                else -> shown = true
            }
        }
        Box(Modifier.fillMaxSize().background(Surfaces.page)) {
            when (scene) {
                "open", "back", "cancel" -> PageHost(route, { null }, { if (it == null) 0 else 1 },
                    { route = null }, Modifier.fillMaxSize()) { page ->
                    val title = when (scene) {
                        "open" -> if (page == null) "Network and Internet" else "Adaptive connectivity"
                        "back" -> if (page == null) "Network and Internet" else "Internet"
                        else -> if (page == null) "Settings" else "Apps"
                    }
                    val rows = when (title) {
                        "Apps" -> listOf("Recently opened apps", "Files", "Google", "See all apps", "Default apps")
                        "Adaptive connectivity" -> listOf("Auto-switch to mobile network", "Optimise network for battery life")
                        "Internet" -> listOf("Mobile data", "Wi-Fi", "Use Wi-Fi")
                        else -> listOf("Internet", "SIMs", "Aeroplane mode", "Hotspot and tethering", "Data Saver", "VPN", "Private DNS", "Adaptive connectivity")
                    }
                    PageScaffold(title, {}) {
                        Column(verticalArrangement = Arrangement.spacedBy(UiTokens.rowGap)) {
                            rows.forEachIndexed { i, name -> FamilyRow(RowPlace(i == 0, i == rows.lastIndex), name, null) {} }
                        }
                    }
                }
                "tab" -> Box(Modifier.align(Alignment.BottomCenter)) {
                    FamilyNavBar(listOf(NavItem("Alarms", "alarm"), NavItem("World clock", "language"),
                        NavItem("Timers", "hourglass_empty"), NavItem("Stopwatch", "timer"), NavItem("Bedtime", "bedtime")),
                        if (shown) 1 else 0, {})
                }
                "switch" -> Box(Modifier.align(Alignment.Center).fillMaxWidth().padding(horizontal = 16.dp)) {
                    SwitchRow(RowPlace.Alone, "Always-on display", null, !shown) {}
                }
                "menu" -> Box(Modifier.align(Alignment.TopEnd).statusBarsPadding().padding(top = 12.dp, end = 12.dp)) {
                    Box(Modifier.size(48.dp))
                    FamilyMenu(shown, {}, listOf("Clear history", "Choose theme", "Privacy Policy", "Send feedback", "Help")) {}
                }
                "dialog" -> if (shown) FamilyDialog("Select Private DNS Mode", {}, {
                    FamilyButton("Save", {})
                }, { FamilyButton("Cancel", {}, kind = ButtonKind.TEXT) }) {
                    Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                        listOf("Off", "Automatic", "Private DNS provider hostname").forEachIndexed { i, s ->
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                androidx.compose.material3.RadioButton(selected = i == 1, onClick = null)
                                Spacer(Modifier.width(12.dp))
                                Text(s)
                            }
                        }
                    }
                }
                "snack" -> MessageHost(messages, modifier = Modifier.align(Alignment.BottomCenter).padding(bottom = 174.dp))
                "expand" -> if (shown) FamilyEditorSheet({}) {
                    Column(Modifier.fillMaxWidth().fillMaxHeight(.65f).padding(horizontal = 24.dp)) {
                        Text("08:30", style = MaterialTheme.typography.displayMedium)
                        Text("Upcoming alarm")
                    }
                }
                "launch" -> Box(Modifier.fillMaxSize().splashReveal(reveal)) {
                    PageScaffold("Alarms", null) {}
                }
            }
        }
    }
}
