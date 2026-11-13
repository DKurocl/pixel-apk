package dkurocl.quickfocus

internal const val SESSION_MS = 25 * 60 * 1000L

internal fun remainingMillis(deadline: Long, now: Long, startBoot: Int, currentBoot: Int): Long {
    if (startBoot < 0 || startBoot != currentBoot || deadline <= now) return 0
    return (deadline - now).coerceAtMost(SESSION_MS)
}

internal fun countdown(ms: Long): String {
    val seconds = (ms + 999) / 1000
    return "${seconds / 60}:${(seconds % 60).toString().padStart(2, '0')}"
}
