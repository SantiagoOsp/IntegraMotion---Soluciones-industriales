"""Genera los modelos del fin de línea en Autodesk Inventor 2026.

Ejecutar en Windows con Python 3.12 y pywin32:
    py -3.12 generar_modelos.py
"""

import os
from pathlib import Path
import re
from tempfile import TemporaryDirectory

import pywintypes
from win32com.client import Dispatch, GetActiveObject


SALIDA = Path(__file__).resolve().parent
TRADUCTOR_STEP = "{90AF7F40-0C01-11D5-8E83-0010B541CD80}"

# Constantes de la biblioteca de tipos de Inventor.
PIEZA, ENSAMBLE = 12290, 12291
MILIMETROS, SISTEMA_METRICO = 11269, 8962
CUERPO_NUEVO, SENTIDO_POSITIVO = 20485, 20993
APARIENCIA, SELECCION_ARCHIVO = 99073, 13059
SOMBREADO_CON_ARISTAS = 8710
AP214 = 4

# Cada fila contiene nombre, esquina mínima XYZ y dimensiones XYZ en mm.
PRUEBA = (
    ("F0_Banda_Estructura", (0, 0, 0), (1500, 300, 750)),
    ("F0_Banda_Superficie", (0, 0, 750), (1500, 300, 50)),
    ("F0_Pieza", (50, 100, 800), (100, 100, 50)),
    ("F0_Cilindro_Cuerpo", (1100, 350, 800), (100, 150, 60)),
    ("F0_Vastago", (1110, 300, 805), (80, 50, 40)),
    ("F0_Contenedor_Fondo", (1000, -300, 0), (300, 300, 20)),
    ("F0_Contenedor_Pared_1", (1000, -300, 20), (300, 10, 200)),
    ("F0_Contenedor_Pared_2", (1000, -10, 20), (300, 10, 200)),
    ("F0_Contenedor_Pared_3", (1000, -290, 20), (10, 280, 200)),
    ("F0_Contenedor_Pared_4", (1290, -290, 20), (10, 280, 200)),
)

TRAMO = (
    ("BT01_Estructura", (0, 0, 0), (3000, 600, 750)),
    ("BT01_Superficie", (0, 0, 750), (3000, 600, 50)),
    ("Pieza_Queso", (100, 250, 800), (100, 100, 50)),
    ("R01_Pata_1", (2600, -300, 0), (100, 100, 1600)),
    ("R01_Pata_2", (2600, 800, 0), (100, 100, 1600)),
    ("R01_Viga", (2600, -300, 1600), (1400, 1200, 100)),
    ("R01_Carro_X", (2700, 200, 1450), (200, 200, 150)),
    ("R01_Eje_Z", (2760, 260, 1000), (80, 80, 450)),
    ("R01_Ventosa", (2770, 270, 970), (60, 60, 30)),
    ("E16_Base", (3200, -250, 0), (7000, 1100, 750)),
    ("E16_Molde", (3200, 0, 750), (7000, 600, 50)),
    ("E16_Sellador_Carcasa", (6500, -250, 1100), (800, 1100, 500)),
    ("E16_Sellador_Placa", (6600, 0, 950), (600, 600, 50)),
    ("BT02_Estructura", (10200, 0, 0), (2000, 600, 750)),
    ("BT02_Superficie", (10200, 0, 750), (2000, 600, 50)),
    ("E18_Estructura", (12200, 0, 0), (3000, 600, 750)),
    ("E18_Superficie", (12200, 0, 750), (3000, 600, 50)),
    ("E18_Detector_Lado_1", (12800, -100, 800), (400, 100, 300)),
    ("E18_Detector_Lado_2", (12800, 600, 800), (400, 100, 300)),
    ("E18_Detector_Techo", (12800, -100, 1100), (400, 800, 100)),
    ("E18_Cilindro_Cuerpo", (14300, 650, 800), (120, 200, 80)),
    ("E18_Vastago", (14310, 600, 810), (100, 50, 50)),
    ("E18_Rechazo_Fondo", (14200, -400, 0), (400, 400, 20)),
    ("E18_Rechazo_Pared_1", (14200, -400, 20), (400, 10, 300)),
    ("E18_Rechazo_Pared_2", (14200, -10, 20), (400, 10, 300)),
    ("E18_Rechazo_Pared_3", (14200, -390, 20), (10, 380, 300)),
    ("E18_Rechazo_Pared_4", (14590, -390, 20), (10, 380, 300)),
    ("E19_Mesa", (15200, -300, 0), (2500, 1200, 800)),
    ("E19_Caja_Fondo", (16900, 150, 800), (400, 300, 10)),
    ("E19_Caja_Pared_1", (16900, 150, 810), (400, 10, 150)),
    ("E19_Caja_Pared_2", (16900, 440, 810), (400, 10, 150)),
    ("E19_Caja_Pared_3", (16900, 160, 810), (10, 280, 150)),
    ("E19_Caja_Pared_4", (17290, 160, 810), (10, 280, 150)),
)

