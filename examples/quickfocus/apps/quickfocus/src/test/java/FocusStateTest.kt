package dkurocl.quickfocus

import org.junit.Assert.assertEquals
import org.junit.Test

class FocusStateTest {
    @Test fun expiresAtDeadline() {
        assertEquals(1L, remainingMillis(100, 99, 2, 2))
        assertEquals(0L, remainingMillis(100, 100, 2, 2))
    }
    @Test fun rebootOrMissingBootClearsSession() {
        assertEquals(0L, remainingMillis(100, 5, 2, 3))
        assertEquals(0L, remainingMillis(100, 5, -1, -1))
    }
    @Test fun displayRoundsUpUntilExpiry() {
        assertEquals("25:00", countdown(SESSION_MS))
        assertEquals("0:01", countdown(1))
        assertEquals("0:00", countdown(0))
    }
}
