import numpy as np
from PySide6.QtGui import QImage, QPixmap


class HeightMapGenerator:
    def __init__(self):
        self.heightmap = None

    def generate(self, source):

        if isinstance(source, QPixmap):
            image = source.toImage()
        elif isinstance(source, QImage):
            image = source
        else:
            raise Exception("Unsupported image source.")

        image = image.convertToFormat(QImage.Format_Grayscale8)

        width = image.width()
        height = image.height()

        data = np.zeros((height, width), dtype=np.float32)

        for y in range(height):
            scanline = image.constScanLine(y)
            row = np.frombuffer(scanline, dtype=np.uint8, count=width)

            data[y] = 1.0 - row.astype(np.float32) / 255.0

        self.heightmap = data

        return data

    def get(self):
        return self.heightmap