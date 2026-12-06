"""Modelos visuales v2. Ejecutar con Inventor 2026 y py -3.12 generar_modelos_v2.py."""

from collections import Counter
from dataclasses import dataclass
from math import cos, dist, pi, sin
import os
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

import pywintypes
from win32com.client import Dispatch, GetActiveObject

# Reutiliza las coordenadas de referencia y constantes, sin escribir en la v1.
sys.dont_write_bytecode = True
import generar_modelos as v1


RAIZ = Path(__file__).resolve().parent
PIEZAS = RAIZ / "v2_piezas"
ORIGEN = (0, 0, 0)
Z = (0, 0, 1)
Y = (0, 1, 0)
X = (1, 0, 0)
REALISTA = 8709
NOMBRES = (
    "BT01_Banda_Entrada", "R01_Robot_Delta", "E16_Termoformadora",
    "BT02_Banda_Salida", "E18_Inspeccion", "E19_Encajado", "PL_Planta",
)
NOMBRE_F0 = "F0_E18_prueba_v2"
NOMBRE_TRAMO = "Tramo_FinLinea_v2"
V1 = {nombre: (origen, medidas) for nombre, origen, medidas in v1.PRUEBA + v1.TRAMO}

# RGB de respaldo, transparencia (0 a 1) e identificador de biblioteca.
PALETA = {
    "Inox": ((192, 196, 200), 0, "ACADGen-318-1-2"),
    "Banda blanca": ((245, 245, 245), 0, None),
    "Banda azul": ((0, 92, 169), 0, None),
    "Blanco señal": ((237, 240, 237), 0, None),
    "Azul máquina": ((0, 84, 150), 0, None),
    "Antracita": ((54, 63, 67), 0, None),
    "Carbono": ((53, 56, 61), 0, "ACADGen-109"),
    "Amarillo seguridad": ((247, 184, 13), 0, None),
    "Policarbonato": ((206, 230, 243), 0.84, "InvGen-019-1-2"),
    "Película": ((215, 234, 243), 0.72, None),
    "Película bobinada": ((179, 208, 222), 0.25, None),
    "Tablero gris": ((203, 208, 203), 0, None),
    "Piso": ((190, 196, 202), 0, None),
    "HMI": ((34, 51, 63), 0, None),
    "Vidrio HMI": ((54, 112, 147), 0.08, None),
    "Verde": ((35, 175, 91), 0.35, None),
    "Ámbar": ((255, 171, 26), 0.35, None),
    "Rojo": ((216, 42, 49), 0.35, None),
    "Queso": ((245, 235, 200), 0, None),
    "Kraft": ((196, 160, 110), 0, "InvGen-002"),
    "Cinta kraft": ((163, 121, 76), 0, None),
}


@dataclass(frozen=True)
class Pieza:
    nombre: str
    acabado: str
    perfil: str
    medidas: tuple
    origen: tuple = ORIGEN


@dataclass(frozen=True)
class Instancia:
    pieza: Pieza
    posicion: tuple = ORIGEN
    eje: tuple = Z


class Equipo:
    def __init__(self, nombre, prefijo):
        self.nombre = nombre
        self.prefijo = prefijo
        self.instancias = []
        self.funcionales = []

    def caja(self, nombre, medidas, acabado, posiciones, eje=Z):
        pieza = Pieza(f"{self.prefijo}_{nombre}", acabado, "rectangulo", medidas)
        self.instancias.extend(Instancia(pieza, posicion, eje) for posicion in posiciones)

    def cilindro(self, nombre, diametro, longitud, acabado, posiciones, eje=Z):
        pieza = Pieza(f"{self.prefijo}_{nombre}", acabado, "circulo", (diametro, longitud))
        self.instancias.extend(Instancia(pieza, posicion, eje) for posicion in posiciones)

    def perfil(self, nombre, contornos, longitud, acabado, colocaciones):
        pieza = Pieza(f"{self.prefijo}_{nombre}", acabado, "poligono",
                      (tuple(tuple(puntos) for puntos in contornos), longitud))
        self.instancias.extend(Instancia(pieza, posicion, eje) for posicion, eje in colocaciones)

    def prisma(self, nombre, puntos, longitud, acabado, posicion, eje=Z):
        self.perfil(nombre, [puntos], longitud, acabado, [(posicion, eje)])

    def conservar(self, nombre, acabado, funcional=True):
        origen, medidas = V1[nombre]
        pieza = Pieza(nombre, acabado, "rectangulo", medidas, origen)
        self.instancias.append(Instancia(pieza))
        if funcional:
            self.funcionales.append(nombre)


