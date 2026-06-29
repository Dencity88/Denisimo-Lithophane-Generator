import numpy as np


class STLExporter:
    def export(self, filename, vertices, faces):
        with open(filename, "w") as f:
            f.write("solid lithophane\n")

            for face in faces:
                v1 = np.array(vertices[face[0]])
                v2 = np.array(vertices[face[1]])
                v3 = np.array(vertices[face[2]])

                normal = np.cross(v2 - v1, v3 - v1)

                length = np.linalg.norm(normal)

                if length != 0:
                    normal = normal / length

                f.write(
                    f"facet normal {normal[0]} {normal[1]} {normal[2]}\n"
                )
                f.write("outer loop\n")

                for index in face:
                    x, y, z = vertices[index]
                    f.write(f"vertex {x} {y} {z}\n")

                f.write("endloop\n")
                f.write("endfacet\n")

            f.write("endsolid lithophane\n")