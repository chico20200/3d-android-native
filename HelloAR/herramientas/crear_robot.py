"""Crea el robot con birrete: la forma (.obj) y sus tres texturas (.png).

Uso, desde la carpeta HelloAR:  python3 herramientas/crear_robot.py
Solo usa la biblioteca estándar de Python. Medidas en metros; +Y es arriba y +Z el frente.
"""
import struct
import zlib
from math import cos, hypot, pi, sin
from pathlib import Path

SALIDA = Path(__file__).resolve().parent.parent / "app/src/main/assets/models"
ESCALA = 1.2  # el robot queda de unos 20 cm
LADOS = 32  # cuántos lados tienen los cilindros y las esferas grandes

# Cada material: color (R, G, B), rugosidad (0 = brillante, 1 = mate), metal (0 = no, 1 = sí)
MATERIALES = {
    "verde": ((61, 190, 114), 0.40, 0.0),
    "verde_oscuro": ((46, 158, 91), 0.45, 0.0),
    "blanco": ((255, 255, 255), 0.30, 0.0),
    "azul": ((38, 58, 94), 0.80, 0.0),
    "dorado": ((245, 185, 66), 0.35, 0.6),
}
NOMBRES = list(MATERIALES)

puntos, normales, caras = [], [], []


# ---------- Formas básicas ----------
def triangulo(a, b, c, na, nb, nc, material):
    """Agrega un triángulo, con los puntos en sentido antihorario visto desde afuera."""
    u = [b[i] - a[i] for i in range(3)]
    v = [c[i] - a[i] for i in range(3)]
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    if hypot(*n) < 1e-12:
        return  # triángulo sin área
    if sum(n[i] * (na[i] + nb[i] + nc[i]) for i in range(3)) < 0:
        b, c, nb, nc = c, b, nc, nb
    cara = []
    for p, normal in ((a, na), (b, nb), (c, nc)):
        puntos.append(p)
        normales.append(normal)
        cara.append(len(puntos))
    caras.append((cara, NOMBRES.index(material) + 1))


def caja(centro, medidas, material, giro=0.0):
    """Caja de medidas (ancho, alto, fondo), girada `giro` radianes sobre el eje vertical."""
    def girar(p):
        return (p[0] * cos(giro) + p[2] * sin(giro), p[1], -p[0] * sin(giro) + p[2] * cos(giro))

    for eje in range(3):
        for signo in (-1, 1):
            esquinas = []
            for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                p = [0, 0, 0]
                p[eje] = signo * medidas[eje] / 2
                p[(eje + 1) % 3] = s * medidas[(eje + 1) % 3] / 2
                p[(eje + 2) % 3] = t * medidas[(eje + 2) % 3] / 2
                g = girar(p)
                esquinas.append(tuple(g[i] + centro[i] for i in range(3)))
            normal = [0, 0, 0]
            normal[eje] = signo
            n = girar(normal)
            a, b, c, d = esquinas
            triangulo(a, b, c, n, n, n, material)
            triangulo(a, c, d, n, n, n, material)


def cilindro(x, z, y0, y1, r0, r1, material):
    """Cilindro vertical de y0 a y1. Si r0 y r1 son distintos, queda como un cono cortado."""
    for i in range(LADOS):
        a0, a1 = 2 * pi * i / LADOS, 2 * pi * (i + 1) / LADOS
        n0, n1 = (cos(a0), 0, sin(a0)), (cos(a1), 0, sin(a1))
        p = lambda a, r, y: (x + r * cos(a), y, z + r * sin(a))
        triangulo(p(a0, r0, y0), p(a1, r0, y0), p(a1, r1, y1), n0, n1, n1, material)
        triangulo(p(a0, r0, y0), p(a1, r1, y1), p(a0, r1, y1), n0, n1, n0, material)
        for y, r, n in ((y0, r0, (0, -1, 0)), (y1, r1, (0, 1, 0))):  # tapas
            triangulo((x, y, z), p(a0, r, y), p(a1, r, y), n, n, n, material)


def esfera(centro, radio, material, desde=-pi / 2):
    """Esfera; con desde=0 queda solo la mitad de arriba."""
    lados = LADOS if radio > 0.02 else 12  # las esferas pequeñas necesitan menos detalle
    filas = lados // 2
    def normal(i, j):
        lat, lon = desde + (pi / 2 - desde) * i / filas, 2 * pi * j / lados
        return (cos(lat) * cos(lon), sin(lat), cos(lat) * sin(lon))

    def punto(n):
        return tuple(centro[k] + radio * n[k] for k in range(3))

    for i in range(filas):
        for j in range(lados):
            a, b, c, d = normal(i, j), normal(i, j + 1), normal(i + 1, j + 1), normal(i + 1, j)
            triangulo(punto(a), punto(b), punto(c), a, b, c, material)
            triangulo(punto(a), punto(c), punto(d), a, c, d, material)


