"""
Generate Voitext application icon (.ico) programmatically.
Run this before building the installer.
"""

import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QPixmap, QPainter, QColor, QFont, QPen, QRadialGradient, QBrush
from PyQt6.QtCore import Qt, QPointF, QRectF


def generate_icon():
    app = QApplication.instance() or QApplication(sys.argv)

    sizes = [16, 32, 48, 64, 128, 256]
    pixmaps = []

    for size in sizes:
        px = QPixmap(size, size)
        px.fill(QColor(0, 0, 0, 0))
        p = QPainter(px)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Background circle with gradient
        grad = QRadialGradient(QPointF(size * 0.4, size * 0.35), size * 0.7)
        grad.setColorAt(0.0, QColor(120, 110, 255))
        grad.setColorAt(1.0, QColor(72, 52, 223))
        p.setBrush(QBrush(grad))
        p.setPen(Qt.PenStyle.NoPen)
        margin = size * 0.06
        p.drawRoundedRect(QRectF(margin, margin, size - margin * 2, size - margin * 2),
                          size * 0.22, size * 0.22)

        # Microphone body (white)
        p.setBrush(QColor(255, 255, 255))
        mic_w = size * 0.22
        mic_h = size * 0.32
        mic_x = (size - mic_w) / 2
        mic_y = size * 0.18
        p.drawRoundedRect(QRectF(mic_x, mic_y, mic_w, mic_h),
                          mic_w / 2, mic_w / 2)

        # Microphone arc
        pen = QPen(QColor(255, 255, 255), size * 0.06)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        p.setPen(pen)
        p.setBrush(Qt.BrushStyle.NoBrush)
        arc_w = size * 0.38
        arc_h = size * 0.30
        arc_x = (size - arc_w) / 2
        arc_y = size * 0.30
        p.drawArc(QRectF(arc_x, arc_y, arc_w, arc_h), 0, 180 * 16)

        # Microphone stand
        p.drawLine(QPointF(size / 2, arc_y + arc_h),
                   QPointF(size / 2, size * 0.78))

        # Base line
        base_w = size * 0.24
        p.drawLine(QPointF(size / 2 - base_w / 2, size * 0.78),
                   QPointF(size / 2 + base_w / 2, size * 0.78))

        p.end()
        pixmaps.append(px)

    # Save as ICO (Qt can't write .ico, so save largest as PNG and use Pillow if available)
    icon_dir = Path(__file__).parent

    # Save PNG version
    pixmaps[-1].save(str(icon_dir / 'voitext_icon.png'), 'PNG')

    # Try to create ICO using multiple PNGs
    try:
        from PIL import Image
        images = []
        for px in pixmaps:
            # Save temp PNG
            tmp = icon_dir / f'_tmp_{px.width()}.png'
            px.save(str(tmp), 'PNG')
            img = Image.open(str(tmp)).convert('RGBA')
            images.append(img)
            tmp.unlink()

        # Save ICO with multiple sizes
        ico_path = icon_dir / 'voitext.ico'
        images[-1].save(
            str(ico_path), format='ICO',
            sizes=[(img.width, img.height) for img in images],
            append_images=images[:-1],
        )
        print(f'Icon saved: {ico_path}')
    except ImportError:
        # No Pillow — save just the PNG
        print('Pillow not installed, saving PNG only.')
        print(f'PNG icon saved: {icon_dir / "voitext_icon.png"}')


if __name__ == '__main__':
    generate_icon()
