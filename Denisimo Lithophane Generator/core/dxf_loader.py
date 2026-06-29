import ezdxf

from core.contour_builder import ContourBuilder
from core.dxf_bounds import DXFBounds


class DXFLoader:
    def __init__(self):
        self.doc = None
        self.msp = None

        self.contour_builder = ContourBuilder()
        self.bounds = DXFBounds()

    def load(self, filename):
        """
        Loads DXF file.
        """

        try:
            self.doc = ezdxf.readfile(filename)
            self.msp = self.doc.modelspace()

            self.calculate_bounds()

            return self.doc

        except Exception as e:
            raise Exception(f"DXF loading failed:\n{e}")

    def get_entities(self):
        if self.msp is None:
            return []

        return list(self.msp)

    def get_contours(self):
        return self.contour_builder.build(self)

    def get_bounds(self):
        return self.bounds

    def calculate_bounds(self):
        self.bounds = DXFBounds()

        for entity in self.get_entities():

            entity_type = entity.dxftype()

            if entity_type == "LINE":

                self.bounds.add_point(
                    entity.dxf.start.x,
                    entity.dxf.start.y
                )

                self.bounds.add_point(
                    entity.dxf.end.x,
                    entity.dxf.end.y
                )

            elif entity_type == "SPLINE":

                for p in entity.fit_points:
                    self.bounds.add_point(p.x, p.y)

    def count_entities(self):

        result = {}

        for entity in self.get_entities():

            entity_type = entity.dxftype()

            if entity_type not in result:
                result[entity_type] = 0

            result[entity_type] += 1

        return result