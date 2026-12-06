"""Genera la v3 visual con Inventor 2026 y pywin32.

Ejecutar en Windows: py -3.12 generar_modelos_v3.py
"""

from collections import Counter
from math import cos, dist, pi, sin
from pathlib import Path
import os
import sys

import pywintypes
from win32com.client import Dispatch, GetActiveObject

sys.dont_write_bytecode = True
import generar_modelos_v2 as cad

RAIZ = Path(__file__).resolve().parent
PIEZAS = RAIZ / "v3_piezas"
F0 = "F0_E18_prueba_v3"
TRAMO = "Tramo_FinLinea_v3"
X, Y, Z = cad.X, cad.Y, cad.Z
ESTACIONES = tuple(nombre + "_v3" for nombre in cad.NOMBRES)
INTERSECCION = 74243
STUDIO = "{F3D38928-74D1-4814-8C24-A74CE8F3B2E3}"
PALETA_NUEVA = {
    "Caucho negro": ((30, 33, 35), 0, "InvGen-038-1-2"),
    "Madera": ((179, 138, 85), 0, "Wood-117"),
    "Rojo sólido": ((200, 34, 41), 0, None),
    "Verde sólido": ((35, 160, 96), 0, None),
    "Negro mate": ((35, 37, 39), 0, None),
    "Epoxi gris": ((181, 188, 194), 0, None),
    "Cinta empaque": ((194, 148, 78), 0.12, None),
    "Blanco señal": ((237, 240, 237), 0, "Paint-056"),
    "Azul máquina": ((0, 84, 150), 0, "Paint-064"),
    "Amarillo seguridad": ((247, 184, 13), 0, "Paint-079"),
}


def quitar(equipo, *sufijos):
    """Retira ocurrencias del diseño en memoria antes de construir la v3."""
    excluidas = {f"{equipo.prefijo}_{sufijo}" for sufijo in sufijos}
    equipo.instancias[:] = [i for i in equipo.instancias if i.pieza.nombre not in excluidas]


def varilla(equipo, nombre, a, b, diametro, acabado):
    equipo.cilindro(nombre, diametro, dist(a, b), acabado, [a],
                    tuple(fin - inicio for inicio, fin in zip(a, b)))


def cable(equipo, nombre, puntos, diametro=16):
    # Racores cilíndricos enlazan los tramos rectos de tubo flexible simplificado.
    for n, (a, b) in enumerate(zip(puntos, puntos[1:]), 1):
        varilla(equipo, f"{nombre}_{n}", a, b, diametro, "Caucho negro")


def botonera(equipo, nombre, x, y, z):
    equipo.cilindro(f"{nombre}_Base", 55, 20, "Amarillo seguridad", [(x, y, z)], Y)
    equipo.cilindro(f"{nombre}_Hongo", 40, 20, "Rojo sólido", [(x, y - 20, z)], Y)


def baliza(equipo, nombre, x, y, z):
    equipo.cilindro(f"{nombre}_Soporte", 35, 100, "Inox", [(x, y, z)])
    for i, acabado in enumerate(("Verde", "Ámbar", "Rojo")):
        equipo.cilindro(f"{nombre}_{i+1}", 62, 56, acabado, [(x, y, z + 100 + i * 56)])
    equipo.cilindro(f"{nombre}_Tapa", 62, 12, "Antracita", [(x, y, z + 268)])


def fotocelda(e, nombre, x, ancho, z=875):
    quitar(e, f"{nombre}_Soporte_L", f"{nombre}_Fotocelda")
    contorno = [(0, 0), (16, 0), (16, 113), (67, 113), (67, 129), (0, 129)]
    e.perfil(f"{nombre}_Soporte_L", [contorno], 24, "Inox",
             [((x - 12, -115, z - 154), X), ((x + 12, ancho + 115, z - 154), (-1, 0, 0))])
    e.caja(f"{nombre}_Fotocelda", (20, 30, 50), "Antracita", [(x - 10, ancho + 50, z - 25)])
    e.cilindro(f"{nombre}_Lente", 14, 6, "Vidrio HMI", [(x, ancho + 44, z)], Y)
    e.caja(f"{nombre}_Reflector", (20, 12, 50), "Banda blanca", [(x - 10, -60, z - 25)])
    cable(e, f"{nombre}_Flexible", [(x, ancho + 74, z - 13), (x, ancho + 100, 585), (x, ancho - 18, 585)])


def banda(e, x, largo, ancho, nombre_sensor, x_sensor):
    # Se conservan las superficies y barandas existentes. La carcasa del reductor
    # queda completamente fuera del ancho de paso.
    quitar(e, "Reductor", "Motor")
    e.caja("Reductor", (150, 125, 165), "Antracita", [(x + 10, ancho + 23, 595)])
    e.cilindro("Motor", 120, 180, "Antracita", [(x + 85, ancho + 148, 682)], Y)
    e.cilindro("Motor_Aleta", 145, 7, "Antracita",
               [(x + 85, ancho + 163 + i * 23, 682) for i in range(6)], Y)
    e.cilindro("Motor_Tapa", 125, 20, "Antracita", [(x + 85, ancho + 328, 682)], Y)
    e.cilindro("Tapa_Tambor", 84, 15, "Inox", [(x + 45, -15, 705), (x + 45, ancho, 705)], Y)
    e.caja("Bornes", (70, 68, 35), "Antracita", [(x + 51, ancho + 220, 742)])
    e.caja("Bandeja_Cables", (largo - 110, 54, 32), "Inox", [(x + 60, ancho - 62, 585)])
    cable(e, "Flexible_Motor", [(x + 112, ancho + 270, 754), (x + 177, ancho + 190, 594), (x + 177, ancho - 18, 597)])
    poste = x + min(280, largo / 5)
    e.caja("Paro_Poste", (44, 44, 920), "Inox", [(poste, -209, 20)])
    e.cilindro("Paro_Pie", 118, 20, "Inox", [(poste + 22, -187, 0)])
    e.caja("Paro_Caja", (85, 55, 100), "Amarillo seguridad", [(poste - 20, -224, 905)])
    botonera(e, "Paro", poste + 22, -241, 954)
    fotocelda(e, nombre_sensor, x_sensor, ancho)


