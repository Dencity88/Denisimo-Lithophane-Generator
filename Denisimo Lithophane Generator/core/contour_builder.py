class ContourBuilder:

    def __init__(self):
        self.contours = []

    def build(self, loader):

        self.contours.clear()

        for entity in loader.get_entities():

            if entity.dxftype() == "SPLINE":

                try:
                    pts = entity.flattening(distance=0.2)
                    contour = [(p.x, p.y) for p in pts]

                    if len(contour) > 2:
                        self.contours.append(contour)

                except Exception:
                    pass

        return self.contours