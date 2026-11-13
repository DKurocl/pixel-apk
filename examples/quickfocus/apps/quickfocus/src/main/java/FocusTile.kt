package dkurocl.quickfocus

import android.service.quicksettings.Tile
import android.service.quicksettings.TileService
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch

class FocusTile : TileService() {
    override fun onStartListening() = refresh()

    override fun onClick() {
        val toggle = Runnable {
            FocusStore(this).toggle()
            refresh()
            val context = applicationContext
            CoroutineScope(Dispatchers.Default).launch { refreshWidgets(context) }
        }
        if (isLocked) unlockAndRun(toggle) else toggle.run()
    }

    private fun refresh() {
        val running = FocusStore(this).remaining() > 0
        qsTile?.apply {
            state = if (running) Tile.STATE_ACTIVE else Tile.STATE_INACTIVE
            subtitle = if (running) "Running" else "Ready"
            updateTile()
        }
    }
}