def panel_celda(e, nombre, origen, ancho, alto, eje):
    # Marco de sección rectangular pasante y lámina independiente.
    # Para un panel normal a Y, el X local del perfil apunta a −X global.
    sx = -1 if eje == Y else 1
    fuera = [(0, 0), (sx * ancho, 0), (sx * ancho, alto), (0, alto)]
    dentro = [(sx * 25, 25), (sx * (ancho - 25), 25),
              (sx * (ancho - 25), alto - 25), (sx * 25, alto - 25)]
    e.perfil(f"{nombre}_Marco", [fuera, dentro], 28, "Amarillo seguridad", [(origen, eje)])
    dx, dy, dz = origen
    if eje == Y:
        e.caja(f"{nombre}_Policarbonato", (ancho - 50, 10, alto - 50), "Policarbonato",
               [(dx + 25, dy + 9, dz + 25)])
    else:
        e.caja(f"{nombre}_Policarbonato", (10, ancho - 50, alto - 50), "Policarbonato",
               [(dx + 9, dy + 25, dz + 25)])


def robot(e):
    quitar(e, "Pata", "Travesano_Superior", "Larguero_Superior", "Viga_Central",
           "Cabezal_Hexagonal", "Aro_Cabezal", "Brazo_1", "Brazo_2", "Brazo_3",
           "Guarda_Panel", "Guarda_Marco")
    e.caja("Pata", (80, 80, 2130), "Inox", [(x, y, 0) for x in (2380, 3660) for y in (-310, 830)])
    e.caja("Travesano_Techo", (80, 1220, 80), "Inox", [(x, -310, 2130) for x in (2380, 3660)])
    e.caja("Larguero_Techo", (1200, 80, 80), "Inox", [(2460, y, 2130) for y in (-310, 830)])
    e.caja("Panel_Techo", (432, 1076, 20), "Blanco señal", [(x, -235, 2210) for x in (2405, 2840, 3275)])
    panel_celda(e, "Guarda_Posterior", (2458, 854, 80), 1205, 2045, Y)
    panel_celda(e, "Puerta", (2466, -276, 80), 660, 2038, Y)
    panel_celda(e, "Guarda_Frontal", (3142, -276, 80), 512, 2038, Y)
    for entrada, x in (("Entrada", 2406), ("Salida", 3690)):
        for sufijo, y, ancho in (("Izquierda", -231, 185), ("Derecha", 647, 184)):
            panel_celda(e, f"{entrada}_{sufijo}", (x, y, 80), ancho, 2045, X)
        panel_celda(e, f"{entrada}_Dintel", (x, -46, 1210), 693, 915, X)
        panel_celda(e, f"{entrada}_Faldon", (x, -46, 80), 693, 530, X)
    e.cilindro("Bisagra_Puerta", 28, 64, "Antracita", [(2468, -285, z) for z in (420, 1650)])
    e.caja("Tirador_Puerta", (25, 34, 180), "Antracita", [(3088, -310, 950)])
    e.caja("Interruptor_Puerta", (47, 40, 78), "Rojo sólido", [(3102, -317, 1390)])
    baliza(e, "Baliza_Celda", 3510, -173, 2230)
    e.caja("Camara_Soporte", (38, 38, 326), "Inox", [(2520, 281, 1884)])
    e.caja("Camara_Vision", (60, 60, 100), "Antracita", [(2509, 270, 1784)])
    e.cilindro("Camara_Lente", 44, 22, "Vidrio HMI", [(2539, 300, 1762)])
    e.caja("Soporte_Delta", (75, 780, 105), "Inox", [(2762, -90, 2110)])

    hexagono = [(300 * cos(i * pi / 3), 300 * sin(i * pi / 3)) for i in range(6)]
    e.prisma("Delta_Cabezal", hexagono, 80, "Blanco señal", (2800, 300, 2030))
    e.cilindro("Delta_Tapa", 450, 36, "Azul máquina", [(2800, 300, 1994)])
    # La placa en U y las varillas dejan libre el pasillo X del eje lineal.
    placa = [(0, 0), (440, 0), (440, 78), (100, 78), (100, 292), (440, 292), (440, 370), (0, 370)]
    e.prisma("Delta_Plato_Inferior", placa, 28, "Inox", (2570, 115, 1048))
    angulos = (pi / 2, 7 * pi / 6, 11 * pi / 6)
    apoyos = ((2925, 465), (2620, 300), (2925, 135))
    codos = ((2860, 590), (2520, 281), (2860, 8))
    for i, (angulo, (lx, ly), (ex, ey)) in enumerate(zip(angulos, apoyos, codos), 1):
        mx, my = 2800 + 190 * cos(angulo), 300 + 190 * sin(angulo)
        # Tres motores iguales, con ejes orientados radialmente a 120°.
        e.cilindro("Delta_Motor", 110, 160, "Antracita",
                   [(mx, my, 1970)], (cos(angulo), sin(angulo), 0))
        largo = dist((mx, my, 1940), (ex, ey, 1720))
        e.caja(f"Delta_Brazo_Superior_{i}", (46, 56, largo), "Blanco señal",
               [(mx + 5, my, 1940)], (ex - mx, ey - my, -220))
        # Ambos extremos de cada pareja se trasladan igual para mantener el paralelismo.
        for j, offset in enumerate((-16, 16), 1):
            varilla(e, f"Delta_Varilla_{i}_{j}", (ex + offset, ey, 1730),
                    (lx + offset, ly, 1076), 19, "Carbono")

