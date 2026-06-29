from PySide6.QtGui import QPixmap


class ImageLoader:
    def __init__(self):
        self.image = None
        self.filename = None

    def load(self, filename):
        pixmap = QPixmap(filename)

        if pixmap.isNull():
            raise Exception("Unable to load image.")

        self.filename = filename
        self.image = pixmap

        return pixmap

    def get_filename(self):
        return self.filename

    def get_pixmap(self):
        return self.image