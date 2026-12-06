# Verificación de los modelos v3

| Ensamble | Ocurrencias | IPT nuevos | STEP (bytes) | Caja XYZ (mm) |
|---|---:|---:|---:|---|
| F0_E18_prueba_v3 | 62 | 39 | 336821 | (1500, 948, 1005) |
| Tramo_FinLinea_v3 | 450 | 252 | 2681754 | (20000, 4000, 2855) |

El total del tramo incluye siete subensambles. Los STEP se verificaron como AP214, en milímetros, con el mismo árbol de ocurrencias que los IAM reabiertos.

## Comparativo v2–v3

Cajas envolventes en milímetros, mínimo a máximo XYZ, medidas en los sólidos de los IAM guardados.

| Pieza | Ensamble v3 | Caja v2 | Caja v3 |
|---|---|---|---|
| BT01_Superficie | BT01_Banda_Entrada_v3 | (0, 0, 750) a (3000, 600, 800) | (0, 0, 750) a (3000, 600, 800) |
| BT02_Superficie | BT02_Banda_Salida_v3 | (10200, 0, 750) a (12200, 600, 800) | (10200, 0, 750) a (12200, 600, 800) |
| E16_Molde | E16_Termoformadora_v3 | (3200, 0, 750) a (10200, 600, 800) | (3200, 0, 750) a (10200, 600, 800) |
| E16_Sellador_Placa | E16_Termoformadora_v3 | (6600, 0, 950) a (7200, 600, 1000) | (6600, 0, 950) a (7200, 600, 1000) |
| E18_Rechazo_Fondo | E18_Inspeccion_v3 | (14200, -400, 0) a (14600, 0, 20) | (14200, -400, 0) a (14600, 0, 20) |
| E18_Rechazo_Pared_1 | E18_Inspeccion_v3 | (14200, -400, 20) a (14600, -390, 320) | (14200, -400, 20) a (14600, -390, 320) |
| E18_Rechazo_Pared_2 | E18_Inspeccion_v3 | (14200, -10, 20) a (14600, 0, 320) | (14200, -10, 20) a (14600, 0, 320) |
| E18_Rechazo_Pared_3 | E18_Inspeccion_v3 | (14200, -390, 20) a (14210, -10, 320) | (14200, -390, 20) a (14210, -10, 320) |
| E18_Rechazo_Pared_4 | E18_Inspeccion_v3 | (14590, -390, 20) a (14600, -10, 320) | (14590, -390, 20) a (14600, -10, 320) |
| E18_Superficie | E18_Inspeccion_v3 | (12200, 0, 750) a (15200, 600, 800) | (12200, 0, 750) a (15200, 600, 800) |
| E18_Vastago | E18_Inspeccion_v3 | (14310, 600, 810) a (14410, 650, 860) | (14310, 600, 810) a (14410, 650, 860) |
| E19_Caja_Fondo | E19_Encajado_v3 | (16900, 150, 800) a (17300, 450, 810) | (16900, 150, 800) a (17300, 450, 810) |
| E19_Caja_Pared_1 | E19_Encajado_v3 | (16900, 150, 810) a (17300, 160, 960) | (16900, 150, 810) a (17300, 160, 960) |
| E19_Caja_Pared_2 | E19_Encajado_v3 | (16900, 440, 810) a (17300, 450, 960) | (16900, 440, 810) a (17300, 450, 960) |
| E19_Caja_Pared_3 | E19_Encajado_v3 | (16900, 160, 810) a (16910, 440, 960) | (16900, 160, 810) a (16910, 440, 960) |
| E19_Caja_Pared_4 | E19_Encajado_v3 | (17290, 160, 810) a (17300, 440, 960) | (17290, 160, 810) a (17300, 440, 960) |
| F0_Banda_Superficie | F0_E18_prueba_v3 | (0, 0, 750) a (1500, 300, 800) | (0, 0, 750) a (1500, 300, 800) |
| F0_Contenedor_Fondo | F0_E18_prueba_v3 | (1000, -300, 0) a (1300, 0, 20) | (1000, -300, 0) a (1300, 0, 20) |
| F0_Contenedor_Pared_1 | F0_E18_prueba_v3 | (1000, -300, 20) a (1300, -290, 220) | (1000, -300, 20) a (1300, -290, 220) |
| F0_Contenedor_Pared_2 | F0_E18_prueba_v3 | (1000, -10, 20) a (1300, 0, 220) | (1000, -10, 20) a (1300, 0, 220) |
| F0_Contenedor_Pared_3 | F0_E18_prueba_v3 | (1000, -290, 20) a (1010, -10, 220) | (1000, -290, 20) a (1010, -10, 220) |
| F0_Contenedor_Pared_4 | F0_E18_prueba_v3 | (1290, -290, 20) a (1300, -10, 220) | (1290, -290, 20) a (1300, -10, 220) |
| F0_Pieza | F0_E18_prueba_v3 | (50, 100, 800) a (150, 200, 850) | (50, 100, 800) a (150, 200, 850) |
| F0_Vastago | F0_E18_prueba_v3 | (1110, 300, 805) a (1190, 350, 845) | (1110, 300, 805) a (1190, 350, 845) |
| Pieza_Queso | BT01_Banda_Entrada_v3 | (100, 250, 800) a (200, 350, 850) | (100, 250, 800) a (200, 350, 850) |
| R01_Carro_X | R01_Robot_Delta_v3 | (2700, 200, 1450) a (2900, 400, 1600) | (2700, 200, 1450) a (2900, 400, 1600) |
| R01_Eje_Z | R01_Robot_Delta_v3 | (2760, 260, 1000) a (2840, 340, 1450) | (2760, 260, 1000) a (2840, 340, 1450) |
| R01_Ventosa | R01_Robot_Delta_v3 | (2770, 270, 970) a (2830, 330, 1000) | (2770, 270, 970) a (2830, 330, 1000) |

