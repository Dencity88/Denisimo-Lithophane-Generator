from PySide6.QtGui import QPixmap

from core.dxf_loader import DXFLoader
from core.image_loader import ImageLoader
from core.image_transform import ImageTransform
from core.heightmap_generator import HeightMapGenerator
from core.mesh_generator import MeshGenerator
from core.stl_exporter import STLExporter


class Document:
    def __init__(self):
        self.dxf_loader = DXFLoader()
        self.image_loader = ImageLoader()
        self.image_transform = ImageTransform()

        self.heightmap_generator = HeightMapGenerator()
        self.mesh_generator = MeshGenerator()
        self.stl_exporter = STLExporter()

        self.vertices = None
        self.faces = None

    def load_dxf(self, filename):
        return self.dxf_loader.load(filename)

    def load_image(self, filename):
        return self.image_loader.load(filename)

    def generate_heightmap(self):
        if self.image_loader.image is None:
            raise Exception("No image loaded.")

        return self.heightmap_generator.generate(
            self.image_loader.image
        )

    def generate_mesh(self):
        heightmap = self.generate_heightmap()

        self.vertices, self.faces = self.mesh_generator.generate(
            heightmap
        )

        return self.vertices, self.faces

    def export_stl(self, filename):
        if self.vertices is None or self.faces is None:
            self.generate_mesh()

        self.stl_exporter.export(
            filename,
            self.vertices,
            self.faces
        )

    def get_heightmap(self):
        return self.heightmap_generator.get()

    def get_bounds(self):
        return self.dxf_loader.get_bounds()

    def get_entities(self):
        return self.dxf_loader.get_entities()

    def get_contours(self):
        return self.dxf_loader.get_contours()

    def count_entities(self):
        return self.dxf_loader.count_entities()

    def fit_image(self, filename):
        bounds = self.get_bounds()

        pixmap = QPixmap(filename)

        if pixmap.isNull():
            return 1.0

        if bounds.width <= 0 or bounds.height <= 0:
            return 1.0

        scale_x = bounds.width / pixmap.width()
        scale_y = bounds.height / pixmap.height()

        scale = min(scale_x, scale_y)

        self.image_transform.set_scale(scale)

        return scale