def ventana(e, nombre, x, y, z, largo, alto):
    borde = [(0, 0), (-largo, 0), (-largo, alto), (0, alto)]
    luz = [(-20, 20), (20 - largo, 20), (20 - largo, alto - 20), (-20, alto - 20)]
    e.perfil(f"{nombre}_Marco", [borde, luz], 28, "Azul máquina", [((x, y, z), Y)])
    e.caja(f"{nombre}_Cristal", (largo - 40, 10, alto - 40), "Policarbonato",
           [(x + 20, y + 10, z + 20)])


def termoformadora(e):
    quitar(e, "Formado_Carcasa", "Sellador_Carcasa", "Placa_Azul_Formado", "Placa_Azul_Sellado",
           "HMI", "Pantalla", "Pata", "Faldon", "Franja_Carcasa")
    cad.soportes(e, 7000, 3200, -250, 1100, 600, 6, 95, 65)
    for lado in (-178, 756):
        paso = 1400
        e.caja("Faldon", (paso - 3, 22, 135), "Inox",
               [(3200 + paso * i, lado, 625) for i in range(5)])
    e.caja("Franja_Carcasa", (6997, 12, 32), "Azul máquina",
           [(3200, y, 684) for y in (-190, 778)])
    for n, x, z, largo, alto in (("Formado", 3860, 1020, 600, 400),
                                   ("Sellado", 6500, 1110, 800, 490)):
        e.caja(f"{n}_Tapa_R20", (largo, 1100, 66), "Blanco señal", [(x, -250, z + alto - 66)])
        e.caja(f"{n}_Tapa_Posterior_R20", (largo - 6, 64, alto - 69), "Blanco señal",
               [(x + 3, 786, z)])
        e.caja(f"{n}_Panel_Lateral", (60, 1030, alto - 69), "Blanco señal",
               [(u, -185, z) for u in (x + 3, x + largo - 63)])
        exterior = [(0, 0), (6 - largo, 0), (6 - largo, alto - 69), (0, alto - 69)]
        interior = [(-78, 88), (84 - largo, 88), (84 - largo, alto - 121), (-78, alto - 121)]
        e.perfil(f"{n}_Panel_Frontal", [exterior, interior], 65, "Blanco señal",
                 [((x + 3, -250, z), Y)])
        ventana(e, n, x + 81, -263, z + 88, largo - 162, alto - 209)

    # Película continua del rodillo inferior a la cara inferior del molde.
    # La sección mide 1 mm perpendicular a la tangente de avance.
    fin = (-205, 216)
    largo = dist((0, 0), fin)
    normal = (-fin[1] / largo, fin[0] / largo)
    seccion = [(0, 0), fin, (fin[0] + normal[0], fin[1] + normal[1]), normal]
    e.prisma("Pelicula_1mm", seccion, 570, "Película", (3530, 15, 533), Y)
    e.cilindro("HMI_Pivote", 54, 68, "Inox", [(5535, -703, 1335)], Y)
    e.caja("HMI_Brazo", (64, 280, 48), "Inox", [(5503, -945, 1339)])
    e.cilindro("HMI_Articulacion", 76, 56, "Antracita", [(5535, -927, 1311)])
    angulo = 12 * pi / 180
    for nombre, acabado, origen, ancho, esp, alto in (
        ("HMI", "Antracita", (5385, -1016, 1310), 300, 22, 220),
        ("HMI_Pantalla", "Vidrio HMI", (5406, -1014, 1337), 258, 8, 173),
    ):
        perfil = [(y * cos(angulo) + z * sin(angulo), -y * sin(angulo) + z * cos(angulo))
                  for y, z in ((0, 0), (esp, 0), (esp, alto), (0, alto))]
        e.prisma(nombre, perfil, ancho, acabado, origen, X)
    e.caja("Botonera", (330, 44, 95), "Tablero gris", [(5365, -690, 1120)])
    e.cilindro("Boton_Marcha", 30, 14, "Verde sólido", [(5410, -704, 1168)], Y)
    e.cilindro("Boton_Parada", 30, 14, "Rojo sólido", [(5480, -704, 1168)], Y)
    botonera(e, "Boton_Emergencia", 5630, -710, 1168)


