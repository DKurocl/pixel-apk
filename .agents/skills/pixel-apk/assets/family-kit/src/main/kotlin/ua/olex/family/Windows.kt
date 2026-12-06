package ua.olex.family

import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.Text
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier

/** Standard anchored actions. Place inside the same Box as the button that opens the menu. */
@Composable
fun FamilyMenu(expanded: Boolean, onDismiss: () -> Unit, actions: List<String>, onAction: (Int) -> Unit) {
    DropdownMenu(expanded = expanded, onDismissRequest = onDismiss) {
        actions.forEachIndexed { index, label ->
            DropdownMenuItem(text = { Text(label) }, onClick = { onDismiss(); onAction(index) })
        }
    }
}

/** A short decision or edit with a title and the family's normal button and field semantics. */
@Composable
fun FamilyDialog(title: String, onDismiss: () -> Unit, confirmButton: @Composable () -> Unit,
    dismissButton: @Composable () -> Unit, content: @Composable () -> Unit) {
    AlertDialog(onDismissRequest = onDismiss, title = { Text(title) }, text = content,
        confirmButton = confirmButton, dismissButton = dismissButton)
}

/** A transient editor entered from a Clock-style card. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun FamilyEditorSheet(onDismiss: () -> Unit, content: @Composable ColumnScope.() -> Unit) {
    val state = rememberModalBottomSheetState(skipPartiallyExpanded = true)
    ModalBottomSheet(onDismissRequest = onDismiss, sheetState = state,
        modifier = Modifier.fillMaxWidth(), content = content)
}
