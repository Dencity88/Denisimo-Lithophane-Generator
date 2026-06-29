from PySide6.QtCore import QLineF, Qt
from PySide6.QtGui import QPen
from PySide6.QtWidgets import QGraphicsScene, QGraphicsLineItem

from core.spline_engine import SplineEngine


class DXFRenderer:
    def __init__(self, scene: QGraphicsScene):
        self.scene = scene
        self.spline = SplineEngine()

        self.pen = QPen()
        self.pen.setWidth(0)
        self.pen.setCosmetic(True)

    def clear(self):
        self.scene.clear()

    def draw_document(self, loader):
        self.clear()

        for entity in loader.get_entities():

            entity_type = entity.dxftype()

            if entity_type == "LINE":
                self.draw_line(entity)

            elif entity_type == "SPLINE":
                self.draw_spline(entity)

    def draw_line(self, entity):
        start = entity.dxf.start
        end = entity.dxf.end

        line = QGraphicsLineItem(
            QLineF(
                start.x,
                -start.y,
                end.x,
                -end.y,
            )
        )

        line.setPen(self.pen)

        self.scene.addItem(line)

    def draw_spline(self, entity):

        points = self.spline.sample(entity)

        if len(points) < 2:
            return

        for i in range(len(points) - 1):

            x1, y1 = points[i]
            x2, y2 = points[i + 1]

            line = QGraphicsLineItem(
                QLineF(
                    x1,
                    -y1,
                    x2,
                    -y2,
                )
            )

            line.setPen(self.pen)

            self.scene.addItem(line)