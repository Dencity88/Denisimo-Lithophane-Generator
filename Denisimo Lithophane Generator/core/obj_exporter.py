class OBJExporter:
    def export(self, filename, vertices, faces):
        with open(filename, "w") as f:

            for x, y, z in vertices:
                f.write(f"v {x} {y} {z}\n")

            for a, b, c in faces:
                f.write(f"f {a+1} {b+1} {c+1}\n")