def soportes(equipo, largo, x0, y0, ancho, alto, cantidad, lado, talla=50, niveladores=True):
    """Patas reutilizadas con discos a ras de piso."""
    puntos = [
        (round(x0 + 100 + i * (largo - 200) / (cantidad - 1)), y)
        for i in range(cantidad) for y in (y0 + lado, y0 + ancho - lado - talla)
    ]
    base = 15 if niveladores else 0
    equipo.caja("Pata", (talla, talla, alto - base), "Inox", [(x, y, base) for x, y in puntos])
    if niveladores:
        equipo.cilindro("Pie_Nivelador", 80, 15, "Inox",
                        [(x + talla / 2, y + talla / 2, 0) for x, y in puntos])


def fotoceldas(equipo, sufijo, x, ancho, altura=860):
    h = altura - 720
    seccion = [(0, 0), (15, 0), (15, h - 15), (55, h - 15), (55, h), (0, h)]
    equipo.perfil(f"{sufijo}_Soporte_L", [seccion], 24, "Inox",
                  [((x - 12, -65, 705), X), ((x + 12, ancho + 65, 705), (-1, 0, 0))])
    equipo.cilindro(f"{sufijo}_Fotocelda", 30, 60, "Antracita",
                    [(x, -65, altura), (x, ancho + 5, altura)], Y)


def banda(equipo, x0, largo, ancho, superficie, acabado, guias_hasta=None):
    equipo.conservar(superficie, acabado)
    soportes(equipo, largo, x0, 0, ancho, 630, round(largo / 1000) + 1, 22)
    equipo.caja("Larguero", (largo, 40, 120), "Inox",
                [(x0, y, 630) for y in (20, ancho - 60)])
    equipo.cilindro("Tambor", 90, ancho, "Inox",
                    [(x, 0, 705) for x in (x0 + 45, x0 + largo - 45)], Y)
    equipo.caja("Travesano", (60, ancho - 120, 60), "Inox",
                [(x0 + 100, 60, 645)])
    guia = guias_hasta or (largo - 40)
    equipo.caja("Baranda", (guia, 10, 40), "Inox",
                [(x0 + 20, y, 830) for y in (-12, ancho + 2)])
    apoyos = [x0 + 90 + i for i in range(0, guia - 80, 500)]
    seccion = [(0, 0), (58, 0), (58, 18), (16, 18), (16, 135), (0, 135)]
    equipo.perfil("Soporte_Baranda", [seccion], 20, "Inox",
                  [((x, -24, 732), X) for x in apoyos] +
                  [((x + 20, ancho + 24, 732), (-1, 0, 0)) for x in apoyos])
    equipo.caja("Reductor", (150, 150, 200), "Antracita", [(x0 + 0, ancho, 600)])
    equipo.cilindro("Motor", 120, 200, "Antracita", [(x0 + 75, ancho + 150, 700)], Y)


def rechazo(equipo, prefijo, nombres_contenedor, soporte_x, ancho, z):
    equipo.conservar(f"{prefijo}_Cilindro_Cuerpo", "Antracita", funcional=False)
    equipo.conservar(f"{prefijo}_Vastago", "Inox")
    for nombre in nombres_contenedor:
        equipo.conservar(nombre, "Inox")
    equipo.caja("Soporte_Actuador", (50, 50, z - 20), "Inox", [(soporte_x, ancho + 115, 20)])
    equipo.caja("Placa_Actuador", (150, 200, 20), "Inox", [(soporte_x - 44, ancho + 20, z - 20)])
    equipo.cilindro("Pie_Actuador", 80, 20, "Inox", [(soporte_x + 25, ancho + 140, 0)])


def robot():
    e = Equipo(NOMBRES[1], "R01")
    e.caja("Pata", (80, 80, 1600), "Inox", [(x, y, 0) for x in (2450, 3140) for y in (-300, 820)])
    e.caja("Travesano_Superior", (100, 1200, 100), "Inox", [(x, -300, 1600) for x in (2440, 3130)])
    e.caja("Larguero_Superior", (690, 80, 100), "Inox", [(2450, y, 1600) for y in (-300, 820)])
    e.caja("Viga_Central", (190, 1200, 75), "Inox", [(2705, -300, 1600)])
    hexagono = [(300 * cos(i * pi / 3), 300 * sin(i * pi / 3)) for i in range(6)]
    e.prisma("Cabezal_Hexagonal", hexagono, 65, "Blanco señal", (2800, 300, 1535))
    e.cilindro("Aro_Cabezal", 455, 22, "Azul máquina", [(2800, 300, 1513)])
    for nombre, acabado in (("R01_Carro_X", "Blanco señal"), ("R01_Eje_Z", "Inox"), ("R01_Ventosa", "Antracita")):
        e.conservar(nombre, acabado)
    for i, angulo in enumerate((pi / 2, 7 * pi / 6, 11 * pi / 6), 1):
        a = (2800 + 190 * cos(angulo), 300 + 190 * sin(angulo), 1513)
        b = (2800 + 44 * cos(angulo + 0.24), 300 + 44 * sin(angulo + 0.24), 1040)
        e.cilindro(f"Brazo_{i}", 40, dist(a, b), "Carbono", [a],
                   tuple(fin - inicio for inicio, fin in zip(a, b)))

    # Dos paneles laterales completos. Los extremos en X quedan abiertos.
    e.caja("Guarda_Panel", (610, 10, 1140), "Policarbonato", [(2530, y, 30) for y in (-269, 859)])
    exterior = [(0, 0), (-690, 0), (-690, 1200), (0, 1200)]
    interior = [(-30, 30), (-660, 30), (-660, 1170), (-30, 1170)]
    e.perfil("Guarda_Marco", [exterior, interior], 26, "Amarillo seguridad",
             [((2490, y, 0), Y) for y in (-277, 851)])
    return e


