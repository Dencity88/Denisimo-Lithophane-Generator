from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import QLabel, QDialog, QVBoxLayout


class HeightMapRenderer:
    def show(self, heightmap):
        height = len(heightmap)
        width = len(heightmap[0])

        image = QImage(width, height, QImage.Format_Grayscale8)

        for y in range(height):
            for x in range(width):
                value = int(heightmap[y][x] * 255)

                image.setPixel(x, y, value)

        dialog = QDialog()
        dialog.setWindowTitle("Height Map Preview")
        dialog.resize(600, 600)

        label = QLabel()
        label.setPixmap(QPixmap.fromImage(image))

        layout = QVBoxLayout()
        layout.addWidget(label)

        dialog.setLayout(layout)

        dialog.exec()