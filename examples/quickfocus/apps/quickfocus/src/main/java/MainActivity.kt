package dkurocl.quickfocus

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.repeatOnLifecycle
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        val store = FocusStore(this)
        setContent {
            val colors = if (isSystemInDarkTheme()) dynamicDarkColorScheme(this)
                else dynamicLightColorScheme(this)
            var remaining by remember { mutableLongStateOf(store.remaining()) }
            val scope = rememberCoroutineScope()
            LaunchedEffect(Unit) {
                lifecycle.repeatOnLifecycle(Lifecycle.State.STARTED) {
                    while (true) {
                        remaining = store.remaining()
                        delay(if (remaining > 0) 250 else 1_000)
                    }
                }
            }
            MaterialExpressiveTheme(colorScheme = colors) {
                Surface(Modifier.fillMaxSize()) {
                    Column(
                        Modifier.safeDrawingPadding().verticalScroll(rememberScrollState()).padding(24.dp),
                        horizontalAlignment = Alignment.Start,
                        verticalArrangement = Arrangement.spacedBy(16.dp)
                    ) {
                        Text("QuickFocus", style = MaterialTheme.typography.headlineMedium)
                        Text(countdown(if (remaining > 0) remaining else SESSION_MS),
                            style = MaterialTheme.typography.displayLarge.copy(fontFeatureSettings = "tnum"))
                        Button(onClick = {
                            store.toggle()
                            remaining = store.remaining()
                            scope.launch { refreshWidgets(applicationContext) }
                        }) { Text(if (remaining > 0) "Cancel focus" else "Start focus") }
                    }
                }
            }
        }
    }
}
