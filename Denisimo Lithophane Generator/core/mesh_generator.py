import numpy as np


class MeshGenerator:
    def __init__(self):
        self.vertices = []
        self.faces = []

    def generate(self,
                 heightmap,
                 pixel_size=1.0,
                 min_thickness=0.8,
                 max_thickness=3.0):

        self.vertices.clear()
        self.faces.clear()

        rows, cols = heightmap.shape

        # -------------------------
        # Gornja površina
        # -------------------------

        for y in range(rows):
            for x in range(cols):

                h = float(heightmap[y, x])

                z = min_thickness + h * (max_thickness - min_thickness)

                self.vertices.append((
                    x * pixel_size,
                    y * pixel_size,
                    z
                ))

        # -------------------------
        # Donja površina
        # -------------------------

        bottom_offset = len(self.vertices)

        for y in range(rows):
            for x in range(cols):

                self.vertices.append((
                    x * pixel_size,
                    y * pixel_size,
                    0.0
                ))

        # -------------------------
        # Gornji trokuti
        # -------------------------

        for y in range(rows - 1):
            for x in range(cols - 1):

                v0 = y * cols + x
                v1 = v0 + 1
                v2 = v0 + cols
                v3 = v2 + 1

                self.faces.append((v0, v2, v1))
                self.faces.append((v1, v2, v3))

        # -------------------------
        # Donji trokuti
        # -------------------------

        for y in range(rows - 1):
            for x in range(cols - 1):

                v0 = bottom_offset + y * cols + x
                v1 = v0 + 1
                v2 = v0 + cols
                v3 = v2 + 1

                self.faces.append((v1, v2, v0))
                self.faces.append((v3, v2, v1))

        # -------------------------
        # Lijeva strana
        # -------------------------

        for y in range(rows - 1):

            t0 = y * cols
            t1 = (y + 1) * cols

            b0 = bottom_offset + t0
            b1 = bottom_offset + t1

            self.faces.append((t0, b1, b0))
            self.faces.append((t0, t1, b1))

        # -------------------------
        # Desna strana
        # -------------------------

        for y in range(rows - 1):

            t0 = y * cols + cols - 1
            t1 = (y + 1) * cols + cols - 1

            b0 = bottom_offset + t0
            b1 = bottom_offset + t1

            self.faces.append((t0, b0, b1))
            self.faces.append((t0, b1, t1))

        # -------------------------
        # Gornji rub
        # -------------------------

        for x in range(cols - 1):

            t0 = x
            t1 = x + 1

            b0 = bottom_offset + t0
            b1 = bottom_offset + t1

            self.faces.append((t0, b0, b1))
            self.faces.append((t0, b1, t1))

        # -------------------------
        # Donji rub
        # -------------------------

        for x in range(cols - 1):

            t0 = (rows - 1) * cols + x
            t1 = t0 + 1

            b0 = bottom_offset + t0
            b1 = bottom_offset + t1

            self.faces.append((t0, b1, b0))
            self.faces.append((t0, t1, b1))

        return self.vertices, self.faces