# ---------- El robot ----------
def armar_robot():
    for lado in (-1, 1):
        caja((lado * 0.020, 0.008, 0.004), (0.028, 0.016, 0.042), "verde_oscuro")  # pies
        cilindro(lado * 0.020, 0, 0.016, 0.032, 0.009, 0.009, "verde_oscuro")  # piernas
        cilindro(lado * 0.045, 0, 0.050, 0.080, 0.008, 0.008, "verde_oscuro")  # brazos
        esfera((lado * 0.045, 0.080, 0), 0.008, "verde_oscuro")
        esfera((lado * 0.045, 0.050, 0), 0.009, "verde_oscuro")
        esfera((lado * 0.014, 0.123, 0.0345), 0.0055, "blanco")  # ojos

    caja((0, 0.061, 0), (0.070, 0.058, 0.046), "verde")  # cuerpo
    cilindro(0, 0, 0.090, 0.096, 0.015, 0.015, "verde_oscuro")  # cuello
    cilindro(0, 0, 0.096, 0.118, 0.038, 0.038, "verde")  # cabeza
    esfera((0, 0.118, 0), 0.038, "verde", desde=0)

    for i in range(-8, 9):  # sonrisa: bolitas muy juntas en forma de arco
        a = i / 8 * 0.32
        esfera((0.038 * sin(a), 0.104 + 0.005 * (i / 8) ** 2, 0.038 * cos(a)), 0.0014, "blanco")

    cilindro(0, 0, 0.140, 0.161, 0.032, 0.032, "azul")  # birrete
    caja((0, 0.163, 0), (0.082, 0.004, 0.082), "azul", giro=pi / 4)
    esfera((0, 0.166, 0), 0.004, "dorado")  # botón y borla
    caja((0.030, 0.166, 0), (0.060, 0.002, 0.003), "dorado")
    cilindro(0.060, 0, 0.140, 0.167, 0.0015, 0.0015, "dorado")
    cilindro(0.060, 0, 0.124, 0.141, 0.006, 0.0025, "dorado")


# ---------- Guardar archivos ----------
def guardar_obj(ruta):
    n = len(NOMBRES)
    lineas = ["# Robot con birrete, creado con herramientas/crear_robot.py", "o robot"]
    lineas += ["v %.6f %.6f %.6f" % tuple(c * ESCALA for c in p) for p in puntos]
    # Cada material apunta al centro de su franja de color en la textura
    lineas += ["vt %.4f 0.5" % ((i + 0.5) / n) for i in range(n)]
    lineas += ["vn %.4f %.4f %.4f" % tuple(v) for v in normales]
    lineas += ["f " + " ".join(f"{i}/{m}/{i}" for i in cara) for cara, m in caras]
    ruta.write_text("\n".join(lineas) + "\n")


def guardar_png(ruta, colores, franja=32, alto=32):
    """Imagen con una franja vertical por cada color."""
    fila = b"\0" + b"".join(bytes(c) * franja for c in colores)
    def bloque(tipo, datos):
        return struct.pack(">I", len(datos)) + tipo + datos + struct.pack(">I", zlib.crc32(tipo + datos))

    ancho = franja * len(colores)
    ruta.write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + bloque(b"IHDR", struct.pack(">IIBBBBB", ancho, alto, 8, 2, 0, 0, 0))
        + bloque(b"IDAT", zlib.compress(fila * alto))
        + bloque(b"IEND", b"")
    )


armar_robot()
guardar_obj(SALIDA / "robot.obj")
colores = [m[0] for m in MATERIALES.values()]
guardar_png(SALIDA / "robot_albedo.png", colores)
# Versión gris: se usa mientras ARCore calcula la posición exacta
guardar_png(SALIDA / "robot_albedo_instant_placement.png", [(sum(c) // 3,) * 3 for c in colores])
# Rojo = rugosidad, verde = metal, azul = luz ambiental (255 = sin sombra)
guardar_png(
    SALIDA / "robot_roughness_metallic_ao.png",
    [(round(r * 255), round(m * 255), 255) for _, r, m in MATERIALES.values()],
)
print(f"Robot creado: {len(caras)} triángulos, en {SALIDA}")
