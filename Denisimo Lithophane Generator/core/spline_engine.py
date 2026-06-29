class SplineEngine:

    def sample(self, spline, segments=80):
        try:
            points = spline.flattening(distance=0.2)

            return [(p.x, p.y) for p in points]

        except Exception:
            return []