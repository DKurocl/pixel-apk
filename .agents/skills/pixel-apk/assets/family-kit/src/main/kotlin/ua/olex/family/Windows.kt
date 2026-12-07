package ua.olex.family

import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.BottomSheetDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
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
    FamilyMenu(expanded, onDismiss, actions, leading = null, onAction = onAction)
}

/** The icon slot belongs to the action. Text-only callers keep their existing API. */
@Composable
fun FamilyMenu(expanded: Boolean, onDismiss: () -> Unit, actions: List<String>,
    leading: (@Composable (Int) -> Unit)?, onAction: (Int) -> Unit) {
    DropdownMenu(expanded = expanded, onDismissRequest = onDismiss, modifier = Modifier.widthIn(min = 196.dp),
        shape = RoundedCornerShape(24.dp), containerColor = Surfaces.control) {
        actions.forEachIndexed { index, label ->
            DropdownMenuItem(text = { Text(label) }, leadingIcon = leading?.let { icon -> { icon(index) } }, onClick = { onDismiss(); onAction(index) })
        }
    }
}

/** A short decision or edit with a title and the family's normal button and field semantics. */
@Composable
fun FamilyDialog(title: String, onDismiss: () -> Unit, confirmButton: @Composable () -> Unit,
    dismissButton: @Composable () -> Unit, content: @Composable () -> Unit) {
    // Text-entry and confirmation dialogs use the standard Material headline. It scales
    // with system type and keeps the existing large-font layout for generated apps.
    AlertDialog(onDismissRequest = onDismiss, title = { Text(title) }, text = content,
        confirmButton = confirmButton, dismissButton = dismissButton)
}

/** A compact Settings-style dialog for a short list of choices. */
@Composable
fun FamilyChoiceDialog(title: String, onDismiss: () -> Unit, confirmButton: @Composable () -> Unit,
    dismissButton: @Composable () -> Unit, content: @Composable () -> Unit) {
    val titleStyle = MaterialTheme.typography.titleLarge.copy(fontSize = 18.sp, lineHeight = 24.sp)
    AlertDialog(onDismissRequest = onDismiss, title = { Text(title, style = titleStyle) },
        modifier = Modifier.padding(horizontal = 27.dp).widthIn(max = 560.dp).fillMaxWidth(),
        properties = androidx.compose.ui.window.DialogProperties(usePlatformDefaultWidth = false),
        text = content, confirmButton = confirmButton, dismissButton = dismissButton)
}

/** A transient editor entered from a Clock-style card. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun FamilyEditorSheet(onDismiss: () -> Unit, content: @Composable ColumnScope.() -> Unit) {
    val state = rememberModalBottomSheetState(skipPartiallyExpanded = true)
    ModalBottomSheet(onDismissRequest = onDismiss, sheetState = state,
        dragHandle = { BottomSheetDefaults.DragHandle(width = 60.dp, height = 4.dp, color = MaterialTheme.colorScheme.outline) },
        modifier = Modifier.fillMaxWidth(), content = content)
}
