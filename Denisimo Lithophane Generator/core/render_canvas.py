from PySide6.QtCore import QRectF
from PySide6.QtGui import QImage, QPainter, QColor


class RenderCanvas:
    def render(self, pixmap, transform, width, height):
        image = QImage(width, height, QImage.Format_RGB32)
        image.fill(QColor("white"))

        painter = QPainter(image)

        painter.translate(
            width / 2 + transform.offset_x,
            height / 2 + transform.offset_y
        )

        painter.scale(
            transform.scale,
            transform.scale
        )

        painter.drawPixmap(
            QRectF(
                -pixmap.width() / 2,
                -pixmap.height() / 2,
                pixmap.width(),
                pixmap.height()
            ),
            pixmap,
            QRectF(
                0,
                0,
                pixmap.width(),
                pixmap.height()
            )
        )

        painter.end()

        return image