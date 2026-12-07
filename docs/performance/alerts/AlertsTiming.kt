package ua.olex.alerts.benchmark

import android.content.Intent
import androidx.benchmark.macro.*
import androidx.benchmark.macro.junit4.*
import androidx.test.platform.app.InstrumentationRegistry
import androidx.test.uiautomator.By
import androidx.test.uiautomator.Until
import org.junit.Rule
import org.junit.Test

private const val app = "ua.olex.alerts"
private fun MacrobenchmarkScope.tap(label: String) {
    requireNotNull(device.wait(Until.findObject(By.text(label)),5000)) { label }.click()
    device.waitForIdle()
}
private fun MacrobenchmarkScope.settings() {
    requireNotNull(device.wait(Until.findObject(By.desc("Settings")),5000)).click()
    check(device.wait(Until.hasObject(By.text("Region")),5000))
}
private fun MacrobenchmarkScope.openGallery(name: String) {
    killProcess()
    startActivityAndWait()
    check(device.wait(Until.hasObject(By.desc("Settings")),5000))
    if(name=="sheet" || name=="scroll") {
        settings()
        tap("Classes")
        check(device.wait(Until.hasObject(By.text("Paste text")),5000))
    }
}
private fun MacrobenchmarkScope.exercise(name: String) {
    when(name) {
        "scroll" -> {
            device.swipe(device.displayWidth/2,device.displayHeight*3/4,device.displayWidth/2,device.displayHeight/4,25)
            device.waitForIdle()
        }
        "tab" -> tap("History")
        "sheet" -> { tap("Paste text"); check(device.wait(Until.hasObject(By.text("Paste a timetable")),5000)) }
        "page" -> settings()
        else -> error(name)
    }
}
class AlertsTiming {
    @get:Rule val rule = MacrobenchmarkRule()
    @Test fun coldStart() = rule.measureRepeated(app,listOf(StartupTimingMetric()),compilationMode=CompilationMode.None(),
        startupMode=StartupMode.COLD,iterations=5,setupBlock={pressHome()}) { startActivityAndWait() }
    private fun frames(name:String) = rule.measureRepeated(app,listOf(FrameTimingMetric()),
        compilationMode=CompilationMode.None(),iterations=5,setupBlock={ openGallery(name) }) { exercise(name) }
    @Test fun scroll() = frames("scroll")
    @Test fun tab() = frames("tab")
    @Test fun sheet() = frames("sheet")
    @Test fun page() = frames("page")
}
