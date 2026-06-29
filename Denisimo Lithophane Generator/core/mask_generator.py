import numpy as np
from matplotlib.path import Path


class MaskGenerator:
    def generate(self, heightmap, contours):
        rows, cols = heightmap.shape

        mask = np.zeros((rows, cols), dtype=bool)

        yy, xx = np.mgrid[0:rows, 0:cols]
        points = np.column_stack((xx.ravel(), yy.ravel()))

        for contour in contours:

            if len(contour) < 3:
                continue

            path = Path(contour)

            inside = path.contains_points(points)

            mask |= inside.reshape(rows, cols)

        return mask