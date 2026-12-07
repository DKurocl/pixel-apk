package ua.olex.family

import android.graphics.Paint
import android.graphics.Path
import kotlin.math.PI
import kotlin.math.sin

/** The Material language symbol's 800-unit outline and latitude bands stay fixed.
 * Project three meridians onto its visible hemisphere. New lines enter behind the rim. */
internal class ClockGlobe {
    private val disk = Path().apply { addCircle(0f, 0f, 400f, Path.Direction.CW) }

    private val paint = Paint(Paint.ANTI_ALIAS_FLAG)
    private val grid = Path()

    fun build(out: Path, phase: Float) {
        grid.reset()
        paint.style = Paint.Style.STROKE
        paint.strokeWidth = 68f
        paint.strokeCap = Paint.Cap.ROUND
        val radius = 366f
        grid.addCircle(0f, 0f, radius, Path.Direction.CW)
        for (band in 0..1) {
            val y = if (band == 0) -126f else 126f
            val chord = kotlin.math.sqrt(radius * radius - y * y)
            grid.moveTo(-chord, y)
            grid.lineTo(chord, y)
        }
        val turn = FamilyMotion.clockProgress(phase) * 60f
        for (i in 0..2) {
            val longitude = ((i * 60f + 60f + turn) % 180f - 90f) * PI / 180.0
            val bulge = sin(longitude).toFloat() * radius
            // Two cubics project one half of an ellipse from pole to pole.
            val quarter = .55228475f
            grid.moveTo(0f, -radius)
            grid.cubicTo(quarter * bulge, -radius, bulge, -quarter * radius, bulge, 0f)
            grid.cubicTo(bulge, quarter * radius, quarter * bulge, radius, 0f, radius)
        }
        paint.getFillPath(grid, out)
        out.op(disk, Path.Op.INTERSECT)
        out.offset(480f, -480f)
    }
}
