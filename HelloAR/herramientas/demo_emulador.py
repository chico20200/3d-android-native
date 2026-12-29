"""Demostración automática de Hello AR en el emulador.

Mueve la cámara virtual despacio, toca la malla para colocar el robot y vuelve a
mover la cámara para mostrar el anclaje. ARCore detecta el piso y crea el ancla
en vivo: aquí solo se automatizan el movimiento y el toque.

Uso, con el emulador abierto y Hello AR instalada:
    python3 herramientas/demo_emulador.py 15      (15 = segundos de espera)
Solo usa la biblioteca estándar de Python.
"""
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import time

APP = "com.google.ar.core.examples.kotlin.helloar"
ADB = shutil.which("adb") or os.path.expanduser("~/Android/Sdk/platform-tools/adb")

# ---------- Recorrido de la cámara (formato de macros del emulador) ----------
# Posición inicial, copiada de la macro "Reset_position" del emulador
INICIO = bytes.fromhex("00000018080212141212080612060a0400507d441a060a0400507d44")
ROTACION, VELOCIDAD = 1, 8


def numero(n):
    """Codifica un entero como lo pide el formato (varint de protobuf)."""
    salida = b""
    while n > 127:
        salida += bytes([n & 127 | 128])
        n >>= 7
    return salida + bytes([n])


def evento(espera, tipo, x):
    """Tras `espera` segundos, cambia la rotación (grados) o la velocidad (m/s) en el eje X."""
    m = b"\x08" + numero(int(espera * 1e9)) + b"\x92\x03\x12\x08" + bytes([tipo])
    m += b"\x1a\x0e\x0a\x0c" + struct.pack("<3f", x, 0, 0)
    return struct.pack(">I", len(m)) + m


def crear_recorrido():
    datos = INICIO
    for i in range(1, 31):  # inclinar la cámara 33 grados hacia el piso
        datos += evento(0.05, ROTACION, -1.1 * i)
    # (velocidad en m/s, duración en s): positivo = derecha, negativo = izquierda
    tramos = [(-0.2, 2), (0.2, 4), (-0.2, 4), (0.2, 2), (0, 9)]  # detectar el piso y esperar
    tramos += [(0.03, 6), (0, 2), (-0.03, 6), (0, 2)]  # mostrar el anclaje, muy despacio
    anterior, espera = 0, 6
    for velocidad, duracion in tramos:
        for paso in range(1, 11):  # cambio suave de velocidad
            v = anterior + (velocidad - anterior) * paso / 10
            datos += evento(espera if paso == 1 else 0.05, VELOCIDAD, v)
        anterior, espera = velocidad, duracion - 0.45
    return datos


# ---------- Control del emulador ----------
def adb(*orden):
    return subprocess.run([ADB, "-e", *orden], check=True, capture_output=True).stdout


def falta_objeto():
    """Mira si sigue el aviso inferior ("Tap on a surface..."), que tiene letras blancas."""
    imagen = adb("exec-out", "screencap")
    ancho = struct.unpack("<I", imagen[:4])[0]
    blancos = 0
    for y in range(2120, 2170, 2):
        for x in range(60, 560, 2):
            i = 16 + (y * ancho + x) * 4
            blancos += min(imagen[i : i + 3]) > 235
    return blancos > 60


def main():
    espera = float(sys.argv[1]) if len(sys.argv) > 1 else 10
    adb("shell", "am", "force-stop", APP)
    adb("shell", "input", "keyevent", "HOME")
    print(f"La demostración empieza en {espera:g} segundos...")
    time.sleep(espera)

    with tempfile.NamedTemporaryFile(suffix=".macro") as archivo:
        archivo.write(crear_recorrido())
        archivo.flush()
        adb("emu", "automation", "play", archivo.name)
        inicio = time.time()
        time.sleep(1.8)
        adb("shell", "am", "start", "-n", f"{APP}/.HelloArActivity")

        time.sleep(max(0, 20.5 - (time.time() - inicio)))
        colocado = False
        for x, y in ((540, 1250), (620, 1180), (480, 1330), (680, 1330), (560, 1420)):
            adb("shell", "input", "tap", str(x), str(y))
            time.sleep(0.5)
            if not falta_objeto():
                colocado = True
                break
        print("Robot colocado." if colocado else "No se encontró la malla.")

        time.sleep(max(0, 44 - (time.time() - inicio)))
    if colocado and not falta_objeto():
        print("Listo: ARCore mantuvo el seguimiento.")
    else:
        print("Esta toma no salió bien. Vuelve a ejecutar el script.")


if __name__ == "__main__":
    main()