MODELOS = {"F0_E18_prueba": PRUEBA, "Tramo_FinLinea": TRAMO}
COLORES = {
    "Banda": (135, 144, 155),
    "Robot": (58, 123, 212),
    "Termoformadora": (224, 125, 52),
    "Inspeccion": (56, 154, 103),
    "Encajado": (128, 85, 170),
    "Producto": (239, 197, 59),
}


def estacion_de(nombre):
    if nombre.startswith(("F0_Banda_", "BT")):
        return "Banda"
    if nombre.startswith(("F0_Pieza", "Pieza_")):
        return "Producto"
    return {
        "R01": "Robot",
        "E16": "Termoformadora",
        "E18": "Inspeccion",
        "E19": "Encajado",
        "F0": "Inspeccion",
    }[nombre.split("_", 1)[0]]


def documento_nuevo(app, tipo, visible):
    plantilla = app.FileManager.GetTemplateFile(tipo, SISTEMA_METRICO)
    doc = app.Documents.Add(tipo, plantilla, visible)
    doc.UnitsOfMeasure.LengthUnits = MILIMETROS
    return doc


def verificar_caja(caja, minimo, maximo, nombre):
    # Las longitudes que devuelve la API están en centímetros.
    xyz = "XYZ"
    real_min = tuple(getattr(caja.MinPoint, eje) * 10 for eje in xyz)
    real_max = tuple(getattr(caja.MaxPoint, eje) * 10 for eje in xyz)
    if any(abs(real - esperado) > 0.001 for real, esperado in
           zip(real_min + real_max, minimo + maximo)):
        raise ValueError(f"{nombre}: caja {real_min} a {real_max}; "
                         f"se esperaba {minimo} a {maximo} mm")
    return tuple(round(v, 3) for v in real_min), tuple(round(v, 3) for v in real_max)


def crear_pieza(app, nombre, origen, dimensiones, avisos):
    doc = documento_nuevo(app, PIEZA, False)
    try:
        cd = doc.ComponentDefinition
        tg = app.TransientGeometry
        x, y, z = (valor / 10 for valor in origen)
        dx, dy, dz = (valor / 10 for valor in dimensiones)

        # El plano XY de origen es el tercero. ModelToSketchSpace convierte
        # las esquinas absolutas al sistema 2D propio del plano de trabajo.
        plano_xy = cd.WorkPlanes.Item(3)
        plano = plano_xy
        if z:
            plano = cd.WorkPlanes.AddByPlaneAndOffset(plano_xy, z)
            plano.Visible = False
        boceto = cd.Sketches.Add(plano)
        esquina = boceto.ModelToSketchSpace(tg.CreatePoint(x, y, z))
        opuesta = boceto.ModelToSketchSpace(tg.CreatePoint(x + dx, y + dy, z))
        boceto.SketchLines.AddAsTwoPointRectangle(esquina, opuesta)
        perfil = boceto.Profiles.AddForSolid()
        extrusiones = cd.Features.ExtrudeFeatures
        definicion = extrusiones.CreateExtrudeDefinition(perfil, CUERPO_NUEVO)
        definicion.SetDistanceExtent(dz, SENTIDO_POSITIVO)
        extrusiones.Add(definicion)
        boceto.Visible = False

        if cd.SurfaceBodies.Count != 1 or not cd.SurfaceBodies.Item(1).IsSolid:
            raise ValueError(f"{nombre}: se esperaba un sólido")
        maximo = tuple(a + b for a, b in zip(origen, dimensiones))
        verificar_caja(cd.SurfaceBodies.Item(1).RangeBox, origen, maximo, nombre)

        estacion = estacion_de(nombre)
        try:
            acabado = doc.Assets.Add(APARIENCIA, "Generic", estacion, estacion)
            difuso = acabado.Item("generic_diffuse")
            difuso.Value = app.TransientObjects.CreateColor(*COLORES[estacion])
            doc.ActiveAppearance = acabado
        except (AttributeError, pywintypes.com_error) as error:
            avisos.append(f"{nombre}: se omitió el color ({error})")

        doc.SaveAs(str(SALIDA / f"{nombre}.ipt"), False)
    finally:
        doc.Close(True)