def termoformadora():
    e = Equipo(NOMBRES[2], "E16")
    e.conservar("E16_Molde", "Banda azul")
    e.conservar("E16_Sellador_Placa", "Inox")
    e.conservar("E16_Sellador_Carcasa", "Blanco señal", funcional=False)
    soportes(e, 7000, 3200, -250, 1100, 600, 6, 95, 65, niveladores=False)
    e.caja("Larguero", (7000, 70, 150), "Inox", [(3200, y, 600) for y in (-150, 680)])
    e.caja("Travesano", (65, 760, 80), "Inox",
           [(x, -80, 665) for x in (3300, 6550, 10035)])
    e.caja("Faldon", (7000, 22, 135), "Blanco señal", [(3200, y, 625) for y in (-178, 756)])
    e.caja("Franja_Carcasa", (7000, 12, 35), "Azul máquina", [(3200, y, 675) for y in (-190, 778)])
    e.cilindro("Bobina_Inferior", 300, 600, "Película bobinada", [(3520, 0, 405)], Y)
    e.cilindro("Bobina_Superior", 250, 600, "Película bobinada", [(6950, 0, 1770)], Y)
    e.cilindro("Eje_Bobina", 50, 760, "Antracita", [(3520, -80, 405), (6950, -80, 1770)], Y)
    e.caja("Montante_Bobina_Inferior", (65, 42, 240), "Inox",
           [(3488, y, 380) for y in (-109, 667)])
    e.caja("Montante_Bobina_Superior", (65, 42, 190), "Inox",
           [(6918, y, 1600) for y in (-109, 667)])
    e.caja("Formado_Carcasa", (600, 1100, 400), "Blanco señal", [(3860, -250, 1000)])
    e.caja("Placa_Azul_Formado", (560, 14, 100), "Azul máquina", [(3880, -264, 1130)])
    e.caja("Placa_Azul_Sellado", (760, 14, 100), "Azul máquina", [(6520, -264, 1240)])
    e.caja("Puente_Carcasa", (90, 80, 350), "Inox",
           [(x, y, 750) for x in (4020, 6860) for y in (-160, 680)])
    e.caja("Tapa_Transparente", (645, 645, 14), "Policarbonato",
           [(x, -22, 1050) for x in (4465, 5140, 5815)])
    e.caja("Tapa_Marco_Longitudinal", (2030, 25, 30), "Inox", [(4460, y, 1035) for y in (-47, 623)])
    e.caja("Tapa_Marco_Transversal", (25, 670, 30), "Inox",
           [(x, -34, 1035) for x in (4450, 5120, 5795, 6460)])
    e.caja("Tapa_Montante", (38, 38, 295), "Inox",
           [(x, y, 750) for x in (4470, 6440) for y in (-45, 620)])
    e.caja("Gabinete", (600, 300, 1800), "Tablero gris", [(5280, -630, 0)])
    e.caja("Puerta_Gabinete", (560, 18, 1660), "Tablero gris", [(5300, -648, 75)])
    e.caja("Manija", (18, 24, 125), "Antracita", [(5790, -672, 780)])
    # Sección Y-Z inclinada 12 grados, extruida a lo ancho de la pantalla (X).
    angulo = 12 * pi / 180
    hmi = lambda w, h: [
        (y * cos(angulo) + z * sin(angulo), -y * sin(angulo) + z * cos(angulo))
        for y, z in ((0, 0), (w, 0), (w, h), (0, h))
    ]
    e.prisma("HMI", hmi(20, 220), 300, "Antracita", (5430, -691, 1290), X)
    e.prisma("Pantalla", hmi(10, 168), 252, "Vidrio HMI", (5454, -696, 1320), X)
    e.cilindro("Base_Baliza", 80, 20, "Antracita", [(5750, -475, 1800)])
    e.cilindro("Mastil_Baliza", 25, 300, "Inox", [(5750, -475, 1820)])
    for indice, color in enumerate(("Verde", "Ámbar", "Rojo")):
        e.cilindro(f"Baliza_{indice + 1}", 70, 70, color, [(5750, -475, 2120 + 70 * indice)])
    e.cilindro("Tapa_Baliza", 70, 14, "Antracita", [(5750, -475, 2330)])
    return e