def inspeccion(e):
    quitar(e, "Detector_Arco", "Detector_Franja_Superior", "Detector_Franja_Lateral", "Codificador")
    # La luz del arco rebasa ambos bordes de la banda en 32 mm.
    arco = [(0, 0), (78, 0), (78, 317), (742, 317), (742, 0), (820, 0), (820, 374),
            (800, 403), (780, 410), (40, 410), (20, 403), (0, 374)]
    e.prisma("Detector_Arco_R12", arco, 400, "Blanco señal", (12800, -110, 800), X)
    borde = [(0, 0), (32, 0), (32, 317), (696, 317), (696, 0), (728, 0),
             (728, 345), (0, 345)]
    e.prisma("Detector_Borde_Azul", borde, 17, "Azul máquina", (12783, -64, 800), X)
    e.caja("Detector_Pantalla", (160, 128, 30), "Antracita", [(12855, -36, 1210)])
    e.caja("Detector_Vidrio", (124, 91, 6), "Vidrio HMI", [(12873, -18, 1240)])
    e.caja("Codificador_Cabezal", (110, 125, 85), "Antracita", [(12445, 230, 925)])
    e.cilindro("Codificador_Boquilla", 24, 28, "Inox", [(12498, 292, 897)])
    # Tapa abierta hacia el lado exterior de la tolva, fuera de la descarga.
    e.prisma("Rechazo_Tapa_Abierta", [(0, 0), (-13, 3), (-127, 369), (-114, 373)],
             400, "Inox", (14200, -404, 320), X)
    e.cilindro("Rechazo_Bisagra", 19, 60, "Inox", [(x, -405, 320) for x in (14236, 14504)], X)
    e.caja("Rechazo_Letrero", (135, 8, 65), "Amarillo seguridad", [(14328, -409, 190)])
    e.caja("Rechazo_Franja_Letrero", (75, 4, 13), "Negro mate", [(14358, -413, 216)])


def encajado(e):
    quitar(e, "Caja_Cerrada", "Cinta_Superior")
    e.caja("Caja_Plegada", (490, 220, 27), "Kraft",
           [(15550 + i * 4, 629, 800 + i * 27) for i in range(5)])
    x, y, z = 16480, 645, 800
    e.caja("Muestra_Caja_Base", (345, 235, 10), "Kraft", [(x, y, z)])
    e.caja("Muestra_Caja_Lado", (345, 10, 125), "Kraft", [(x, u, z + 10) for u in (y, y + 225)])
    e.caja("Muestra_Caja_Fondo", (10, 215, 125), "Kraft", [(u, y + 10, z + 10) for u in (x, x + 335)])
    seccion = [(0, 0), (8, 0), (65, 54), (60, 62)]
    for n, origen, eje, ancho in (
        ("Frente", (x, y, z + 135), X, 345),
        ("Posterior", (x + 345, y + 235, z + 135), (-1, 0, 0), 345),
        ("Izquierda", (x, y + 235, z + 135), (0, -1, 0), 235),
        ("Derecha", (x + 345, y, z + 135), Y, 235),
    ):
        # El perfil sale hacia fuera de la caja abierta.
        e.prisma(f"Muestra_Aleta_{n}", [(-a, b) for a, b in seccion], ancho, "Kraft", origen, eje)
    e.perfil("Rollo_Cinta", [[(62 * cos(i * pi/16), 62 * sin(i * pi/16)) for i in range(32)],
                            [(45 * cos(i * pi/16), 45 * sin(i * pi/16)) for i in range(32)]],
             48, "Cinta empaque", [((16180, -174, 800), Z)])
    # Estiba 1200 × 1000 × 144. Los tablones y tacos se reutilizan.
    px, py = 16300, -1510
    e.caja("Estiba_Tabla_Superior", (1200, 160, 22), "Madera",
           [(px, py + i * 210, 122) for i in range(5)])
    apoyo = [(0, 0), (1000, 0), (1000, 122), (0, 122)]
    huecos = [[(a, 22), (b, 22), (b, 100), (a, 100)] for a, b in ((145, 427.5), (572.5, 855))]
    e.perfil("Estiba_Apoyo", [apoyo, *huecos], 145, "Madera",
             [((px + i * 527.5, py, 0), X) for i in range(3)])
    e.caja("Estiba_Caja", (510, 450, 365), "Kraft", [(px + i, py + 115, 144) for i in (55, 615)])


