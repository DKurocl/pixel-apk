package ua.olex.family

import androidx.compose.animation.core.CubicBezierEasing
import androidx.compose.animation.core.spring
import androidx.compose.ui.unit.dp

/** Clock section 8 and Settings section 6 of references/google-motion.md. Times are milliseconds. */
internal object FamilyMotion {
    val pageOffset = 48.dp
    const val pageTravel = 160
    const val pageFadeIn = 100
    const val pageFadeOut = 80
    const val backFadeIn = 120
    const val backCommit = 130
    val decelerate = CubicBezierEasing(0.05f, 0.7f, 0.1f, 1f)
    const val pillEnterDelay = 12L
    const val pillExitDelay = 6L
    const val pillFade = 40
    val pillSpring = spring<Float>(dampingRatio = 1.2f, stiffness = 2200f)
    const val symbolPress = 90
}