def inspeccion():
    e = Equipo(NOMBRES[4], "E18")
    banda(e, 12200, 3000, 600, "E18_Superficie", "Banda azul", guias_hasta=1750)
    # Sección Y-Z continua, con chaflanes exteriores y abertura pasante.
    arco = [(0, 0), (100, 0), (100, 300), (700, 300), (700, 0),
            (800, 0), (800, 375), (775, 400), (25, 400), (0, 375)]
    e.prisma("Detector_Arco", arco, 400, "Blanco señal", (12800, -100, 800), X)
    e.caja("Detector_Franja_Superior", (12, 770, 42), "Azul máquina", [(12788, -85, 1120)])
    e.caja("Detector_Franja_Lateral", (390, 12, 42), "Azul máquina",
           [(12800, -112, 1120), (12800, 700, 1120)])
    e.caja("Codificador_Puente", (30, 700, 40), "Inox", [(12485, -50, 1010)])
    e.caja("Codificador_Poste", (30, 36, 265), "Inox",
           [(12485, y, 750) for y in (-50, 614)])
    e.caja("Codificador", (110, 130, 105), "Antracita", [(12445, 230, 925)])
    fotoceldas(e, "Entrada_Tunel", 12650, 600)
    nombres = [n for n in V1 if n.startswith("E18_Rechazo_")]
    rechazo(e, "E18", nombres, 14336, 600, 800)
    return e


def encajado():
    e = Equipo(NOMBRES[5], "E19")
    soportes(e, 2500, 15200, -300, 1200, 750, 2, 65, 65, niveladores=False)
    e.caja("Cubierta_Mesa", (2500, 1200, 50), "Inox", [(15200, -300, 750)])
    e.caja("Larguero_Mesa", (2390, 48, 84), "Inox", [(15255, y, 664) for y in (-230, 778)])
    e.caja("Travesano_Mesa", (60, 1000, 65), "Inox", [(x, -200, 680) for x in (15295, 17540)])
    for nombre in V1:
        if nombre.startswith("E19_Caja_"):
            e.conservar(nombre, "Kraft")
    e.caja("Caja_Cerrada", (390, 290, 146), "Kraft",
           [(x, 548, z) for x, z in ((15900, 800), (15910, 946), (15920, 1092))])
    e.caja("Cinta_Superior", (350, 48, 10), "Cinta kraft", [(15940, 669, 1238)])
    return e


def planta():
    e = Equipo(NOMBRES[6], "PL")
    e.caja("Losa", (20000, 4000, 20), "Piso", [(-900, -1700, -20)])
    e.caja("Franja_Pasillo", (19500, 100, 2), "Amarillo seguridad",
           [(-650, y, 0) for y in (-1260, 1570)])
    e.caja("Tablero_Principal", (800, 400, 2000), "Tablero gris", [(18150, 485, 0)])
    e.caja("Puerta_Tablero", (368, 20, 1830), "Tablero gris",
           [(x, 465, 105) for x in (18172, 18560)])
    e.caja("Zocalo_Tablero", (800, 26, 85), "Antracita", [(18150, 459, 0)])
    e.caja("Manija_Tablero", (18, 24, 145), "Antracita", [(x, 441, 920) for x in (18500, 18575)])
    return e


def modelos():
    f0 = Equipo(NOMBRE_F0, "F0_Banda")
    banda(f0, 0, 1500, 300, "F0_Banda_Superficie", "Banda blanca", guias_hasta=920)
    f0.conservar("F0_Pieza", "Queso")
    fotoceldas(f0, "PE03", 1150, 300, 855)
    rechazo(f0, "F0", [n for n in V1 if n.startswith("F0_Contenedor_")], 1125, 300, 800)

    entrada = Equipo(NOMBRES[0], "BT01")
    banda(entrada, 0, 3000, 600, "BT01_Superficie", "Banda blanca")
    entrada.conservar("Pieza_Queso", "Queso")
    salida = Equipo(NOMBRES[3], "BT02")
    banda(salida, 10200, 2000, 600, "BT02_Superficie", "Banda blanca")
    fotoceldas(salida, "PE03", 12020, 600)
    # Muestra estática de empaque. Las piezas móviles originales siguen independientes.
    salida.caja("Muestra_Queso", (100, 100, 50), "Queso", [(10740, 250, 800)])
    salida.caja("Muestra_Pelicula", (126, 116, 54), "Película", [(10727, 242, 800)])
    return f0, (entrada, robot(), termoformadora(), salida, inspeccion(), encajado(), planta())


