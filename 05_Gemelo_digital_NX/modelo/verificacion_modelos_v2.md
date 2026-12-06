# Verificación de los modelos v2

Los dos STEP declaran AP214 y milímetros. Se verificaron las referencias padre-hijo y las cantidades de cada pieza contra los ensambles de Inventor reabiertos.

| Ensamble | Ocurrencias totales | IPT nuevos | Mínimo XYZ (mm) | Máximo XYZ (mm) | Dimensiones XYZ (mm) |
|---|---:|---:|---|---|---|
| F0_E18_prueba_v2 | 41 | 23 | (0, -300, 0) | (1500, 650, 870) | (1500, 950, 870) |
| Tramo_FinLinea_v2 | 249 | 116 | (-900, -1700, -20) | (19100, 2300, 2344) | (20000, 4000, 2364) |

Las ocurrencias del tramo incluyen sus siete subensambles.

## Piezas funcionales

Las dos columnas muestran el mínimo y el máximo de la caja envolvente real en XYZ. Los nombres y las cajas coinciden en los archivos reabiertos.

| Pieza IPT | Ensamble v2 | Caja v1 (mm) | Caja v2 (mm) |
|---|---|---|---|
| BT01_Superficie | BT01_Banda_Entrada | (0, 0, 750) a (3000, 600, 800) | (0, 0, 750) a (3000, 600, 800) |
| BT02_Superficie | BT02_Banda_Salida | (10200, 0, 750) a (12200, 600, 800) | (10200, 0, 750) a (12200, 600, 800) |
| E16_Molde | E16_Termoformadora | (3200, 0, 750) a (10200, 600, 800) | (3200, 0, 750) a (10200, 600, 800) |
| E16_Sellador_Placa | E16_Termoformadora | (6600, 0, 950) a (7200, 600, 1000) | (6600, 0, 950) a (7200, 600, 1000) |
| E18_Rechazo_Fondo | E18_Inspeccion | (14200, -400, 0) a (14600, 0, 20) | (14200, -400, 0) a (14600, 0, 20) |
| E18_Rechazo_Pared_1 | E18_Inspeccion | (14200, -400, 20) a (14600, -390, 320) | (14200, -400, 20) a (14600, -390, 320) |
| E18_Rechazo_Pared_2 | E18_Inspeccion | (14200, -10, 20) a (14600, 0, 320) | (14200, -10, 20) a (14600, 0, 320) |
| E18_Rechazo_Pared_3 | E18_Inspeccion | (14200, -390, 20) a (14210, -10, 320) | (14200, -390, 20) a (14210, -10, 320) |
| E18_Rechazo_Pared_4 | E18_Inspeccion | (14590, -390, 20) a (14600, -10, 320) | (14590, -390, 20) a (14600, -10, 320) |
| E18_Superficie | E18_Inspeccion | (12200, 0, 750) a (15200, 600, 800) | (12200, 0, 750) a (15200, 600, 800) |
| E18_Vastago | E18_Inspeccion | (14310, 600, 810) a (14410, 650, 860) | (14310, 600, 810) a (14410, 650, 860) |
| E19_Caja_Fondo | E19_Encajado | (16900, 150, 800) a (17300, 450, 810) | (16900, 150, 800) a (17300, 450, 810) |
| E19_Caja_Pared_1 | E19_Encajado | (16900, 150, 810) a (17300, 160, 960) | (16900, 150, 810) a (17300, 160, 960) |
| E19_Caja_Pared_2 | E19_Encajado | (16900, 440, 810) a (17300, 450, 960) | (16900, 440, 810) a (17300, 450, 960) |
| E19_Caja_Pared_3 | E19_Encajado | (16900, 160, 810) a (16910, 440, 960) | (16900, 160, 810) a (16910, 440, 960) |
| E19_Caja_Pared_4 | E19_Encajado | (17290, 160, 810) a (17300, 440, 960) | (17290, 160, 810) a (17300, 440, 960) |
| F0_Banda_Superficie | F0_E18_prueba_v2 | (0, 0, 750) a (1500, 300, 800) | (0, 0, 750) a (1500, 300, 800) |
| F0_Contenedor_Fondo | F0_E18_prueba_v2 | (1000, -300, 0) a (1300, 0, 20) | (1000, -300, 0) a (1300, 0, 20) |
| F0_Contenedor_Pared_1 | F0_E18_prueba_v2 | (1000, -300, 20) a (1300, -290, 220) | (1000, -300, 20) a (1300, -290, 220) |
| F0_Contenedor_Pared_2 | F0_E18_prueba_v2 | (1000, -10, 20) a (1300, 0, 220) | (1000, -10, 20) a (1300, 0, 220) |
| F0_Contenedor_Pared_3 | F0_E18_prueba_v2 | (1000, -290, 20) a (1010, -10, 220) | (1000, -290, 20) a (1010, -10, 220) |
| F0_Contenedor_Pared_4 | F0_E18_prueba_v2 | (1290, -290, 20) a (1300, -10, 220) | (1290, -290, 20) a (1300, -10, 220) |
| F0_Pieza | F0_E18_prueba_v2 | (50, 100, 800) a (150, 200, 850) | (50, 100, 800) a (150, 200, 850) |
| F0_Vastago | F0_E18_prueba_v2 | (1110, 300, 805) a (1190, 350, 845) | (1110, 300, 805) a (1190, 350, 845) |
| Pieza_Queso | BT01_Banda_Entrada | (100, 250, 800) a (200, 350, 850) | (100, 250, 800) a (200, 350, 850) |
| R01_Carro_X | R01_Robot_Delta | (2700, 200, 1450) a (2900, 400, 1600) | (2700, 200, 1450) a (2900, 400, 1600) |
| R01_Eje_Z | R01_Robot_Delta | (2760, 260, 1000) a (2840, 340, 1450) | (2760, 260, 1000) a (2840, 340, 1450) |
| R01_Ventosa | R01_Robot_Delta | (2770, 270, 970) a (2830, 330, 1000) | (2770, 270, 970) a (2830, 330, 1000) |

## Apariencias y capturas

- Amarillo seguridad · RGB (247, 184, 13)
- Antracita · RGB (54, 63, 67)
- Azul máquina · RGB (0, 84, 150)
- Banda azul · RGB (0, 92, 169)
- Banda blanca · RGB (245, 245, 245)
- Blanco señal · RGB (237, 240, 237)
- Carbono · Fibra de carbono
- Cinta kraft · RGB (163, 121, 76)
- Inox · Acero inoxidable - Satinado - Bruñido claro
- Kraft · Cartón
- Película · RGB (215, 234, 243), transparencia 72%
- Película bobinada · RGB (179, 208, 222), transparencia 25%
- Piso · RGB (190, 196, 202)
- Policarbonato · Policarbonato - Claro
- Queso · RGB (245, 235, 200)
- Rojo · RGB (216, 42, 49), transparencia 35%
- Tablero gris · RGB (203, 208, 203)
- Verde · RGB (35, 175, 91), transparencia 35%
- Vidrio HMI · RGB (54, 112, 147), transparencia 8%
- Ámbar · RGB (255, 171, 26), transparencia 35%
- F0_E18_prueba_v2.png · Realista
- Tramo_FinLinea_v2.png · Realista
- Tramo_FinLinea_v2_lateral.png · Realista

Las posiciones visuales de PE-03 se eligieron en la zona del vástago en F0 y al final de BT02 en el tramo. La segunda pareja de fotoceldas del tramo está antes del túnel E18.
