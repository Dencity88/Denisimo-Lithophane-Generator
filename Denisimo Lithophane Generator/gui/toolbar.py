from PySide6.QtCore import QObject
from PySide6.QtGui import QAction


class MainToolBar(QObject):
    def __init__(self, window):
        super().__init__()

        self.window = window

        toolbar = window.addToolBar("Main")
        toolbar.setMovable(False)

        # Open DXF
        action = QAction("Open DXF", window)
        action.triggered.connect(window.open_dxf)
        toolbar.addAction(action)

        # Open Image
        action = QAction("Open Image", window)
        action.triggered.connect(window.open_image)
        toolbar.addAction(action)

        toolbar.addSeparator()

        # Zoom In
        action = QAction("Zoom +", window)
        action.triggered.connect(lambda: window.image_renderer.zoom(1.1))
        toolbar.addAction(action)

        # Zoom Out
        action = QAction("Zoom -", window)
        action.triggered.connect(lambda: window.image_renderer.zoom(0.9))
        toolbar.addAction(action)

        toolbar.addSeparator()

        # Reset
        action = QAction("Reset", window)
        action.triggered.connect(window.image_renderer.reset_transform)
        toolbar.addAction(action)

        toolbar.addSeparator()

        # Generate
        action = QAction("Generate", window)
        action.triggered.connect(window.generate)
        toolbar.addAction(action)