def planta(e):
    quitar(e, "Losa")
    e.caja("Losa", (20000, 4000, 20), "Epoxi gris", [(-900, -1700, -20)])
    e.caja("Celda_Borde", (1512, 84, 2), "Amarillo seguridad",
           [(2300, y, 0) for y in (-410, 948)])
    franja = [(0, 0), (36, 0), (120, 84), (84, 84)]
    e.perfil("Celda_Diagonal_Negra", [franja], 1, "Negro mate",
             [((x, y, 2), Z) for x in range(2300, 3651, 280) for y in (-410, 948)])
    e.caja("SCADA_Base", (315, 315, 30), "Antracita", [(900, -1100, 0)])
    e.caja("SCADA_Columna", (110, 110, 1210), "Inox", [(1002, -998, 30)])
    e.caja("SCADA_Consola", (485, 122, 318), "Tablero gris", [(815, -1065, 1220)])
    e.caja("SCADA_Pantalla", (385, 15, 233), "HMI", [(865, -1080, 1272)])
    e.caja("SCADA_Vidrio", (350, 4, 200), "Vidrio HMI", [(882, -1084, 1288)])
    e.caja("Canaleta_Poste", (86, 86, 2740), "Inox", [(x, 1110, 0) for x in (3920, 18350)])
    e.caja("Canaleta_Aerea", (14430, 140, 95), "Inox", [(3963, 1084, 2740)])
    e.caja("Canaleta_Bajada_Gabinete", (65, 52, 740), "Antracita", [(18360, 812, 2000)])
    e.caja("Canaleta_Ramal", (65, 283, 50), "Inox", [(18360, 812, 2740)])
    e.caja("Seguridad_Poste", (32, 32, 1390), "Inox",
           [(x, y, 0) for x, y in ((2185, -633), (15330, -1130))])
    e.caja("Seguridad_Placa", (205, 10, 155), "Amarillo seguridad",
           [(x, y, 1278) for x, y in ((2100, -641), (15245, -1138))])
    triangulo = [(0, 0), (-84, 0), (-42, 75)]
    e.perfil("Seguridad_Triangulo", [triangulo], 3, "Negro mate",
             [((x, y, 1317), Y) for x, y in ((2160, -644),)])


def modelos():
    f0, equipos = cad.modelos()
    f0.nombre = F0
    for e, nombre in zip(equipos, ESTACIONES):
        e.nombre = nombre
    bt01, r01, e16, bt02, e18, e19, pl = equipos
    quitar(bt02, "Muestra_Queso", "Muestra_Pelicula")
    banda(f0, 0, 1500, 300, "PE03", 1050)
    for equipo, sx, ancho in ((f0, 1125, 300), (e18, 14336, 600)):
        quitar(equipo, "Placa_Actuador")
        equipo.caja("Placa_Actuador", (150, 120, 20), "Inox", [(sx - 44, ancho + 90, 780)])
    banda(bt01, 0, 3000, 600, "PE01", 2130)
    banda(bt02, 10200, 2000, 600, "PE03", 12020)
    banda(e18, 12200, 3000, 600, "Entrada_Tunel", 12650)
    robot(r01)
    termoformadora(e16)
    inspeccion(e18)
    encajado(e19)
    planta(pl)
    return f0, equipos

def radio(pieza):
    n = pieza.nombre
    if n.endswith("_R20"):
        return 20
    if n.endswith("_R12") or n.endswith("_Delta_Tapa"):
        return 12
    if n.endswith(("_Pata", "_Larguero")) or "_Delta_Brazo_Superior_" in n:
        return 4
    return 0


def dibujar(app, pieza, biblioteca, ajustes):
    r = radio(pieza)
    if not r:
        return cad.dibujar_pieza(app, pieza, biblioteca)

    # Usa el mismo perfil que la v2 y añade un redondeo nativo de Inventor.
    doc = cad.v1.documento_nuevo(app, cad.v1.PIEZA, False)
    try:
        cd = doc.ComponentDefinition
        tg = app.TransientGeometry
        sketch = cd.Sketches.Add(cd.WorkPlanes.Item(3))
        if pieza.perfil == "rectangulo":
            dx, dy, dz = pieza.medidas
            sketch.SketchLines.AddAsTwoPointRectangle(tg.CreatePoint2d(0, 0),
                                                       tg.CreatePoint2d(dx / 10, dy / 10))
        elif pieza.perfil == "circulo":
            diam, dz = pieza.medidas
            sketch.SketchCircles.AddByCenterRadius(tg.CreatePoint2d(0, 0), diam / 20)
        else:
            perfiles, dz = pieza.medidas
            for perfil in perfiles:
                puntos = [tg.CreatePoint2d(x / 10, y / 10) for x, y in perfil]
                ls = sketch.SketchLines
                anterior = ls.AddByTwoPoints(puntos[0], puntos[1])
                inicio = anterior.StartSketchPoint
                for punto in puntos[2:]:
                    anterior = ls.AddByTwoPoints(anterior.EndSketchPoint, punto)
                ls.AddByTwoPoints(anterior.EndSketchPoint, inicio)
        ex = cd.Features.ExtrudeFeatures
        defn = ex.CreateExtrudeDefinition(sketch.Profiles.AddForSolid(True), cad.v1.CUERPO_NUEVO)
        defn.SetDistanceExtent(dz / 10, cad.v1.SENTIDO_POSITIVO)
        ex.Add(defn)
        sketch.Visible = False
        bordes = app.TransientObjects.CreateEdgeCollection()
        for borde in cd.SurfaceBodies.Item(1).Edges:
            if pieza.perfil != "rectangulo":
                # Redondea únicamente aristas longitudinales del arco, o aros de la tapa.
                a, b = borde.StartVertex, borde.StopVertex
                if pieza.perfil == "poligono" and (a is None or b is None or abs(a.Point.Z - b.Point.Z) < 1):
                    continue
                if pieza.perfil == "circulo" and a is not None and b is not None and abs(a.Point.Z-b.Point.Z) > 0.1:
                    continue
            bordes.Add(borde)
        try:
            cd.Features.FilletFeatures.AddSimple(bordes, r / 10)
        except pywintypes.com_error as error:
            ajustes.append(f"{pieza.nombre}: Inventor rechazó R{r} ({error}).")
        if cd.SurfaceBodies.Count != 1 or not cd.SurfaceBodies.Item(1).IsSolid:
            raise ValueError(f"{pieza.nombre}: se esperaba un sólido.")
        acabado = cad.apariencia(app, doc, pieza.acabado, biblioteca)
        doc.SaveAs(str(PIEZAS / f"{pieza.nombre}.ipt"), False)
        return acabado
    finally:
        doc.Close(True)


