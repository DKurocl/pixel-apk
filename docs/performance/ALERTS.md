# Alerts integration run

Source revision 2e4f9f1. Isolated checkout; the owning app repository was not modified.

| Gate | Result |
| --- | --- |
| Runtime libraries | Gradle resolved the runtime graph and rejected undocumented androidx.work:work-runtime:2.11.1. The app SPEC explicitly requires WorkManager Saver mode; a scoped DECISIONS entry is still needed. |
| Timing and profile | Local offline benchmark assembly failed on missing UI Automator and Macrobenchmark dependencies. The online benchmark assembly subsequently succeeded. The local emulator then completed all five AndroidX journeys. See alerts-emulator.json for the measured cold-start median and frame CPU P95. The measured routes were timetable scrolling, History tab, timetable import sheet and Settings page. |
| Compose | Measured one explicitly unstable family parameter, MorphSymbol.icon. The shared MorphIcon kept a mutable scratch matrix; the kit now writes into the caller's output. Fixed the report parser to accept package-qualified functions. |
| APK | Measured unsigned minified release 4,284,081 bytes. Computed excess over template budget 795,169 bytes. No exception granted. |
| Background | Started the installed emulator app. Deep idle was disabled by the emulator; the gate now enables it temporarily and restores the previous setting. The emulator disconnected before the final alarm dump; this attempt produced no verdict. A package must explicitly account for its SPEC-authorized foreground service, partial lock, polling, WorkManager job and alarms. |

The repeated local forced-Doze audit measured 600.45 seconds. Computed UID transmit delta: 80 bytes in two packets, without a matching allowance. The endpoint dumps contain no active app job or lock. UID state summaries and process lists were false positives; the shared parser now distinguishes them from active and attributed history records. See alerts-idle.json.

AndroidX BaselineProfileRule completed both local emulator journeys and exported its startup and baseline rules. No profile rules were authored by hand.
