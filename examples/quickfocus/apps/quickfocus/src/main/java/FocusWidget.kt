package dkurocl.quickfocus

import android.content.Context
import androidx.compose.runtime.Composable
import androidx.compose.ui.unit.dp
import androidx.glance.GlanceId
import androidx.glance.GlanceModifier
import androidx.glance.GlanceTheme
import androidx.glance.currentState
import androidx.glance.action.clickable
import androidx.glance.appwidget.GlanceAppWidget
import androidx.glance.appwidget.GlanceAppWidgetReceiver
import androidx.glance.appwidget.GlanceAppWidgetManager
import androidx.glance.appwidget.action.actionStartActivity
import androidx.glance.appwidget.appWidgetBackground
import androidx.glance.appwidget.provideContent
import androidx.glance.appwidget.state.updateAppWidgetState
import androidx.glance.background
import androidx.glance.layout.Column
import androidx.glance.layout.fillMaxSize
import androidx.glance.layout.padding
import androidx.glance.text.Text
import androidx.glance.text.TextStyle
import androidx.datastore.preferences.core.longPreferencesKey
import android.os.SystemClock
import java.text.DateFormat
import java.util.Date

class FocusWidget : GlanceAppWidget() {
    override suspend fun provideGlance(context: Context, id: GlanceId) {
        provideContent {
            currentState(widgetRefresh)
            val remaining = FocusStore(context).remaining()
            val label = if (remaining > 0) {
                "Ends at " + DateFormat.getTimeInstance(DateFormat.SHORT)
                    .format(Date(System.currentTimeMillis() + remaining))
            } else {
                "Ready"
            }
            GlanceTheme { FocusWidgetContent(label) }
        }
    }
}

private val widgetRefresh = longPreferencesKey("refresh")

internal suspend fun refreshWidgets(context: Context) {
    val widget = FocusWidget()
    GlanceAppWidgetManager(context).getGlanceIds(FocusWidget::class.java).forEach { id ->
        updateAppWidgetState(context, id) { it[widgetRefresh] = SystemClock.elapsedRealtimeNanos() }
        widget.update(context, id)
    }
}

@Composable
private fun FocusWidgetContent(label: String) {
    Column(
        GlanceModifier.fillMaxSize().appWidgetBackground()
            .background(GlanceTheme.colors.widgetBackground)
            .clickable(actionStartActivity<MainActivity>()).padding(12.dp)
    ) {
        val style = TextStyle(color = GlanceTheme.colors.onSurface)
        Text("Focus 25 min", style = style)
        Text(label, style = style)
    }
}

class FocusWidgetReceiver : GlanceAppWidgetReceiver() {
    override val glanceAppWidget = FocusWidget()
}