def recuperar_acabado(app, pieza, ajustes):
    ruta = PIEZAS / f"{pieza.nombre}.ipt"
    doc = app.Documents.Open(str(ruta), False)
    try:
        cd = doc.ComponentDefinition
        if cd.SurfaceBodies.Count != 1 or not cd.SurfaceBodies.Item(1).IsSolid:
            raise ValueError(f"{ruta.name}: la pieza recuperada no contiene un solo sólido.")
        if radio(pieza) and not cd.Features.FilletFeatures.Count:
            ajustes.append(f"{ruta.name}: se guardó sin el redondeo R{radio(pieza)}.")
        activo = doc.ActiveAppearance
        if activo.DisplayName != pieza.acabado:
            return activo.DisplayName
        rgb, transparencia, _ = cad.PALETA[pieza.acabado]
        return f"RGB {rgb}" + (f", transparencia {transparencia:.0%}" if transparencia else "")
    finally:
        doc.Close(True)


def corredores(nombre):
    """Devuelve los volúmenes a respetar, con el margen incorporado."""
    def banda(nombre, x0, x1, y):
        return nombre, (x0, 0, 800.002), (x1, y, 830)

    def paso(nombre, x0, x1, yc):
        return nombre, (x0, yc - 80, 800.002), (x1, yc + 80, 880)

    def movil(nombre, a, b):
        return nombre, tuple(x - 30 for x in a), tuple(x + 30 for x in b)

    if nombre == F0:
        return (
            banda("Altura libre F0", 0, 1500, 300),
            paso("Producto F0", 0, 1500, 150),
            movil("F0_Vastago", (1110, 100, 805), (1190, 350, 845)),
            ("Rechazo F0 horizontal", (1070, -210, 800.002), (1230, 230, 880)),
            ("Caída a contenedor F0", (1070, -205, 20.002), (1230, -45, 880)),
        )
    return (
        banda("Altura libre BT01", 0, 3000, 600),
        banda("Altura libre E16", 3200, 10200, 600),
        banda("Altura libre BT02", 10200, 12200, 600),
        banda("Altura libre E18", 12200, 15200, 600),
        paso("Producto en línea y mesa", 0, 17200, 300),
        movil("R01_Carro_X", (2700, 200, 1450), (3550, 400, 1600)),
        movil("R01_Eje_Z", (2760, 260, 880), (3490, 340, 1450)),
        movil("R01_Ventosa", (2770, 270, 850), (3480, 330, 1000)),
        ("Producto elevado R01", (2720, 220, 800.002), (3530, 380, 1000)),
        movil("E16_Sellador_Placa", (6600, 0, 850), (7200, 600, 1000)),
        movil("E18_Vastago", (14310, 400, 810), (14410, 650, 860)),
        ("Rechazo E18 horizontal", (14280, -280, 800.002), (14440, 380, 880)),
        ("Caída a contenedor E18", (14280, -275, 20.002), (14440, -75, 880)),
    )


def solapan(a, b, c, d):
    return all(min(x1, y1) - max(x0, y0) > 0.002
               for x0, x1, y0, y1 in zip(a, b, c, d))


def verificar_holgura(app, nombre, funcionales):
    doc = app.Documents.Open(str(RAIZ / f"{nombre}.iam"), False)
    tg = app.TransientGeometry
    brep = app.TransientBRep
    zonas = []
    for etiqueta, minimo, maximo in corredores(nombre):
        caja = tg.CreateBox()
        caja.MinPoint = tg.CreatePoint(*(x / 10 for x in minimo))
        caja.MaxPoint = tg.CreatePoint(*(x / 10 for x in maximo))
        zonas.append((etiqueta, minimo, maximo, brep.CreateSolidBlock(caja)))
    conflictos = []

    def recorrer(definicion):
        for occ in definicion.Occurrences:
            pieza = occ.Definition.Document
            n = Path(pieza.FullFileName).stem
            if pieza.DocumentType == cad.v1.ENSAMBLE:
                recorrer(occ.Definition)
                continue
            if n in funcionales or n.endswith("_Cilindro_Cuerpo"):
                # Interfaces originales y contactos funcionales deliberados.
                continue
            minimo, maximo = cad.caja_mm(occ.PreciseRangeBox)
            candidatas = [(etiqueta, sólido) for etiqueta, a, b, sólido in zonas
                          if solapan(minimo, maximo, a, b)]
            if not candidatas:
                continue
            cuerpo = brep.Copy(occ.Definition.SurfaceBodies.Item(1))
            brep.Transform(cuerpo, occ.Transformation)
            for etiqueta, sólido in candidatas:
                prueba = brep.Copy(cuerpo)
                brep.DoBoolean(prueba, sólido, INTERSECCION)
                if prueba.Faces.Count:
                    conflictos.append((occ.Name, etiqueta))

    try:
        recorrer(doc.ComponentDefinition)
    finally:
        doc.Close(True)
    return conflictos