## Holguras

Se intersectaron sólidos B-Rep de Inventor con las envolventes de comprobación. Se agregó un margen de 30 mm por cara en ejes móviles y sobre las trayectorias de caída hasta la cara superior del fondo de cada contenedor. Se comprobó la franja vertical de 30 mm sobre todo el ancho de las bandas y el molde. El paso del producto incluye 30 mm laterales y superiores, con la cara de apoyo sobre banda, molde o mesa como contacto intencional. Se excluyeron las 28 piezas funcionales y los alojamientos originales de los vástagos.

Envolventes usadas en ausencia de límites de junta de NX. Rechazo −200 mm en Y en F0 y E18. Robot +650 mm en X y −120 mm en Z. Sellador −100 mm en Z. Producto de 100 × 100 × 50 mm en el centro de las bandas y descenso sobre la zona central de cada contenedor. Estos valores acotan la comprobación geométrica.

| Ensamble | Ocurrencia | Zona de verificación |
|---|---|---|

Conflictos detectados en las envolventes comprobadas: **0**.

### Envolventes de F0_E18_prueba_v3

| Zona | Mínimo XYZ (mm) | Máximo XYZ (mm) |
|---|---|---|
| Altura libre F0 | (0, 0, 800.002) | (1500, 300, 830) |
| Producto F0 | (0, 70, 800.002) | (1500, 230, 880) |
| F0_Vastago | (1080, 70, 775) | (1220, 380, 875) |
| Rechazo F0 horizontal | (1070, -210, 800.002) | (1230, 230, 880) |
| Caída a contenedor F0 | (1070, -205, 20.002) | (1230, -45, 880) |

### Envolventes de Tramo_FinLinea_v3

| Zona | Mínimo XYZ (mm) | Máximo XYZ (mm) |
|---|---|---|
| Altura libre BT01 | (0, 0, 800.002) | (3000, 600, 830) |
| Altura libre E16 | (3200, 0, 800.002) | (10200, 600, 830) |
| Altura libre BT02 | (10200, 0, 800.002) | (12200, 600, 830) |
| Altura libre E18 | (12200, 0, 800.002) | (15200, 600, 830) |
| Producto en línea y mesa | (0, 220, 800.002) | (17200, 380, 880) |
| R01_Carro_X | (2670, 170, 1420) | (3580, 430, 1630) |
| R01_Eje_Z | (2730, 230, 850) | (3520, 370, 1480) |
| R01_Ventosa | (2740, 240, 820) | (3510, 360, 1030) |
| Producto elevado R01 | (2720, 220, 800.002) | (3530, 380, 1000) |
| E16_Sellador_Placa | (6570, -30, 820) | (7230, 630, 1030) |
| E18_Vastago | (14280, 370, 780) | (14440, 680, 890) |
| Rechazo E18 horizontal | (14280, -280, 800.002) | (14440, 380, 880) |
| Caída a contenedor E18 | (14280, -275, 20.002) | (14440, -75, 880) |

## Apariencias y capturas

- Amarillo seguridad · Amarillo
- Antracita · RGB (54, 63, 67)
- Azul máquina · Azul marino
- Banda azul · RGB (0, 92, 169)
- Banda blanca · RGB (245, 245, 245)
- Blanco señal · Blanco
- Carbono · Fibra de carbono
- Caucho negro · Caucho - Negro
- Cinta empaque · RGB (194, 148, 78), transparencia 12%
- Epoxi gris · RGB (181, 188, 194)
- HMI · RGB (34, 51, 63)
- Inox · Acero inoxidable - Satinado - Bruñido claro
- Kraft · Cartón
- Madera · Pino amarillo - Sólido natural brillo bajo
- Negro mate · RGB (35, 37, 39)
- Película · RGB (215, 234, 243), transparencia 72%
- Película bobinada · RGB (179, 208, 222), transparencia 25%
- Policarbonato · Policarbonato - Claro
- Queso · RGB (245, 235, 200)
- Rojo · RGB (216, 42, 49), transparencia 35%
- Rojo sólido · RGB (200, 34, 41)
- Tablero gris · RGB (203, 208, 203)
- Verde · RGB (35, 175, 91), transparencia 35%
- Verde sólido · RGB (35, 160, 96)
- Vidrio HMI · RGB (54, 112, 147), transparencia 8%
- Ámbar · RGB (255, 171, 26), transparencia 35%
- F0_E18_prueba_v3.png · Realista
- Tramo_FinLinea_v3.png · Realista
- Tramo_FinLinea_v3_Celda_R01.png · Realista
- Tramo_FinLinea_v3_Termoformadora_E16.png · Realista
- Tramo_FinLinea_v3_lateral.png · Realista

## Limitaciones

- Inventor Studio está instalado, pero su automatización COM no está disponible ((-2147319779, 'Biblioteca no registrada.', None, None)).