def biblioteca(app):
    buscados = {clave for _, _, clave in PALETA.values() if clave}
    disponibles = {}
    for lib in app.AssetLibraries:
        for clave in buscados - disponibles.keys():
            try:
                disponibles[clave] = lib.AppearanceAssets.Item(clave)
            except (AttributeError, pywintypes.com_error):
                continue
    return disponibles


def apariencia(app, doc, acabado, biblioteca_activa):
    rgb, transparencia, clave = PALETA[acabado]
    fuente = biblioteca_activa.get(clave)
    if fuente is not None:
        try:
            doc.ActiveAppearance = fuente.CopyTo(doc, False)
            return fuente.DisplayName
        except (AttributeError, pywintypes.com_error):
            pass
    asset = doc.Assets.Add(v1.APARIENCIA, "Generic", acabado, acabado)
    difuso = asset.Item("generic_diffuse")
    difuso.Value = app.TransientObjects.CreateColor(*rgb)
    if transparencia:
        valor = asset.Item("generic_transparency")
        valor.Value = transparencia
    doc.ActiveAppearance = asset
    return f"RGB {rgb}" + (f", transparencia {transparencia:.0%}" if transparencia else "")


def dibujar_pieza(app, pieza, biblioteca_activa):
    documento = v1.documento_nuevo(app, v1.PIEZA, False)
    try:
        definicion = documento.ComponentDefinition
        plano = definicion.WorkPlanes.Item(3)
        tg = app.TransientGeometry
        x, y, z = pieza.origen
        if z:
            plano = definicion.WorkPlanes.AddByPlaneAndOffset(plano, z / 10)
            plano.Visible = False
        boceto = definicion.Sketches.Add(plano)

        if pieza.perfil == "rectangulo":
            dx, dy, altura = pieza.medidas
            esquinas = [boceto.ModelToSketchSpace(tg.CreatePoint(a / 10, b / 10, z / 10))
                        for a, b in ((x, y), (x + dx, y + dy))]
            boceto.SketchLines.AddAsTwoPointRectangle(*esquinas)
        elif pieza.perfil == "circulo":
            diametro, altura = pieza.medidas
            boceto.SketchCircles.AddByCenterRadius(tg.CreatePoint2d(0, 0), diametro / 20)
        else:
            contornos, altura = pieza.medidas
            for contorno in contornos:
                puntos = [tg.CreatePoint2d(a / 10, b / 10) for a, b in contorno]
                lineas = boceto.SketchLines
                linea = lineas.AddByTwoPoints(puntos[0], puntos[1])
                primero = linea.StartSketchPoint
                for punto in puntos[2:]:
                    linea = lineas.AddByTwoPoints(linea.EndSketchPoint, punto)
                lineas.AddByTwoPoints(linea.EndSketchPoint, primero)

        perfil = boceto.Profiles.AddForSolid(True)
        extrusiones = definicion.Features.ExtrudeFeatures
        extrusion = extrusiones.CreateExtrudeDefinition(perfil, v1.CUERPO_NUEVO)
        extrusion.SetDistanceExtent(altura / 10, v1.SENTIDO_POSITIVO)
        extrusiones.Add(extrusion)
        boceto.Visible = False
        cuerpos = definicion.SurfaceBodies
        if cuerpos.Count != 1 or not cuerpos.Item(1).IsSolid:
            raise ValueError(f"{pieza.nombre}: se esperaba un solo sólido.")
        acabado = apariencia(app, documento, pieza.acabado, biblioteca_activa)
        documento.SaveAs(str(PIEZAS / f"{pieza.nombre}.ipt"), False)
        return acabado
    finally:
        documento.Close(True)


def transformacion(app, posicion, eje):
    geometria = app.TransientGeometry
    matriz = geometria.CreateMatrix()
    if posicion == ORIGEN and eje == Z:
        return matriz
    normal = geometria.CreateVector(*eje)
    normal.Normalize()
    # Mantiene la vertical local para perfiles transversales y soportes opuestos.
    referencia = geometria.CreateVector(*(Y if abs(normal.Z) > 0.98 else Z))
    x_local = referencia.CrossProduct(normal)
    x_local.Normalize()
    y_local = normal.CrossProduct(x_local)
    ubicacion = geometria.CreatePoint(*(valor / 10 for valor in posicion))
    matriz.SetCoordinateSystem(ubicacion, x_local, y_local, normal)
    return matriz


def agregar(doc, ruta, matriz):
    instancia = doc.ComponentDefinition.Occurrences.Add(str(ruta), matriz)
    instancia.Grounded = True


def caja_mm(caja):
    return tuple(tuple(round(getattr(punto, eje) * 10, 3) for eje in "XYZ")
                 for punto in (caja.MinPoint, caja.MaxPoint))