def verificar_step(ruta, cantidad):
    contenido = ruta.read_text(encoding="latin-1")
    if not re.search(r"FILE_SCHEMA\s*\(\s*\(\s*'AUTOMOTIVE_DESIGN", contenido):
        raise ValueError("El encabezado STEP no identifica AP214.")
    if not re.search(r"SI_UNIT\s*\(\s*\.MILLI\.\s*,\s*\.METRE\.", contenido):
        raise ValueError("El STEP no declara milímetros.")
    ocurrencias = len(re.findall(r"\bNEXT_ASSEMBLY_USAGE_OCCURRENCE\s*\(", contenido))
    solidos = len(re.findall(r"\bMANIFOLD_SOLID_BREP\s*\(", contenido))
    if (ocurrencias, solidos) != (cantidad, cantidad):
        raise ValueError(f"STEP contiene {ocurrencias} ocurrencias y {solidos} sólidos; "
                         f"se esperaban {cantidad} de cada uno.")
    return ocurrencias, solidos


def exportar_step(app, doc, ruta, cantidad):
    try:
        traductor = app.ApplicationAddIns.ItemById(TRADUCTOR_STEP)
        traductor.Activate()
        transitorios = app.TransientObjects
        contexto = transitorios.CreateTranslationContext()
        contexto.Type = SELECCION_ARCHIVO
        opciones = transitorios.CreateNameValueMap()
        if not traductor.HasSaveCopyAsOptions(doc, contexto, opciones):
            raise RuntimeError("El traductor STEP no ofreció opciones de exportación.")
        # Add/Remove evitan la propiedad COM indexada Value al escribir.
        for opcion, valor in (("ApplicationProtocolType", AP214), ("GeometryType", 1)):
            if any(opciones.Name(i) == opcion for i in range(1, opciones.Count + 1)):
                opciones.Remove(opcion)
            opciones.Add(opcion, valor)
        medio = transitorios.CreateDataMedium()
        medio.FileName = str(ruta)
        traductor.SaveCopyAs(doc, contexto, opciones, medio)
        return verificar_step(ruta, cantidad)
    except (AttributeError, OSError, ValueError, RuntimeError, pywintypes.com_error) as error:
        print(f"{ruta.name} · traductor STEP: {error}")
        ruta.unlink(missing_ok=True)
        try:
            doc.SaveAs(str(ruta), True)
            return verificar_step(ruta, cantidad)
        except (OSError, ValueError, pywintypes.com_error) as respaldo:
            raise RuntimeError(f"traductor STEP: {error}; SaveAs: {respaldo}") from respaldo


