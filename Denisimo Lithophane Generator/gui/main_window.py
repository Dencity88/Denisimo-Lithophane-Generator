from PySide6.QtWidgets import (
    QMainWindow,
    QFileDialog,
    QMessageBox,
    QGraphicsScene,
    QStatusBar,
)
from PySide6.QtGui import QAction
from PySide6.QtCore import Qt

from core.document import Document
from core.dxf_renderer import DXFRenderer
from core.image_renderer import ImageRenderer
from core.heightmap_renderer import HeightMapRenderer

from gui.graphics_view import GraphicsView
from gui.toolbar import MainToolBar

from resources.strings import *


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(APP_TITLE)
        self.resize(1200, 800)

        self.scene = QGraphicsScene()

        self.document = Document()

        self.image_renderer = ImageRenderer(self.scene)
        self.heightmap_renderer = HeightMapRenderer()

        self.view = GraphicsView(
            self.scene,
            self.image_renderer
        )
        self.setCentralWidget(self.view)

        self.status = QStatusBar()
        self.status.showMessage(READY)
        self.setStatusBar(self.status)

        self.renderer = DXFRenderer(self.scene)

        self.toolbar = MainToolBar(self)

        self.create_menu()

    def create_menu(self):
        menu = self.menuBar()

        file_menu = menu.addMenu("File")

        open_dxf = QAction("Open DXF", self)
        open_dxf.triggered.connect(self.open_dxf)

        open_image = QAction("Open Image", self)
        open_image.triggered.connect(self.open_image)

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)

        file_menu.addAction(open_dxf)
        file_menu.addAction(open_image)
        file_menu.addSeparator()
        file_menu.addAction(exit_action)

        help_menu = menu.addMenu("Help")

        about = QAction("About", self)
        about.triggered.connect(self.show_about)

        help_menu.addAction(about)

    def open_dxf(self):
        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Open DXF",
            "",
            "DXF Files (*.dxf)"
        )

        if not filename:
            return

        try:
            self.document.load_dxf(filename)

            self.renderer.draw_document(self.document.dxf_loader)

            self.view.fitInView(
                self.scene.itemsBoundingRect(),
                Qt.KeepAspectRatio
            )

            counts = self.document.count_entities()
            contours = self.document.get_contours()

            info = ""

            for entity_type, count in sorted(counts.items()):
                info += f"{entity_type}: {count}\n"

            info += f"\nContours: {len(contours)}"

            self.status.showMessage(DXF_LOADED)

            QMessageBox.information(
                self,
                DXF_INFORMATION,
                info
            )

        except Exception as e:
            QMessageBox.critical(
                self,
                ERROR,
                str(e)
            )

    def open_image(self):
        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Open Image",
            "",
            "Images (*.png *.jpg *.jpeg *.bmp)"
        )

        if not filename:
            return

        try:
            self.document.load_image(filename)

            scale = self.document.fit_image(filename)

            self.image_renderer.set_initial_scale(scale)

            self.image_renderer.draw_image(filename)

            self.status.showMessage(IMAGE_LOADED)

            QMessageBox.information(
                self,
                INFORMATION,
                IMAGE_LOADED
            )

        except Exception as e:
            QMessageBox.critical(
                self,
                ERROR,
                str(e)
            )

    def generate_heightmap(self):
        try:
            heightmap = self.document.generate_heightmap()

            self.heightmap_renderer.show(heightmap)

            self.status.showMessage("Height map generated.")

        except Exception as e:
            QMessageBox.critical(
                self,
                ERROR,
                str(e)
            )

    def show_about(self):
        QMessageBox.information(
            self,
            ABOUT,
            ABOUT_TEXT
        )