def capturar(app, doc, ruta, lateral=False):
    doc.Activate()
    vista = app.ActiveView
    try:
        vista.DisplayMode = REALISTA
        estilo = "Realista"
    except (AttributeError, pywintypes.com_error):
        vista.DisplayMode = v1.SOMBREADO_CON_ARISTAS
        estilo = "Sombreado con aristas"
    camara = vista.Camera
    tg = app.TransientGeometry
    minimo, maximo = caja_mm(doc.ComponentDefinition.PreciseRangeBox)
    x, y, z = ((a + b) / 20 for a, b in zip(minimo, maximo))
    d = max(b - a for a, b in zip(minimo, maximo)) / 10
    camara.Target = tg.CreatePoint(x, y, z)
    if lateral:
        camara.Eye = tg.CreatePoint(x, y - d, z)
        camara.UpVector = tg.CreateUnitVector(0, 0, 1)
    else:
        camara.Eye = tg.CreatePoint(x + d, y - d, z + d)
        camara.UpVector = tg.CreateUnitVector(-1, 1, 2)
    camara.Perspective = False
    camara.Fit()
    camara.ApplyWithoutTransition()
    vista.Update()
    ancho, alto = (2600, 660) if lateral else (2200, 1250)
    vista.SaveAsBitmap(str(ruta), ancho, alto)
    with ruta.open("rb") as imagen:
        if imagen.read(8) != b"\x89PNG\r\n\x1a\n":
            raise ValueError(f"PNG inválido: {ruta.name}")
    return estilo


def verificar_step(ruta, relaciones, numero_piezas):
    fuente = ruta.read_text(encoding="latin-1")
    if not re.search(r"FILE_SCHEMA\s*\(\s*\(\s*'AUTOMOTIVE_DESIGN", fuente):
        raise ValueError(f"{ruta.name}: falta el encabezado AP214.")
    if not re.search(r"SI_UNIT\s*\(\s*\.MILLI\.\s*,\s*\.METRE\.", fuente):
        raise ValueError(f"{ruta.name}: faltan las unidades milimétricas.")

    definiciones = dict(re.findall(
        r"#(\d+)\s*=\s*PRODUCT_DEFINITION\s*\(\s*'([^']+)'", fuente))
    vinculos = re.findall(
        r"NEXT_ASSEMBLY_USAGE_OCCURRENCE\s*\(\s*'[^']*'\s*,\s*'[^']*'\s*,"
        r"\s*'[^']*'\s*,\s*#(\d+)\s*,\s*#(\d+)", fuente)
    exportadas = Counter((definiciones[padre], definiciones[hijo]) for padre, hijo in vinculos)
    if exportadas != relaciones:
        faltan, sobran = relaciones - exportadas, exportadas - relaciones
        raise ValueError(f"{ruta.name}: jerarquía distinta. Faltan {faltan}. Sobran {sobran}.")
    cantidad = len(re.findall(r"\bMANIFOLD_SOLID_BREP\s*\(", fuente))
    if cantidad != numero_piezas:
        raise ValueError(f"{ruta.name}: {cantidad} definiciones sólidas, se esperaban {numero_piezas}.")
    return sum(exportadas.values())


def exportar(app, doc, ruta, relaciones, numero_piezas):
    doc.Activate()
    addin = app.ApplicationAddIns.ItemById(v1.TRADUCTOR_STEP)
    addin.Activate()
    objetos = app.TransientObjects
    contexto = objetos.CreateTranslationContext()
    contexto.Type = v1.SELECCION_ARCHIVO
    opciones = objetos.CreateNameValueMap()
    if not addin.HasSaveCopyAsOptions(doc, contexto, opciones):
        raise RuntimeError("El traductor de Inventor no ofreció opciones STEP.")
    for nombre, valor in (("ApplicationProtocolType", v1.AP214), ("GeometryType", 1)):
        if any(opciones.Name(i) == nombre for i in range(1, opciones.Count + 1)):
            opciones.Remove(nombre)
        opciones.Add(nombre, valor)
    medio = objetos.CreateDataMedium()
    medio.FileName = str(ruta)
    addin.SaveCopyAs(doc, contexto, opciones, medio)
    return verificar_step(ruta, relaciones, numero_piezas)


def guardar_ensamble(app, nombre, grupos, visible=False, principal=False):
    doc = v1.documento_nuevo(app, v1.ENSAMBLE, visible)
    try:
        if principal:
            identidad = app.TransientGeometry.CreateMatrix()
            for equipo in grupos:
                agregar(doc, RAIZ / f"{equipo.nombre}.iam", identidad)
        else:
            for instancia in grupos[0].instancias:
                matriz = transformacion(app, instancia.posicion, instancia.eje)
                agregar(doc, PIEZAS / f"{instancia.pieza.nombre}.ipt", matriz)
        doc.Update()
        doc.SaveAs(str(RAIZ / f"{nombre}.iam"), False)
        return doc
    except BaseException:
        doc.Close(True)
        raise


