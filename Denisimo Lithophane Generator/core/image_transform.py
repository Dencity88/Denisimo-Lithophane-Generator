class ImageTransform:
    def __init__(self):
        self.reset()

    def reset(self):
        self.scale = 1.0
        self.rotation = 0.0

        self.offset_x = 0.0
        self.offset_y = 0.0

    def move(self, dx, dy):
        self.offset_x += dx
        self.offset_y += dy

    def zoom(self, factor):
        self.scale *= factor

        self.scale = max(0.05, min(self.scale, 20.0))

    def rotate(self, angle):
        self.rotation += angle

    def set_scale(self, scale):
        self.scale = scale

    def set_offset(self, x, y):
        self.offset_x = x
        self.offset_y = y

    def center(self):
        self.offset_x = 0.0
        self.offset_y = 0.0

    def set_rotation(self, angle):
        self.rotation = angle