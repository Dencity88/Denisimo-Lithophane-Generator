from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGraphicsView


class GraphicsView(QGraphicsView):
    def __init__(self, scene, image_renderer):
        super().__init__(scene)

        self.image_renderer = image_renderer

        self.setRenderHints(self.renderHints())
        self.setDragMode(QGraphicsView.NoDrag)

    def wheelEvent(self, event):
        if self.image_renderer.image_item is None:
            super().wheelEvent(event)
            return

        if event.angleDelta().y() > 0:
            self.image_renderer.zoom(1.10)
        else:
            self.image_renderer.zoom(0.90)

        event.accept()