def crear_ensamble(app, nombre, piezas, avisos):
    doc = documento_nuevo(app, ENSAMBLE, True)
    try:
        cd = doc.ComponentDefinition
        identidad = app.TransientGeometry.CreateMatrix()
        for pieza, _, _ in piezas:
            ocurrencia = cd.Occurrences.Add(str(SALIDA / f"{pieza}.ipt"), identidad)
            ocurrencia.Grounded = True

        if cd.Occurrences.Count != len(piezas) or cd.Constraints.Count:
            raise ValueError(f"{nombre}: recuento de ocurrencias o restricciones incorrecto")
        doc.Update()
        minimo = tuple(min(origen[eje] for _, origen, _ in piezas) for eje in range(3))
        maximo = tuple(max(origen[eje] + medidas[eje] for _, origen, medidas in piezas)
                       for eje in range(3))
        bajo, alto = verificar_caja(cd.PreciseRangeBox, minimo, maximo, nombre)
        dimensiones = tuple(b - a for a, b in zip(bajo, alto))
        print(f"{nombre} · {cd.Occurrences.Count} ocurrencias · "
              f"mínimo {bajo} · máximo {alto} · dimensiones {dimensiones} mm")

        doc.Activate()
        vista = app.ActiveView
        try:
            camara = vista.Camera
            geometria = app.TransientGeometry
            x, y, z = ((a + b) / 20 for a, b in zip(bajo, alto))
            distancia = max(dimensiones) / 10
            # Diagonal isométrica con Z hacia arriba y el rechazo (−Y) al frente.
            camara.Target = geometria.CreatePoint(x, y, z)
            camara.Eye = geometria.CreatePoint(x + distancia, y - distancia, z + distancia)
            camara.UpVector = geometria.CreateUnitVector(-1, 1, 2)
            camara.Perspective = False
            camara.Fit()
            camara.ApplyWithoutTransition()
            vista.DisplayMode = SOMBREADO_CON_ARISTAS
            vista.Update()
        except (AttributeError, pywintypes.com_error) as error:
            avisos.append(f"{nombre}: no se pudo ajustar la vista isométrica ({error})")
        doc.SaveAs(str(SALIDA / f"{nombre}.iam"), False)

        # Publicar los archivos externos solo después de generarlos completos.
        with TemporaryDirectory(dir=SALIDA) as temporal:
            carpeta = Path(temporal)
            step = carpeta / f"{nombre}.stp"
            try:
                ocurrencias, solidos = exportar_step(app, doc, step, len(piezas))
                step.replace(SALIDA / step.name)
                print(f"{step.name} · AP214 · milímetros · "
                      f"{ocurrencias} ocurrencias · {solidos} sólidos")
            except (RuntimeError, OSError) as error:
                avisos.append(f"{step.name}: {error}")

            png = carpeta / f"{nombre}.png"
            try:
                vista.SaveAsBitmap(str(png), 1600, 1000)
                with png.open("rb") as imagen:
                    if imagen.read(8) != b"\x89PNG\r\n\x1a\n":
                        raise ValueError("Inventor no generó un PNG válido.")
                png.replace(SALIDA / png.name)
            except (AttributeError, OSError, ValueError, pywintypes.com_error) as error:
                avisos.append(f"{png.name}: {error}")
    finally:
        doc.Close(True)


def main():
    try:
        app = GetActiveObject("Inventor.Application")
    except pywintypes.com_error:
        app = Dispatch("Inventor.Application")
    if not app.Ready:
        raise RuntimeError("Inventor todavía no está listo.")
    # Evita sobrescribir archivos que el usuario tenga abiertos en Inventor.
    abiertos = {os.path.normcase(doc.FullFileName) for doc in app.Documents}
    nombres = [f"{pieza}.ipt" for piezas in MODELOS.values() for pieza, _, _ in piezas]
    nombres += [f"{nombre}{ext}" for nombre in MODELOS for ext in (".iam", ".stp", ".png")]
    for nombre in nombres:
        if os.path.normcase(str(SALIDA / nombre)) in abiertos:
            raise RuntimeError(f"Cierra {nombre} en Inventor antes de regenerarlo.")

    anterior_silencioso = app.SilentOperation
    anterior_visible = app.Visible
    avisos = []
    try:
        app.SilentOperation = True
        app.Visible = True
        for nombre, piezas in MODELOS.items():
            for pieza, origen, medidas in piezas:
                crear_pieza(app, pieza, origen, medidas, avisos)
            crear_ensamble(app, nombre, piezas, avisos)
    finally:
        app.SilentOperation = anterior_silencioso
        app.Visible = anterior_visible

    print("\nArchivo\tBytes")
    for nombre in sorted(nombres + [Path(__file__).name]):
        ruta = SALIDA / nombre
        print(f"{nombre}\t{ruta.stat().st_size if ruta.is_file() else 'ausente'}")
    for aviso in avisos:
        print(f"AVISO: {aviso}")
    return int(bool(avisos))


if __name__ == "__main__":
    raise SystemExit(main())