def exportar_principal(app, nombre, equipos, es_tramo):
    doc = guardar_ensamble(app, nombre, equipos, visible=True, principal=es_tramo)
    try:
        relaciones = Counter((equipo.nombre, i.pieza.nombre)
                             for equipo in equipos for i in equipo.instancias)
        if es_tramo:
            relaciones.update((nombre, equipo.nombre) for equipo in equipos)
        total_piezas = len({i.pieza for equipo in equipos for i in equipo.instancias})
        limites = caja_mm(doc.ComponentDefinition.PreciseRangeBox)
        estilos = {}
        with TemporaryDirectory(dir=RAIZ) as temporal:
            carpeta = Path(temporal)
            archivo = carpeta / f"{nombre}.stp"
            ocurrencias = exportar(app, doc, archivo, relaciones, total_piezas)
            vistas = ((f"{nombre}.png", False),)
            if es_tramo:
                vistas += ((f"{nombre}_lateral.png", True),)
            for png, lateral in vistas:
                estilos[png] = capturar(app, doc, carpeta / png, lateral)
            for ruta in carpeta.iterdir():
                if ruta.suffix in (".png", ".stp"):
                    ruta.replace(RAIZ / ruta.name)
        print(f"{nombre}: {ocurrencias} ocurrencias STEP, {total_piezas} IPT. Caja {limites}.")
        return ocurrencias, total_piezas, limites, estilos
    finally:
        doc.Close(True)


def inspeccionar(app, nombre, funcionales, es_v2, esperado=None):
    """Reabre los IAM. Lee geometría de los sólidos en coordenadas de ensamble."""
    doc = app.Documents.Open(str(RAIZ / f"{nombre}.iam"), False)
    cajas = {}
    encontradas = Counter()
    identidad = app.TransientGeometry.CreateMatrix()
    try:
        def recorrer(definicion, padre):
            if definicion.Constraints.Count:
                raise ValueError(f"{padre}: contiene restricciones.")
            for occ in definicion.Occurrences:
                pieza = occ.Definition.Document
                ruta = Path(pieza.FullFileName)
                encontradas[padre, ruta.stem] += 1
                if not occ.Grounded:
                    raise ValueError(f"{ruta.name}: ocurrencia libre.")
                if pieza.DocumentType == v1.ENSAMBLE:
                    if not occ.Transformation.IsEqualTo(identidad):
                        raise ValueError(f"{ruta.name}: subensamble fuera del origen.")
                    recorrer(occ.Definition, ruta.stem)
                if ruta.stem in funcionales:
                    carpeta = PIEZAS if es_v2 else RAIZ
                    if ruta.parent != carpeta or not occ.Transformation.IsEqualTo(identidad):
                        raise ValueError(f"{ruta.name}: referencia o colocación incorrecta.")
                    cuerpos = occ.Definition.SurfaceBodies
                    if (cuerpos.Count != 1 or not cuerpos.Item(1).IsSolid
                            or pieza.UnitsOfMeasure.LengthUnits != v1.MILIMETROS):
                        raise ValueError(f"{ruta.name}: no hay un sólido único en mm.")
                    if ruta.stem in cajas:
                        raise ValueError(f"{ruta.name}: se encontró más de una ocurrencia funcional.")
                    cajas[ruta.stem] = caja_mm(cuerpos.Item(1).RangeBox)

        recorrer(doc.ComponentDefinition, nombre)
        if set(cajas) != set(funcionales):
            raise ValueError(f"{nombre}: faltan {set(funcionales) - set(cajas)}.")
        if esperado is not None and encontradas != esperado:
            raise ValueError(f"{nombre}: la jerarquía guardada no coincide con el diseño.")
    finally:
        doc.Close(True)
    return cajas


def xyz_texto(puntos):
    return "(" + ", ".join(f"{punto:g}" for punto in puntos) + ")"


