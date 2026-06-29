from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QGraphicsPixmapItem

from core.image_transform import ImageTransform


class ImageRenderer:
    def __init__(self, scene):
        self.scene = scene
        self.image_item = None
        self.transform = ImageTransform()

        self.initial_scale = 1.0

    def clear(self):
        if self.image_item:
            self.scene.removeItem(self.image_item)
            self.image_item = None

    def draw_image(self, filename):
        self.clear()

        pixmap = QPixmap(filename)

        self.image_item = QGraphicsPixmapItem(pixmap)

        self.image_item.setFlag(QGraphicsPixmapItem.ItemIsMovable, True)
        self.image_item.setFlag(QGraphicsPixmapItem.ItemIsSelectable, True)

        self.image_item.setOffset(
            -pixmap.width() / 2,
            -pixmap.height() / 2
        )

        self.image_item.setScale(self.transform.scale)

        self.image_item.setPos(
            self.transform.offset_x,
            self.transform.offset_y
        )

        self.image_item.setZValue(-100)

        self.scene.addItem(self.image_item)

    def set_initial_scale(self, scale):
        self.initial_scale = scale
        self.transform.set_scale(scale)

    def zoom(self, factor):
        self.transform.zoom(factor)

        if self.image_item:
            self.image_item.setScale(self.transform.scale)

    def move(self, dx, dy):
        self.transform.move(dx, dy)

        if self.image_item:
            self.image_item.setPos(
                self.transform.offset_x,
                self.transform.offset_y
            )

    def reset_transform(self):
        self.transform.set_scale(self.initial_scale)
        self.transform.set_offset(0, 0)

        if self.image_item:
            self.image_item.setScale(self.initial_scale)
            self.image_item.setPos(0, 0)

    def get_pixmap(self):
        if self.image_item:
            return self.image_item.pixmap()
        return None

    def get_transform(self):
        return self.transform