def studio_com(app):
    try:
        addon = app.ApplicationAddIns.ItemById(STUDIO)
        if not addon.Activated:
            return "Inventor Studio está instalado, pero su complemento no estaba activo."
        interfaz = addon.Automation
        if interfaz is not None:
            interfaz._oleobj_.GetTypeInfo()
        return "La interfaz COM disponible no expuso un método de render de Inventor Studio."
    except (AttributeError, pywintypes.com_error) as exc:
        return f"Inventor Studio está instalado, pero su automatización COM no está disponible ({exc})."


def captura_robot(app, doc, ruta):
    doc.Activate()
    vista = app.ActiveView
    try:
        vista.DisplayMode = cad.REALISTA
        estilo = "Realista"
    except pywintypes.com_error:
        vista.DisplayMode = cad.v1.SOMBREADO_CON_ARISTAS
        estilo = "Sombreado con aristas"
    tg = app.TransientGeometry
    camara = vista.Camera
    minimo, maximo = cad.caja_mm(doc.ComponentDefinition.PreciseRangeBox)
    x, y, z = ((a + b) / 20 for a, b in zip(minimo, maximo))
    d = max(b - a for a, b in zip(minimo, maximo)) / 10
    # Ángulo bajo para mostrar los motores y varillajes por debajo del techo.
    camara.Target = tg.CreatePoint(x, y, z)
    camara.Eye = tg.CreatePoint(x - 0.36 * d, y - d, z + 0.14 * d)
    camara.UpVector = tg.CreateUnitVector(0.0504, 0.14, 1.1296)
    camara.Perspective = False
    camara.Fit()
    camara.ApplyWithoutTransition()
    vista.Update()
    vista.SaveAsBitmap(str(ruta), 2200, 1250)
    with ruta.open("rb") as imagen:
        if imagen.read(8) != b"\x89PNG\r\n\x1a\n":
            raise ValueError(f"PNG inválido: {ruta.name}")
    return estilo


def vistas_adicionales(app):
    vistas = {}
    for nombre, sufijo in ((ESTACIONES[1], "Celda_R01"), (ESTACIONES[2], "Termoformadora_E16")):
        doc = app.Documents.Open(str(RAIZ / f"{nombre}.iam"), True)
        try:
            png = f"{TRAMO}_{sufijo}.png"
            capturar = captura_robot if sufijo == "Celda_R01" else cad.capturar
            vistas[png] = capturar(app, doc, RAIZ / png)
        finally:
            doc.Close(True)
    return vistas


def relaciones(nombre, equipos, principal):
    vínculos = Counter((e.nombre, i.pieza.nombre) for e in equipos for i in e.instancias)
    if principal:
        vínculos.update((nombre, e.nombre) for e in equipos)
    return vínculos


def informe(resultados, cajas_v2, cajas_v3, estaciones, estilos, acabados, errores, alertas):
    texto = [
        "# Verificación de los modelos v3", "",
        "| Ensamble | Ocurrencias | IPT nuevos | STEP (bytes) | Caja XYZ (mm) |",
        "|---|---:|---:|---:|---|",
    ]
    for nombre, (ocurrencias, archivos, (a, b), _) in resultados.items():
        dimensiones = cad.xyz_texto(tuple(y - x for x, y in zip(a, b)))
        bytes_step = (RAIZ / f"{nombre}.stp").stat().st_size
        texto.append(f"| {nombre} | {ocurrencias} | {archivos} | {bytes_step} | {dimensiones} |")
    texto.extend([
        "", "El total del tramo incluye siete subensambles. Los STEP se verificaron "
        "como AP214, en milímetros, con el mismo árbol de ocurrencias que los IAM reabiertos.",
        "", "## Comparativo v2–v3", "",
        "Cajas envolventes en milímetros, mínimo a máximo XYZ, medidas en los sólidos de los IAM guardados.",
        "", "| Pieza | Ensamble v3 | Caja v2 | Caja v3 |", "|---|---|---|---|",
    ])
    for nombre in sorted(cajas_v2):
        anterior = " a ".join(cad.xyz_texto(x) for x in cajas_v2[nombre])
        nuevo = " a ".join(cad.xyz_texto(x) for x in cajas_v3[nombre])
        texto.append(f"| {nombre} | {estaciones[nombre]} | {anterior} | {nuevo} |")
    texto.extend([
        "", "## Holguras", "",
        "Se intersectaron sólidos B-Rep de Inventor con las envolventes de comprobación. "
        "Se agregó un margen de 30 mm por cara en ejes móviles y sobre las trayectorias "
        "de caída hasta la cara superior del fondo de cada contenedor. Se comprobó "
        "la franja vertical de 30 mm sobre todo el ancho de las bandas y el molde. "
        "El paso del producto incluye 30 mm laterales y superiores, con la cara de apoyo "
        "sobre banda, molde o mesa como contacto intencional. Se excluyeron las 28 piezas "
        "funcionales y los alojamientos originales de los vástagos.",
        "", "Envolventes usadas en ausencia de límites de junta de NX. Rechazo −200 mm en Y "
        "en F0 y E18. Robot +650 mm en X y −120 mm en Z. Sellador −100 mm en Z. "
        "Producto de 100 × 100 × 50 mm en el centro de las bandas y descenso sobre "
        "la zona central de cada contenedor. Estos valores acotan la comprobación geométrica.",
        "", "| Ensamble | Ocurrencia | Zona de verificación |", "|---|---|---|",
    ])
    for nombre, cruces in alertas.items():
        for ocurrencia, etiqueta in cruces:
            texto.append(f"| {nombre} | {ocurrencia} | {etiqueta} |")
    if not any(alertas.values()):
        texto.extend(["", "Conflictos detectados en las envolventes comprobadas: **0**."])
    for nombre in alertas:
        texto.extend(["", f"### Envolventes de {nombre}", "",
                      "| Zona | Mínimo XYZ (mm) | Máximo XYZ (mm) |", "|---|---|---|"])
        for etiqueta, a, b in corredores(nombre):
            texto.append(f"| {etiqueta} | {cad.xyz_texto(a)} | {cad.xyz_texto(b)} |")
    texto.extend(["", "## Apariencias y capturas", ""])
    texto.extend(f"- {material} · {', '.join(sorted(valores))}" for material, valores in sorted(acabados.items()))
    texto.extend(f"- {png} · {estilo}" for png, estilo in sorted(estilos.items()))
    texto.extend(["", "## Limitaciones", ""])
    texto.extend(f"- {error}" for error in errores)
    (RAIZ / "verificacion_modelos_v3.md").write_text("\n".join(texto) + "\n", encoding="utf-8")


