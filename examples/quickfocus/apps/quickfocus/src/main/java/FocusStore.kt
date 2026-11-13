package dkurocl.quickfocus

import android.app.AlarmManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.os.SystemClock
import android.provider.Settings
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withTimeout

internal class FocusStore(private val context: Context) {
    private val prefs = context.getSharedPreferences("focus", Context.MODE_PRIVATE)
    private fun boot() = Settings.Global.getInt(context.contentResolver, Settings.Global.BOOT_COUNT, -1)

    fun remaining() = remainingMillis(
        prefs.getLong("deadline", 0), SystemClock.elapsedRealtime(), prefs.getInt("boot", -1), boot()
    )

    fun toggle() {
        val alarm = context.getSystemService(AlarmManager::class.java)
        val intent = PendingIntent.getBroadcast(context, 0, Intent(context, FocusExpiry::class.java),
            PendingIntent.FLAG_IMMUTABLE)
        if (remaining() > 0) {
            prefs.edit().clear().apply()
            alarm.cancel(intent)
        } else {
            val deadline = SystemClock.elapsedRealtime() + SESSION_MS
            prefs.edit().putLong("deadline", deadline).putInt("boot", boot()).apply()
            alarm.setAndAllowWhileIdle(AlarmManager.ELAPSED_REALTIME_WAKEUP, deadline, intent)
        }
    }
}

class FocusExpiry : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        val pending = goAsync()
        CoroutineScope(Dispatchers.Default).launch {
            try {
                withTimeout(8_000) { refreshWidgets(context) }
            } finally {
                pending.finish()
            }
        }
    }
}