def informe(resultados, anteriores, nuevas, estaciones, acabados):
    lineas = [
        "# Verificación de los modelos v2", "",
        "Los dos STEP declaran AP214 y milímetros. Se verificaron las referencias padre-hijo "
        "y las cantidades de cada pieza contra los ensambles de Inventor reabiertos.", "",
        "| Ensamble | Ocurrencias totales | IPT nuevos | Mínimo XYZ (mm) | Máximo XYZ (mm) | Dimensiones XYZ (mm) |",
        "|---|---:|---:|---|---|---|",
    ]
    for nombre, (total, archivos, (minimo, maximo), _) in resultados.items():
        dimensiones = tuple(b - a for a, b in zip(minimo, maximo))
        lineas.append(f"| {nombre} | {total} | {archivos} | {xyz_texto(minimo)} | "
                      f"{xyz_texto(maximo)} | {xyz_texto(dimensiones)} |")
    lineas.extend(["", "Las ocurrencias del tramo incluyen sus siete subensambles.", "",
                   "## Piezas funcionales", "",
                   "Las dos columnas muestran el mínimo y el máximo de la caja envolvente real "
                   "en XYZ. Los nombres y las cajas coinciden en los archivos reabiertos.", "",
                   "| Pieza IPT | Ensamble v2 | Caja v1 (mm) | Caja v2 (mm) |",
                   "|---|---|---|---|"])
    for nombre, caja in sorted(anteriores.items()):
        caja_v1 = " a ".join(xyz_texto(punto) for punto in caja)
        caja_v2 = " a ".join(xyz_texto(punto) for punto in nuevas[nombre])
        lineas.append(f"| {nombre} | {estaciones[nombre]} | {caja_v1} | {caja_v2} |")
    lineas.extend(["", "## Apariencias y capturas", ""])
    for nombre, valores in sorted(acabados.items()):
        lineas.append(f"- {nombre} · {', '.join(sorted(valores))}")
    for _, _, _, estilos in resultados.values():
        lineas.extend(f"- {png} · {estilo}" for png, estilo in estilos.items())
    lineas.extend(["", "Las posiciones visuales de PE-03 se eligieron en la zona del "
                   "vástago en F0 y al final de BT02 en el tramo. La segunda pareja de "
                   "fotoceldas del tramo está antes del túnel E18.", ""])
    (RAIZ / "verificacion_modelos_v2.md").write_text("\n".join(lineas), encoding="utf-8")


def main():
    try:
        app = GetActiveObject("Inventor.Application")
    except pywintypes.com_error:
        app = Dispatch("Inventor.Application")
    if not app.Ready:
        raise RuntimeError("Inventor todavía no está listo.")
    f0, tramo = modelos()
    equipos = (f0, *tramo)
    todas = {i.pieza.nombre: i.pieza for equipo in equipos for i in equipo.instancias}
    if len(f0.instancias) > 60 or sum(len(e.instancias) + 1 for e in tramo) > 250:
        raise ValueError("El diseño supera el límite de ocurrencias.")
    nombres_iam = {*NOMBRES, NOMBRE_F0, NOMBRE_TRAMO}
    archivos = {PIEZAS / f"{nombre}.ipt" for nombre in todas}
    archivos.update(RAIZ / f"{nombre}.iam" for nombre in nombres_iam)
    rutas = {os.path.normcase(str(ruta)) for ruta in archivos}
    for doc in app.Documents:
        if os.path.normcase(doc.FullFileName) in rutas:
            raise RuntimeError(f"Cierra {doc.DisplayName} antes de regenerar la v2.")

    anterior = app.SilentOperation, app.Visible
    try:
        app.SilentOperation = True
        app.Visible = True
        funcionales_f0 = tuple(f0.funcionales)
        funcionales_tramo = tuple(n for e in tramo for n in e.funcionales)
        anteriores = inspeccionar(app, "F0_E18_prueba", funcionales_f0, False)
        anteriores.update(inspeccionar(app, "Tramo_FinLinea", funcionales_tramo, False))
        PIEZAS.mkdir(exist_ok=True)
        biblioteca_activa = biblioteca(app)
        acabados = {}
        for equipo in equipos:
            for pieza in dict.fromkeys(i.pieza for i in equipo.instancias):
                origen_acabado = dibujar_pieza(app, pieza, biblioteca_activa)
                acabados.setdefault(pieza.acabado, set()).add(origen_acabado)
            print(f"{equipo.nombre}: IPT guardados.", flush=True)
            if equipo is not f0:
                guardar_ensamble(app, equipo.nombre, (equipo,)).Close(True)

        resultados = {
            NOMBRE_F0: exportar_principal(app, NOMBRE_F0, (f0,), False),
            NOMBRE_TRAMO: exportar_principal(app, NOMBRE_TRAMO, tramo, True),
        }
        relaciones_f0 = Counter((f0.nombre, i.pieza.nombre) for i in f0.instancias)
        relaciones_tramo = Counter((e.nombre, i.pieza.nombre) for e in tramo for i in e.instancias)
        relaciones_tramo.update((NOMBRE_TRAMO, e.nombre) for e in tramo)
        nuevas = inspeccionar(app, NOMBRE_F0, funcionales_f0, True, relaciones_f0)
        nuevas.update(inspeccionar(app, NOMBRE_TRAMO, funcionales_tramo, True, relaciones_tramo))
        if nuevas != anteriores:
            distintas = [n for n in anteriores if anteriores[n] != nuevas[n]]
            raise ValueError(f"Las cajas de estas piezas funcionales cambiaron: {distintas}")
        estaciones = {n: e.nombre for e in equipos for n in e.funcionales}
        informe(resultados, anteriores, nuevas, estaciones, acabados)
        print(f"Verificadas {len(nuevas)} piezas funcionales y las dos jerarquías.")
    finally:
        app.SilentOperation, app.Visible = anterior


if __name__ == "__main__":
    main()