def main(reanudar=False):
    try:
        app = GetActiveObject("Inventor.Application")
    except pywintypes.com_error:
        app = Dispatch("Inventor.Application")
    if not app.Ready:
        raise RuntimeError("Inventor no está listo.")
    f0, tramo = modelos()
    equipos = (f0, *tramo)
    nombres = {}
    for equipo in equipos:
        for instancia in equipo.instancias:
            pieza = instancia.pieza
            if nombres.setdefault(pieza.nombre, pieza) != pieza:
                raise ValueError(f"Hay dos definiciones para {pieza.nombre}.ipt.")
    if len(f0.instancias) > 90 or sum(len(e.instancias) + 1 for e in tramo) > 450:
        raise ValueError("El diseño supera el presupuesto de ocurrencias.")
    nuevo_iam = {os.path.normcase(str(RAIZ / f"{n}.iam")) for n in (*ESTACIONES, F0, TRAMO)}
    for doc in app.Documents:
        ruta = Path(doc.FullFileName)
        if os.path.normcase(str(ruta)) in nuevo_iam or ruta.parent == PIEZAS:
            raise RuntimeError(f"Cierra {doc.DisplayName} antes de regenerar la v3.")
    anteriores = app.SilentOperation, app.Visible
    try:
        app.SilentOperation = True
        app.Visible = True
        funcionales_f0 = tuple(f0.funcionales)
        funcionales_tramo = tuple(n for e in tramo for n in e.funcionales)
        cad.PIEZAS = RAIZ / "v2_piezas"
        cajas_v2 = cad.inspeccionar(app, "F0_E18_prueba_v2", funcionales_f0, True)
        cajas_v2.update(cad.inspeccionar(app, "Tramo_FinLinea_v2", funcionales_tramo, True))

        cad.PIEZAS = PIEZAS
        cad.PALETA.update(PALETA_NUEVA)
        PIEZAS.mkdir(exist_ok=True)
        biblioteca = cad.biblioteca(app)
        errores = [studio_com(app)]
        acabados = {}
        for e in equipos:
            for pieza in dict.fromkeys(i.pieza for i in e.instancias):
                if reanudar and (PIEZAS / f"{pieza.nombre}.ipt").is_file():
                    fuente = recuperar_acabado(app, pieza, errores)
                else:
                    fuente = dibujar(app, pieza, biblioteca, errores)
                acabados.setdefault(pieza.acabado, set()).add(fuente)
            if e is not f0:
                cad.guardar_ensamble(app, e.nombre, (e,)).Close(True)
            print(f"{e.nombre}: piezas nativas guardadas.", flush=True)
        resultados = {
            F0: cad.exportar_principal(app, F0, (f0,), False),
            TRAMO: cad.exportar_principal(app, TRAMO, tramo, True),
        }
        if (RAIZ / f"{TRAMO}.stp").stat().st_size >= 15_000_000:
            raise ValueError("El STEP del tramo pesa 15 MB o más.")
        cajas_v3 = cad.inspeccionar(app, F0, funcionales_f0, True, relaciones(F0, (f0,), False))
        cajas_v3.update(cad.inspeccionar(app, TRAMO, funcionales_tramo, True,
                                        relaciones(TRAMO, tramo, True)))
        if cajas_v2 != cajas_v3:
            raise ValueError("Las piezas funcionales cambiaron entre versiones.")
        alertas = {
            F0: verificar_holgura(app, F0, funcionales_f0),
            TRAMO: verificar_holgura(app, TRAMO, funcionales_tramo),
        }
        estilos = {n: s for _, _, _, vistas in resultados.values() for n, s in vistas.items()}
        estilos.update(vistas_adicionales(app))
        estaciones = {n: e.nombre for e in equipos for n in e.funcionales}
        informe(resultados, cajas_v2, cajas_v3, estaciones, estilos, acabados, errores, alertas)
        print(f"Holguras: {alertas}. Limitaciones: {errores}", flush=True)
        return int(any(alertas.values()))
    finally:
        app.SilentOperation, app.Visible = anteriores


if __name__ == "__main__":
    raise SystemExit(main("--reanudar" in sys.argv[1:]))

