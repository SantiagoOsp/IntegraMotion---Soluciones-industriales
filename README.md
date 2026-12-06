<p align="center"><img src="assets/logo.png" alt="IntegraMotion" width="320"></p>

<h3 align="center">Automatización de la línea de quesos de Lácteos Fúquene para 37.000 L/día</h3>

<p align="center">Integradora: <b>IntegraMotion S.A.S.</b> · Cliente: <b>Lácteos Fúquene S.A.S.</b>, planta de Ubaté (Cundinamarca)</p>

<p align="center">Proyecto integrador · Automatización de Procesos de Manufactura · Universidad Nacional de Colombia · 2026-2 · Equipo 5</p>

<p align="center">
<a href="https://santiagoosp.github.io/integramotion-web">Página web</a> ·
<a href="#">Video de sustentación (por agregar)</a> ·
<a href="#contenido">Contenido</a>
</p>

<p align="center">
<img src="assets/gemelo_nx.png" alt="Gemelo digital en NX" width="49%">
<img src="assets/celda_robotstudio.png" alt="Celda robotizada en RobotStudio" width="49%">
</p>

---

## El proyecto en una mirada

**El reto.** Lácteos Fúquene necesita llevar su planta de 25.000 a 37.000 L/día; la quesería pasa de 9.000 a 21.000 L/día para atender una cadena de supermercados y la exportación. Con la planta actual solo saldría el **48 %** de las piezas pedidas, por dos cuellos de botella: el hilado compartido de doble crema y mozzarella, y la carga manual de la termoformadora E16.

**La solución.** Instrumentación, PLC, SCADA y MES integrados desde el ERP hasta la máquina (ISA-95), recetas y lotes bajo ISA-88, una hiladora continua de 300 kg/h y una celda robotizada con robot delta en la carga de E16. Todo se validó en un gemelo digital en NX conectado al PLC y en Tecnomatix Plant Simulation.

| Indicador | Antes | Con el proyecto |
|---|---:|---:|
| Piezas por la termoformadora E16 al día | 2.377 | 4.526 (+90 %) |
| OEE de la termoformadora E16 | 28 % | 54 % |
| Piezas entregadas frente a las pedidas | 48 % | 92 % (mozzarella: 100 %) |

| Inversión y rentabilidad | |
|---|---:|
| Inversión total, sin IVA | COP 2.237,3 M |
| Duración | 15 meses, por fases (0 a 3) con compuertas de decisión |
| Valor presente neto (12 %, 10 años) | COP 820,5 M |
| Tasa interna de retorno | 19,4 % |
| Recuperación de la inversión | 4,5 años |

**Valor agregado**: recetas y lotes manejados en el PLC, un MES funcional con OEE y mantenimiento, correos automáticos de fallas y de cierre de turno, y comunicación entre los tres equipos por un broker MQTT en la nube.

---

## Contenido

1. [Caso y diagnóstico](#1--caso-y-diagnóstico)
2. [Proceso de quesos e ISA-88](#2--proceso-de-quesos-e-isa-88)
3. [Arquitectura de automatización ISA-95](#3--arquitectura-de-automatización-isa-95)
4. [Grafcet y lógica Ladder](#4--grafcet-y-lógica-ladder)
5. [Gemelo digital en NX](#5--gemelo-digital-en-nx)
6. [SCADA, MES y Node-RED](#6--scada-mes-y-node-red)
7. [Celda robotizada R-01](#7--celda-robotizada-r-01)
8. [Simulación en Tecnomatix Plant Simulation](#8--simulación-en-tecnomatix-plant-simulation)
9. [Gestión y finanzas](#9--gestión-y-finanzas)
10. [Evidencias y presentación](#10--evidencias-y-presentación)

Cada sección resume un módulo del proyecto y enlaza su material de apoyo (PDF, modelos y archivos fuente), que está en la carpeta del mismo número.

---

## Arquitectura de la demostración

```mermaid
flowchart LR
  subgraph PC1["PC 1 · Control y gemelo"]
    NX["Gemelo digital<br/>NX MCD"] <-->|OPC · RSLinx| PLC["PLC CompactLogix<br/>Logix Emulate"]
    PLC <-->|EtherNet/IP| N1["Node-RED<br/>pasarela"]
  end
  subgraph PC3["PC 3 · Supervisión y gestión"]
    SC["SCADA y MES<br/>Node-RED (ISA-101)"] --> MAIL["Correos"]
  end
  subgraph PC2["PC 2 · Celda"]
    RS["RobotStudio<br/>ABB IRB 360"]
  end
  N1 <-->|MQTT| B(("Broker MQTT<br/>en la nube"))
  SC <-->|MQTT| B
  RS <-->|OPC UA / MQTT| B
```

El detalle de protocolos y del recorrido de una orden está en la sección [3](#3--arquitectura-de-automatización-isa-95).

---

## 1 · Caso y diagnóstico

<sub>Carpeta: [01_Caso_y_diagnostico](01_Caso_y_diagnostico)</sub>

Lácteos Fúquene procesa hoy 25.000 L/día en tres líneas (yogur, quesos y UHT). El proyecto parte de una nueva demanda de **37.000 L/día**: la quesería pasa de 9.000 a 21.000 L/día por un contrato con una cadena de supermercados y la exportación.

**Diagnóstico.** Con la planta actual solo saldría el 48 % de las piezas de queso pedidas. Los cuellos de botella son el hilado compartido de doble crema y mozzarella (70 kg/h) y la carga manual de la termoformadora E16 (9,4 s por pieza).

**Material de apoyo**

| Archivo | Contenido |
|---|---|
| [D06_Arboles_Problemas_Objetivos.pdf](01_Caso_y_diagnostico/D06_Arboles_Problemas_Objetivos.pdf) | Árbol de problemas y árbol de objetivos |
| [D05_VSM_Antes_Despues_37k.pdf](01_Caso_y_diagnostico/D05_VSM_Antes_Despues_37k.pdf) | VSM de la línea de quesos antes y después, a 37.000 L/día |
| [VSM_lineas.pdf](01_Caso_y_diagnostico/VSM_lineas.pdf) | VSM del estado inicial de las líneas (25.000 L/día) |
| [EDT_proceso_productivo.pdf](01_Caso_y_diagnostico/EDT_proceso_productivo.pdf) | Desglose de las operaciones de las tres líneas y su nivel de automatización |
| [Medidas_organizacionales.pdf](01_Caso_y_diagnostico/Medidas_organizacionales.pdf) | Medidas organizacionales que acompañan la automatización |

<details>
<summary><b>Ver el estado inicial completo de la empresa: operación, finanzas, entorno, normas, flujo de valor y los doce hallazgos</b></summary>

Cómo está la empresa antes de las mejoras del proyecto: operación, finanzas, entorno, normas, flujo de valor de sus líneas, hallazgos del diagnóstico y la línea que se escogió para automatizar. Lácteos Fúquene es una empresa ficticia; sus cifras se construyeron con datos públicos de 2026.

##### 1. La empresa
Lácteos Fúquene nació como una quesera familiar en Ubaté, la cuenca lechera del norte de Cundinamarca, y creció hasta procesar 25.000 litros de leche al día. Hace diez años montó una planta UHT con envasado aséptico en bolsa y después una línea de yogur. Compra la leche a unos 300 productores de las rutas de Ubaté, Carmen de Carupa, Susa, Simijaca y Fúquene. Vende en Cundinamarca, Boyacá y Bogotá a cadenas, tiendas, tiendas de descuento, colegios, pizzerías y casinos.

| Dato | Valor |
|---|---|
| Razón social | Lácteos Fúquene S.A.S. |
| Ubicación | Planta en Ubaté, Cundinamarca |
| Tamaño | Mediana empresa por ingresos de manufactura (Decreto 957 de 2019): ventas de \$30.457 M |
| Leche procesada | 25.000 L/día; 7.350.000 L/año en 294 días de operación |
| Jornada | Lunes a sábado, dos turnos; 42 horas semanales por trabajador desde el 15 de julio de 2026 |
| Personal | Unas 100 personas; nómina de \$300 M al mes, costo empresa |
| Líneas | Yogur, quesos y UHT, con tres referencias cada una |
| Sistemas | SAP Business One para facturación e inventario; producción y calidad en papel y Excel; la planta UHT tiene su propio PLC de fábrica, sin conexión con el resto |

##### 2. Portafolio y producción
| Línea | Referencia | Leche (L/día) | Precio a distribuidor |
|---|---|---:|---:|
| Yogur | Y1 natural, vaso de 150 g | 1.400 | \$6.800/kg |
| | Y2 fresa, vaso de 150 g | 1.400 | \$7.100/kg |
| | Y3 mora, vaso de 150 g | 1.200 | \$7.100/kg |
| Quesos | Q1 campesino, 500 g | 4.500 | \$19.500/kg |
| | Q2 doble crema, 500 g | 3.000 | \$22.000/kg |
| | Q3 mozzarella, 2,5 kg | 1.500 | \$24.000/kg |
| UHT | L1 leche entera, bolsa de 1 L | 6.500 | \$3.100/L |
| | L2 deslactosada, bolsa de 1 L | 3.500 | \$3.600/L |
| | L3 bebida láctea de chocolate, 200 mL | 2.000 | \$5.250/L |
| Subproductos | Crema de leche al 40 % | | \$9.000/kg |
| | Suero a porcicultores | | \$30/kg |

Una sola recepción alimenta las nueve referencias. La descremadora deja cada leche con su grasa objetivo; la crema sobrante va al fundido del doble crema y el resto se vende. El yogur se incuba de noche y se llena en la mañana, los quesos se trabajan de día y la planta UHT corre en la mañana y queda libre en la tarde.

| Corriente | Cantidad al día |
|---|---:|
| Leche recibida | 25.000 L |
| Yogur | 4.785 kg (31.898 vasos) |
| Quesos | 1.095 kg |
| Leche UHT y bebida láctea | 11.609 L (9.627 bolsas y 9.908 porciones) |
| Crema vendida | 547 kg |
| Suero vendido | 8.188 kg |

##### 3. Situación financiera (2026, \$ M)
| Rubro | \$ M/año | % de ventas |
|---|---:|---:|
| Ventas de UHT | 12.315 | |
| Ventas de quesos | 6.772 | |
| Ventas de yogur | 9.851 | |
| Crema y suero | 1.519 | |
| **Ventas totales** | **30.457** | **100 %** |
| Leche cruda | (14.553) | 47,8 % |
| Insumos y empaques | (5.168) | 17,0 % |
| Nómina | (3.600) | 11,8 % |
| Energía, agua, gas y químicos | (1.218) | 4,0 % |
| Mantenimiento | (457) | 1,5 % |
| Distribución y ventas | (2.437) | 8,0 % |
| Merma y devoluciones | (609) | 2,0 % |
| Otros gastos administrativos | (609) | 2,0 % |
| **EBITDA** | **1.806** | **5,9 %** |
| Depreciación | (600) | 2,0 % |
| Intereses | (252) | 0,8 % |
| Impuesto de renta | (334) | 1,1 % |
| **Utilidad neta** | **620** | **2,0 %** |

| Activos | \$ M | Pasivos y patrimonio | \$ M |
|---|---:|---|---:|
| Cuentas por cobrar | 2.503 | Cuentas por pagar (leche e insumos) | 1.206 |
| Inventarios | 800 | Impuestos por pagar | 334 |
| Caja y bancos | 1.000 | Deuda financiera | 1.400 |
| Activos fijos netos | 6.500 | Patrimonio | 7.864 |
| **Total** | **10.804** | **Total** | **10.804** |

El margen neto de 2,0 % es normal en la industria láctea colombiana: las medianas lácteas promediaron 1,6 % entre 2014 y 2019. Hay tres razones:
- **La leche no se compra más barata por volumen.** El precio al productor se paga por calidad (Resolución 017 de 2012).
- **La leche UHT es la mitad del volumen y deja poco por litro**, porque compite con las grandes marcas y con las marcas propias.
- **Los dueños trabajan en la empresa** y su salario está en la nómina.

Con este margen, una caída de 5,9 % en el precio promedio de venta deja el EBITDA en cero. Por eso un proyecto de automatización no debe salir de la caja de la empresa: conviene financiarlo con crédito de fomento a un plazo que acompase las cuotas con lo que él mismo produce.

##### 4. El entorno
- **La leche define el negocio.** Es el 47,8 % de las ventas. El caso usa \$1.980 por litro puesto en planta.
- **El TLC con Estados Unidos.** Desde el 1 de enero de 2026, año 15 del acuerdo, la leche en polvo, los quesos, el yogur y los preparados lácteos de Estados Unidos entran a Colombia sin arancel y sin cupo. En 2025 Colombia importó 77.605 t de lácteos, el 53 % de Estados Unidos. En la otra dirección, el acuerdo le da al queso colombiano un cupo preferencial de 4.600 t al año.
- **Exposición de cada producto.**
  - La mozzarella para pizzerías está muy expuesta: compite con la importada.
  - La leche UHT, de forma indirecta, porque la leche en polvo puede reconstituirse.
  - El campesino y el doble crema, poco: son típicos, frescos y sin equivalente importado.
- **El mercado de quesos de la región.** Bogotá, Cundinamarca y Boyacá consumen entre 15.400 y 19.300 t de queso al año. Los hilados son cerca del 28 %. El consumo crece cerca de 4 % al año en volumen.
- **La jornada bajó a 42 horas** (Ley 2101 de 2021). Cubrir las mismas horas de operación exige relevos.
- **El dinero es caro, pero hay crédito de fomento.** Entre mayo y julio de 2026, el crédito ordinario a medianas empresas costó 15,7 % efectivo anual, y el de redescuento (Bancóldex, Finagro), 14,1 %.

##### 5. Normas que condicionan el proyecto
| Tema | Norma | Cómo condiciona el proyecto |
|---|---|---|
| Inocuidad y buenas prácticas | Resolución 2674 de 2013 | Equipos de diseño sanitario; limpieza validada y registrada |
| Leche y derivados | Decreto 616 de 2006 | La pasteurización se registra y desvía el flujo si baja la temperatura |
| Pago de la leche | Resolución 017 de 2012 | El pago al productor se liquida por calidad |
| Esterilidad del UHT | NTC 4433 | Cada lote UHT espera hasta 10 días la prueba de esterilidad |
| Vertimientos | Resolución 631 de 2015 | El suero tiene una carga orgánica muy alta |
| Beneficios tributarios | Estatuto Tributario, arts. 255, 256-1 y 258-1 | Descuento ambiental, crédito fiscal por innovación e IVA de activos productivos |
| Garantías mobiliarias | Ley 1676 de 2013 | Los equipos financiados pueden darse en prenda |
| Jornada laboral | Ley 2101 de 2021 | 42 horas semanales |
| Despidos | Ley 50 de 1990, art. 67 | El proyecto no despide: capacita y reasigna |
| Seguridad y salud en el trabajo | Decreto 1072 de 2015; Resolución 0312 de 2019 | El hilado a 80 °C es el trabajo de mayor riesgo de la planta |

##### 6. Cómo fluye el valor hoy
Las cuatro familias se mapearon con la EDT de la producción y el VSM del estado actual.

| Familia | Tiempo total | Proceso | Proceso / total | Cuello de botella |
|---|---:|---:|---:|---|
| Yogur | 4,5 días | 14,4 h | 13,3 % | Llenadora: 9,5 h en una ventana de 8 h |
| Queso campesino | 2,5 días | 11,3 h | 19,1 % | No hay; la termoformadora usa 7,9 de 10 h |
| Quesos hilados | 4,3 días | 16,6 h | 15,9 % | Hilado a mano: 8,4 h en una ventana de 7,4 h |
| UHT (L2) | 13,3 días | 7,2 h | 2,3 % | No hay; la planta trabaja 6,5 de 14 h |

| Recurso | Indicador | Valor |
|---|---|---:|
| Llenadora de yogur | OEE (0,70 × 0,82 × 0,97) | ≈ 56 % |
| Termoformadora (campesino y doble crema) | OEE (0,81 × 0,80 × 0,96) | ≈ 62 % |
| Hilado a mano (doble crema y mozzarella) | Carga sobre su ventana de 7,4 h | 114 % |
| Envasadoras asépticas UHT | Disponibilidad | ≈ 85 % |
| Tinas queseras | Rendimiento quesero y grasa en el suero | Sin registro |

En la termoformadora se pierden cada día unos 15 minutos en el arranque, 30 en el cambio de campesino a doble crema y 45 en fallas. El rendimiento de 0,80 viene de la carga manual de los alvéolos y de las microparadas de la lámina.

En las cuatro familias, la mayor parte del tiempo es espera. Parte la exige el producto (incubación, maduración, cuarentena) y parte depende de decisiones que hoy se toman por teléfono, a voz o con el criterio del operario.

##### 7. Diagnóstico: los doce hallazgos
| | Hallazgo |
|---|---|
| H1 | La grasa se estandariza a mano: se dejan 0,08 puntos de más en cada referencia |
| H2 | El yogur se incuba de noche sin vigilancia: cerca del 2 % se sobreacidifica o se reprocesa |
| H3 | Se regala producto en el llenado: 2 % de más en los vasos de yogur y 1 % en las bolsas de UHT |
| H4 | El UHT pierde 1 % del volumen en las interfases de arranque y cambio |
| H5 | El hilado del doble crema y la mozzarella es manual, a 80 °C; es el cuello de botella de los quesos y el trabajo más riesgoso |
| H6 | Los registros críticos están en papel y no hay trazabilidad de lote a proveedor; la merma y las devoluciones suman 2 % de las ventas |
| H7 | La limpieza y el mantenimiento son manuales y correctivos |
| H8 | El suero se vende sin enfriar a \$30/kg |
| H9 | La información vive en islas: Ventas promete sin saber qué máquinas fallan, y el 1 % de los quesos sale tarde o incompleto |
| H10 | Los puestos se asignan por costumbre: nadie vigila de noche el yogur y falta un puesto de mantenimiento autónomo |
| H11 | No se sabe cuánto queso sale de cada litro, lote por lote |
| H12 | El costo y la mezcla de los quesos se deciden con promedios |

H1 a H9 salen del análisis de la planta. H10 a H12 los encontramos en la etapa 0, al levantar la matriz de competencias y los datos de cada lote.

##### 8. La línea que se automatiza
| | Yogur | Quesos | UHT |
|---|---|---|---|
| Leche al día | 4.000 L | 9.000 L | 12.000 L |
| Ventas al año | \$9.851 M | \$6.772 M | \$12.315 M |
| Operaciones manuales | 11 de 18 (61 %) | 18 de 23 (78 %) | 8 de 18 (44 %) |
| Cuello de botella | Llenadora: 9,5 h en 8 h | Hilado a mano: 8,4 h en 7,4 h | No hay |
| Seguridad y ergonomía | Encajado manual | Amasado a mano a 80 °C; cajas de 10 kg | Estiba de paquetes de 6,3 kg |

| Criterio | Peso | Yogur | Quesos | UHT |
|---|---:|---:|---:|---:|
| Productos con rutas de proceso distintas | 25 % | 2 | 5 | 2 |
| Operaciones manuales hoy | 20 % | 4 | 5 | 2 |
| Cuello de botella que exige automatizar | 20 % | 3 | 5 | 1 |
| Beneficio económico directo | 15 % | 5 | 4 | 2 |
| Seguridad y ergonomía del trabajo | 10 % | 2 | 5 | 2 |
| Riqueza para la simulación (continuo, lote y discreto) | 10 % | 3 | 5 | 2 |
| **Puntaje ponderado** | | **3,15** | **4,85** | **1,80** |

La quesería gana aunque todos los criterios pesen lo mismo. Solo pierde en beneficio directo: el yogur tiene ahorros rápidos, pero son de control y de orden, y no tiene un cuello de botella que obligue a automatizar.

</details>

<p align="right"><a href="#contenido">Volver al contenido</a></p>

---

## 2 · Proceso de quesos e ISA-88

<sub>Carpeta: [02_Proceso_e_ISA-88](02_Proceso_e_ISA-88)</sub>

La línea automatizada es la de quesos: **Q1 campesino**, **Q2 doble crema** y **Q3 mozzarella**. Con 37.000 L/día en la planta, la quesería procesa **21.000 L/día en 7 lotes repartidos en 3 tinas**, y produce 3.283 piezas de Q1, 1.652 piezas de Q2 y 54 bloques de Q3 al día.

| Tina | Lotes al día | Leche |
|---|---|---:|
| TQ-301 | 2 lotes de Q1 campesino de 4.500 L | 9.000 L |
| TQ-302 | 2 lotes de Q2 doble crema de 3.000 L (base y cadena) | 6.000 L |
| TQ-303 | 1 lote de Q3 mozzarella de 1.500 L y, en la tarde, el tercer lote de Q1 de 4.500 L | 6.000 L |
| **Total** | **7 lotes** | **21.000 L** |

En la demostración, el SCADA envía al PLC la receta, el número de lote, la cantidad y el peso mínimo; el PLC cuenta el lote y vacía la línea al terminarlo (ver la sección 4).

**Material de apoyo**

| Archivo | Contenido |
|---|---|
| [PID_planta_y_queseria.pdf](02_Proceso_e_ISA-88/PID_planta_y_queseria.pdf) | P&ID de la planta y de la quesería (ISA-5.1) |
| [PID_queseria_Plant3D.pdf](02_Proceso_e_ISA-88/PID_queseria_Plant3D.pdf) | P&ID de las tinas en AutoCAD Plant 3D |

<details>
<summary><b>Ver el detalle técnico: planta, distribución, ISA-88 (modelo físico, procedimental, recetas, condiciones, fases) e instrumentación</b></summary>

##### 1. Planta, productos y selección de línea

| Línea | Referencias y presentación | Leche asignada por día | Participación |
|---|---|---:|---:|
| Yogur | Natural azucarado, fresa y mora. Vasos de 150 g. | 4.000 L | 11 % |
| **Quesos** | **Q1 campesino y Q2 doble crema, 500 g; Q3 mozzarella, 2,5 kg.** | **21.000 L** | **57 %** |
| UHT | Entera y deslactosada, 1 L; chocolate, 200 mL. | 12.000 L | 32 % |
| **Total** | **Tres líneas y nueve referencias.** | **37.000 L** | **100 %** |

```mermaid
flowchart TD
    REC["Recepción de leche<br/>37.000 L/día"]
    Y["Yogur: 4.000 L/día<br/>Natural, fresa y mora"]
    Q["Quesos: 21.000 L/día<br/>Línea seleccionada"]
    U["UHT: 12.000 L/día<br/>Entera, deslactosada y chocolate"]
    Q1["Q1 campesino<br/>3 lotes de 4.500 L"]
    Q2["Q2 doble crema<br/>2 lotes de 3.000 L"]
    Q3["Q3 mozzarella<br/>1 lote de 1.500 L"]
    REC --> Y
    REC --> Q
    REC --> U
    Q --> Q1
    Q --> Q2
    Q --> Q3
    classDef seleccionado fill:#dff3e8,stroke:#19865b,color:#123b2c,stroke-width:2px;
    class Q,Q1,Q2,Q3 seleccionado;
```

###### Justificación técnica de quesos

La selección se sustenta en rutas diferenciadas y recursos compartidos. Campesino requiere lavado, prensado y oreo; doble crema y mozzarella requieren acidificación de cuajada e hilado, con ingredientes y acondicionamiento diferentes.

El VSM a 37.000 L/día ([D05](01_Caso_y_diagnostico/D05_VSM_Antes_Despues_37k.pdf)) identifica dos cuellos de botella: el hilado compartido de Q2 y Q3 y la carga manual de la termoformadora E16. Con la planta actual saldría solo el 48 % de las piezas pedidas. La propuesta incorpora una hiladora continua de 300 kg/h y una celda robotizada en la carga de E16.

Esta línea permite relacionar la selección de recetas con la reserva de equipos, las condiciones de proceso y la trazabilidad de producto y suero.

##### 2. Distribución y flujo de proceso

La distribución de diseño considera **67 × 30 m**, 22 estaciones y aproximadamente 192,9 m² de huellas de equipos. Las dimensiones de equipos constituyen la base de implantación. El siguiente diagrama representa conexiones funcionales, sin escala geométrica.

```mermaid
flowchart LR
    subgraph zonaLeche ["Zona A–B · Leche"]
        estRecepcion["E01 Recepción y filtro"]
        estSilos["E02 Silos 1 y 2"]
        estEstandarizacion["E03 Descremadora y remezcla"]
        estPasteurizador["E04 Pasteurizador HTST"]
        estRecepcion --> estSilos --> estEstandarizacion --> estPasteurizador
    end
    subgraph zonaTinas ["Zona C · Tinas"]
        estTinaCampesino["E05 Tina 1 · Q1"]
        estTinaDobleCrema["E06 Tina 2 · Q2"]
        estTinaMozzarella["E07 Tina 3 · Q3"]
    end
    subgraph zonaFormado ["Zona D · Formado"]
        estSalado["E08 Salado en masa"]
        estPrensa["E09 Moldeo y prensa"]
        estOreo["E10 Oreo y desmolde"]
        estAcidezDobleCrema["E11 Acidificación Q2"]
        estAcidezMozzarella["E12 Acidificación Q3"]
        estHiladora["E13 Hiladora-moldeadora"]
        estFrioDobleCrema["E14 Enfriamiento Q2"]
        estSalmuera["E15 Agua y salmuera Q3"]
    end
    subgraph zonaEmpaque ["Zona E · Empaque"]
        estTermoformadora["E16 Termoformadora Q1/Q2 · celda R-01"]
        estEmpacadoraMozzarella["E17 Empacadora y túnel Q3"]
        estInspeccion["E18 Codificación, peso y metales"]
    end
    subgraph zonaDespacho ["Zona F · Despacho"]
        estEncajado["E19 Encajado"]
        estPaletizado["E20 Paletizado"]
        estCamaraFinal["E21 Cámaras de producto terminado"]
        estCargue["E22 Alistamiento y cargue"]
    end
    estPasteurizador --> estTinaCampesino
    estPasteurizador --> estTinaDobleCrema
    estPasteurizador --> estTinaMozzarella
    estTinaCampesino --> estSalado --> estPrensa --> estOreo --> estTermoformadora
    estTinaDobleCrema --> estAcidezDobleCrema --> estHiladora
    estTinaMozzarella --> estAcidezMozzarella --> estHiladora
    estHiladora --> estFrioDobleCrema --> estTermoformadora
    estHiladora --> estSalmuera --> estEmpacadoraMozzarella
    estTermoformadora --> estInspeccion
    estEmpacadoraMozzarella --> estInspeccion
    estInspeccion --> estEncajado --> estPaletizado --> estCamaraFinal --> estCargue
    classDef campesino fill:#e1f3e7,stroke:#278655,color:#123b2c;
    classDef pastaHilada fill:#fff0df,stroke:#c86b20,color:#60370c;
    classDef compartido fill:#e5eaf8,stroke:#536ba5,color:#1b2c50,stroke-width:2px;
    class estTinaCampesino,estSalado,estPrensa,estOreo campesino;
    class estTinaDobleCrema,estTinaMozzarella,estAcidezDobleCrema,estAcidezMozzarella,estFrioDobleCrema,estSalmuera,estEmpacadoraMozzarella pastaHilada;
    class estHiladora,estTermoformadora,estInspeccion,estEncajado,estPaletizado,estCamaraFinal,estCargue compartido;
```

Los equipos de recepción, silos, tratamiento inicial y servicios se coordinan con la planta. CIP es un servicio auxiliar fuera de la numeración E01–E22. E13 comparte capacidad entre Q2/Q3, E16 entre Q1/Q2; su carga la hace la celda robotizada R-01. E20 es el paletizado compartido por las líneas.

<details>
<summary>Plano de distribución y referencia gráfica de estaciones</summary>

![Distribución de diseño de la planta de quesos de 67 por 30 metros](02_Proceso_e_ISA-88/imagenes/distribucion_planta_quesos.png)

![Flujo de referencia con las 22 estaciones de quesos](02_Proceso_e_ISA-88/imagenes/flujo_estaciones_quesos.png)

</details>

##### 3. Aplicación de ISA-88

###### 3.1 Modelo físico

| Nivel | Aplicación |
|---|---|
| Empresa | Lácteos Fúquene S.A.S. |
| Sitio | Planta Ubaté. |
| Área | Fabricación de quesos. |
| Celda de proceso | PC-QUE: campesino Q1, doble crema Q2 y mozzarella Q3. |
| Unidades | Tinas, acidificación, prensa, hilado y acondicionamiento. |
| Módulos de equipo | Carga, dosificación, regulación térmica, agitación/corte y desuerado. |
| Módulos de control | Bomba, válvula, accionamiento de motor, mediciones y lazo térmico. |

```mermaid
flowchart TD
    EMP["Lácteos Fúquene S.A.S."] --> SIT["Planta Ubaté"]
    SIT --> AREA["Área de quesos"]
    AREA --> CEL["PC-QUE"]
    CEL --> T1["TQ-301 / E05 · Q1"]
    CEL --> T2["TQ-302 / E06 · Q2"]
    CEL --> T3["TQ-303 / E07 · Q3"]
    CEL --> UNI["Prensa E09, mesas E11/E12,<br/>hilado E13 y acondicionamiento E14/E15"]
    T1 --> CARGA["EM-301-Carga"]
    T1 --> TERM["EM-301-Térmico"]
    CARGA --> BOMBA["P-301 · Bomba"]
    CARGA --> VALV["XV-301 · Válvula"]
    CARGA --> MED["FT-301 · Caudal<br/>LT/LSHH-301 · Nivel"]
    TERM --> LAZO["TT-301 y regulación<br/>de la camisa térmica"]
```

| Unidad / estación | Función | Receta |
|---|---|---|
| TQ-301 / E05 | Tina 1, 5.000 L nominales; 2 lotes de 4.500 L al día. | Q1 |
| TQ-302 / E06 | Tina 2, 5.000 L nominales; 2 lotes de 3.000 L al día (base y cadena). | Q2 |
| TQ-303 / E07 | Tina 3, 5.000 L nominales; lote de Q3 de 1.500 L y, en la tarde, el tercer lote de Q1 (4.500 L). | Q3 y Q1 |
| PR-305 / E09 | Moldeo y prensado de piezas de 500 g. | Q1 |
| AC-311 / E11 | Acidificación de cuajada; pH de diseño 5,1–5,3. | Q2 |
| AC-312 / E12 | Acidificación de cuajada; pH de diseño 5,1–5,3. | Q3 |
| HI-306 / E13 | Hilado y moldeo; incorporación de crema y sal en Q2. | Q2/Q3 |
| CF-314 / E14 | Enfriamiento de doble crema. | Q2 |
| SA-307 / E15 | Agua fría y salmuera para mozzarella. | Q3 |

###### 3.2 Modelo procedimental

| Nivel | Aplicación a campesino Q1 |
|---|---|
| Procedimiento | Fabricar un lote de campesino. |
| Procedimiento de unidad | Elaborar cuajada en TQ-301. |
| Operación | Preparar leche para coagulación. |
| Fases | Verificar disponibilidad, cargar, ajustar temperatura, dosificar y confirmar adiciones. |

| Producto | Ruta después del tratamiento inicial E01–E04 |
|---|---|
| Q1 | E05: elaboración; E08: salado; E09: moldeo/prensa; E10: oreo; E16: termoformado; E18–E22: inspección y despacho. |
| Q2 | E06: inoculación/coagulación; E11: acidificación; E13: hilado y crema; E14: enfriamiento; E16: termoformado; E18–E22: salida. |
| Q3 | E07: inoculación/coagulación/cocción; E12: acidificación; E13: hilado; E15: agua/salmuera; E17: vacío/encogimiento; E18–E22: salida. |

###### 3.3 Recetas y formulación de diseño

Las recetas maestras son **RM-Q1-v3, RM-Q2-v3 y RM-Q3-v3**. La receta de control vincula la versión aprobada con orden, lote, cantidad, equipos y partidas de ingredientes.

Los cultivos se expresan como **cultivo líquido de trabajo**, no como concentrado DVS. El ejemplo de cuajo considera **200 IMCU/mL** y una dosis de diseño de **50 IMCU/L**. Los valores constituyen la base de formulación del proyecto, no una dosis universal para cualquier insumo.

| Ingrediente Q1 | Por 100 L de leche | Lote de 4.500 L |
|---|---:|---:|
| Leche pasteurizada, grasa 2,6 % | 100 L | 4.500 L |
| Cultivo mesófilo de trabajo | 0,50 L | 22,50 L |
| CaCl₂ equivalente | 15 g | 675 g |
| Cuajo, 200 IMCU/mL | 25 mL | 1.125 mL |
| Agua de lavado | 3 L | 135 L |
| Sal sobre cuajada escurrida | 1,5 kg/100 kg de cuajada | 0,015 × masa de cuajada |

| Ingrediente Q2 | Por 100 L de leche | Lote de 3.000 L |
|---|---:|---:|
| Leche entera pasteurizada, grasa 3,6 % | 100 L | 3.000 L |
| Cultivo mesófilo de trabajo, dosis de diseño | 0,50 L | 15 L |
| Cuajo, 200 IMCU/mL | 25 mL | 750 mL |
| Crema pasteurizada, grasa de diseño 40 % | 1 kg | 30 kg |
| Sal sobre cuajada escurrida | 1,5 kg/100 kg de cuajada | 0,015 × masa de cuajada |

| Ingrediente o recurso Q3 | Por 100 L de leche | Lote de 1.500 L |
|---|---:|---:|
| Leche pasteurizada, grasa 2,6 % | 100 L | 1.500 L |
| Cultivo termófilo de trabajo | 1 L | 15 L |
| CaCl₂ equivalente | 10 g | 150 g |
| Cuajo, 200 IMCU/mL | 25 mL | 375 mL |
| Medio de hilado | Agua apta a 75–80 °C | Según carga y equipo |
| Salmuera, concentración de diseño 20 % m/m | 20 kg de sal + 80 kg de agua | Recurso de proceso, no incorporación total al queso |

La asignación de leche indica la carga base; los ingredientes adicionales se contabilizan aparte. La autorización de carga considera capacidad útil, ingredientes y margen de operación. Los balances usan masa y densidad medida para conciliar queso, suero, efluentes y mermas.

###### 3.4 Condiciones de proceso

| Receta | Elaboración | Operación diferenciadora | Acondicionamiento |
|---|---|---|---|
| Q1 | Leche 34–35 °C; coagulación 30–40 min; corte 1,5–2 cm. | Lavado, salado, moldeo y prensa 30–60 min; referencia 45 min. | Oreo 4–6 °C, 2–4 h, hasta centro menor de 10 °C; E16. |
| Q2 | Leche 32–34 °C; cultivo hasta acidez 0,20–0,22 %; coagulación 30–40 min. | Acidificación E11 hasta pH 5,1–5,3; referencia 2,5 h; hilado 75–80 °C, crema y sal. | Enfriamiento E14 a 4–6 °C; referencia 6 h; E16. |
| Q3 | Leche 35–37 °C; cultivo termófilo; cocción hasta 38–40 °C. | Acidificación E12 hasta pH 5,1–5,3; referencia 3,5 h; hilado 75–80 °C. | Agua 4–8 °C, 1 h; salmuera 18–20 %, 6–8 h; E17. |

La pasteurización E04 considera 72–75 °C durante 15–20 s. El control supervisa temperatura, caudal y retención. El producto terminado se almacena en E21 a 2–4 °C.

Los tiempos son referencias de programación. El corte exige firmeza confirmada; el hilado exige pH medido y prueba de elasticidad satisfactoria. La temperatura del agua y la de la masa se registran como variables distintas.

###### 3.5 Fases, permisos e interbloqueos

| Fase | Condición de inicio | Fin de fase | Respuesta ante fallo |
|---|---|---|---|
| Verificar | Orden y receta autorizadas. | Unidad disponible, limpia y sin CIP activo. | Bloquear inicio si faltan permisos. |
| Cargar | Ruta correcta y capacidad disponible. | Volumen programado alcanzado; bomba detenida y válvula cerrada. | Detener por nivel alto, medición inválida o falta de caudal. |
| Ajustar temperatura | Producto cargado y sensor válido. | Temperatura dentro del intervalo autorizado. | Retener por sensor inválido o sobretemperatura. |
| Dosificar | Temperatura permitida e ingredientes identificados. | Cantidad registrada y adición confirmada. | Bloquear avance sin confirmación. |
| Coagular/cortar | Cuajo registrado y agitación detenida. | Firmeza confirmada antes del corte. | Mantener espera y registrar decisión autorizada. |
| Acidificar/hilar | Cultivo identificado; recurso de hilado reservado. | Acidez/pH de receta y elasticidad aprobados. | Retener ante muestra inválida o condición no satisfactoria. |
| Empacar/liberar | Producto identificado y acondicionado. | Peso, sello y calidad registrados. | Rechazar o retener producto y registrar motivo. |

```mermaid
flowchart TD
    INI["Solicitud de carga Q1"] --> PER{"¿Tina limpia, disponible<br/>y ruta autorizada?"}
    PER -->|No| BLO["Bloquear inicio y registrar motivo"]
    PER -->|Sí| ACT["Abrir XV-301 y arrancar P-301"]
    ACT --> MED["Leer FT-301 y nivel LT/LSHH-301"]
    MED --> FAL{"¿Nivel alto o<br/>medición inválida?"}
    FAL -->|Sí| STOP["Detener bomba, cerrar válvula<br/>y generar alarma"]
    FAL -->|No| VOL{"¿Total alcanzado<br/>4.500 L?"}
    VOL -->|No| MED
    VOL -->|Sí| FIN["Detener bomba y cerrar válvula<br/>Registrar volumen y fin de fase"]
```

Las confirmaciones manuales, incluida firmeza y prueba de elasticidad, identifican operador, hora y lote. Grafcet, Ladder y las pruebas funcionales desarrollan esta especificación en los módulos de control y gemelo digital.

##### 4. Instrumentación propuesta

| Señal o elemento | Función | Decisión asociada |
|---|---|---|
| FT-301 | Totalizar leche cargada en TQ-301. | Finalizar carga al volumen de receta. |
| LT/LSHH-301 | Medir nivel y detectar nivel alto. | Proteger contra sobrellenado. |
| TT-301 | Medir temperatura de tina. | Regular camisa y autorizar fases térmicas. |
| P-301 / XV-301 | Bombear y habilitar entrada. | Ejecutar o detener carga. |
| M-301 | Agitar y cortar. | Seleccionar modo y detener durante coagulación. |
| BAL-01 | Pesar ingredientes y cuajada. | Verificar dosis y calcular sal. |
| pH-M01 | Medición de muestra con equipo calibrado. | Autorizar hilado según pH y elasticidad. |
| Temperatura de E13 | Registrar agua y masa. | Supervisar hilado. |
| Temperatura y concentración de E15 | Supervisar agua fría y salmuera. | Controlar acondicionamiento Q3. |
| Inspección E18 | Peso, codificación y metales. | Rechazo y trazabilidad de empaque. |

Los identificadores de tina se replican para TQ-302 y TQ-303. Cada señal especifica origen físico, entrada manual o variable simulada. Los interbloqueos locales del PLC se conservan ante pérdida de comunicación con gestión.

</details>

<p align="right"><a href="#contenido">Volver al contenido</a></p>

---

## 3 · Arquitectura de automatización ISA-95

<sub>Carpeta: [03_Arquitectura_ISA-95](03_Arquitectura_ISA-95)</sub>

La solución integra los cinco niveles de la pirámide: instrumentos y actuadores (nivel 0), PLC CompactLogix 5380 (nivel 1), SCADA (nivel 2), MES (nivel 3) y ERP SAP Business One (nivel 4), con un firewall entre la red de planta y la red administrativa.

```mermaid
flowchart TB
  N4["Nivel 4 · ERP<br/>SAP Business One"]
  N3["Nivel 3 · MES<br/>órdenes, lotes, OEE, mantenimiento, correos"]
  N2["Nivel 2 · SCADA<br/>recetas, alarmas, tendencias (ISA-101)"]
  N1["Nivel 1 · Control<br/>PLC CompactLogix 5380 · controlador del robot · E18"]
  N0["Nivel 0 · Campo<br/>sensores, válvulas, bandas, robot, termoformadora"]
  N4 <-->|"API REST · firewall"| N3
  N3 <--> N2
  N2 <-->|"EtherNet/IP · MQTT"| N1
  N1 <--> N0
```

**Recorrido de una orden.** El ERP crea la orden, el MES la convierte en lote y receta, el SCADA la envía al PLC, la línea produce, y la producción, los rechazos y el OEE suben de vuelta al MES y al ERP.

```mermaid
sequenceDiagram
  participant ERP
  participant MES
  participant SCADA
  participant PLC
  participant L as Línea y celda
  ERP->>MES: Orden (queso, cantidad, fecha)
  MES->>SCADA: Lote y receta (verifica mantenimiento)
  SCADA->>PLC: Receta, lote, cantidad, peso mínimo y START
  PLC->>L: Marcha de bandas, robot y termoformadora
  L-->>PLC: Piezas buenas, rechazos y estado
  PLC-->>SCADA: Contadores, alarmas, lote completo
  SCADA-->>MES: Producción, paros y causas
  MES-->>ERP: Producción por lote y consumos
```

**Comunicaciones de la demostración.**

| Enlace | Protocolo |
|---|---|
| Gemelo NX ↔ PLC | OPC (RSLinx con Logix Emulate) |
| Node-RED ↔ PLC | EtherNet/IP |
| Entre los tres portátiles | MQTT por un broker en la nube |
| Node-RED ↔ RobotStudio | OPC UA |
| MES → correo | SMTP |

**Material de apoyo**

| Archivo | Contenido |
|---|---|
| [D01_Arquitectura_Comunicaciones.pdf](03_Arquitectura_ISA-95/D01_Arquitectura_Comunicaciones.pdf) | Arquitectura de comunicaciones por niveles |
| [D03_Piramide_ISA95.pdf](03_Arquitectura_ISA-95/D03_Piramide_ISA95.pdf) | Pirámide ISA-95 con los equipos y sistemas de cada nivel |
| [D04_Secuencia_Orden.pdf](03_Arquitectura_ISA-95/D04_Secuencia_Orden.pdf) | Recorrido de una orden de producción del ERP a la máquina y de vuelta |
| [Casos_piramide.pdf](03_Arquitectura_ISA-95/Casos_piramide.pdf) | Casos de decisión a través de la pirámide |
| [07_Arquitectura_y_Conclusiones_Reto.pdf](03_Arquitectura_ISA-95/07_Arquitectura_y_Conclusiones_Reto.pdf) | Arquitectura final y conclusiones del reto |

<p align="right"><a href="#contenido">Volver al contenido</a></p>

---

## 4 · Grafcet y lógica Ladder

<sub>Carpeta: [04_Grafcet_y_Ladder](04_Grafcet_y_Ladder)</sub>

El tramo automatizado va desde la banda de entrada hasta el encajado: banda BT-01, celda robotizada R-01, termoformadora E16, banda BT-02 e inspección E18. Las tres estaciones trabajan al mismo tiempo con piezas distintas, por eso el control se divide en **tres Grafcet en paralelo** que arrancan y paran juntos.

| Grafcet | Etapas | Qué hace |
|---|---|---|
| G1 · Celda robotizada R-01 | R0 a R9 | La banda trae la pieza; el robot la toma y la deja en el molde de la termoformadora |
| G2 · Termoformadora E16 | S0 a S4 | El molde avanza; bajo el sellador se detiene, sella al vacío y la pieza sigue |
| G3 · Inspección E18 | I0 a I5 | Decide: si no cumple peso o tiene metal, el cilindro la expulsa; si cumple, pasa al encajado |

**Grafcet de coordinación.** Con `Start_PB` (receta y lote cargados) las tres ramas se activan a la vez (divergencia en Y); con `Stop_PB`, la puerta de la celda abierta o una falla, las tres vuelven a reposo.

```mermaid
flowchart TB
  L0["L0 · Línea en reposo<br/>R0, S0 e I0 activas"] -->|"Start_PB · receta y lote cargados"| Y{{"Divergencia en Y"}}
  Y --> G1["G1 · Celda R-01<br/>R1 a R9"]
  Y --> G2["G2 · Termoformadora E16<br/>S1 a S4"]
  Y --> G3["G3 · Inspección E18<br/>I1 a I5"]
  G1 -. "pieza en el molde · PE-02" .-> G2
  G2 -. "empaque en la banda · PE-03" .-> G3
  G1 & G2 & G3 --> C{{"Convergencia en Y"}}
  C -->|"Stop_PB · puerta abierta · falla"| L0
```

**G1 · Celda robotizada, nivel tecnológico.** Las salidas que no aparecen en una etapa están en 0 (por ejemplo, en R7 se corta el vacío porque `R01_Grip` ya no está activa).

```mermaid
flowchart TB
  R0["R0"] -->|Start_PB| R1["R1 · BT01_Run"]
  R1 -->|"PE01_Detect · NOT Batch_Done"| R2["R2 · R01_Z_Cmd · T_R2 = 1 s"]
  R2 -->|T_R2.DN| R3["R3 · R01_Z_Cmd, R01_Grip · T_R3 = 0,5 s"]
  R3 -->|T_R3.DN| R4["R4 · R01_Grip · T_R4 = 1 s"]
  R4 -->|T_R4.DN| R5["R5 · R01_Grip, R01_X_Go · T_R5 = 2 s"]
  R5 -->|T_R5.DN| R6["R6 · R01_Grip, R01_X_Go, R01_Z_Cmd · T_R6 = 1 s"]
  R6 -->|T_R6.DN| R7["R7 · R01_X_Go, R01_Z_Cmd · T_R7 = 0,5 s · Batch_Pick +1"]
  R7 -->|T_R7.DN| R8["R8 · R01_X_Go · T_R8 = 1 s"]
  R8 -->|T_R8.DN| R9["R9 · T_R9 = 2 s"]
  R9 -->|T_R9.DN| R1
```

**Programa.** `IM_Tramo.ACD` (Studio 5000 v32, Logix Emulate en el slot 2), rutina `MainRoutine` de 48 peldaños, ordenada como el Grafcet: etapas, temporizadores, salidas hacia el gemelo, contadores y gestión de recetas y lotes. Cada etapa se activa con la etapa anterior más su transición, se enclava y se apaga con la etapa siguiente o con el paro.

**Recetas y lotes (valor agregado).** Con la línea detenida, el PLC copia la receta, el lote, la cantidad y el peso mínimo que envía el SCADA. Cuenta las piezas cargadas por el robot y, al completar la cantidad, activa `Batch_Done`: el robot deja de tomar piezas y la línea se vacía para el cambio de lote.

**Material de apoyo**

| Archivo | Contenido |
|---|---|
| [Grafcet_completo_coordinacion_y_niveles.pdf](04_Grafcet_y_Ladder/Grafcet_completo_coordinacion_y_niveles.pdf) | Grafcet de coordinación, nivel 1 (funcional), nivel 2 (tecnológico) y paso a Ladder |
| [D08_Grafcet_Funcional.pdf](04_Grafcet_y_Ladder/D08_Grafcet_Funcional.pdf) | Grafcet funcional de las tres estaciones |
| [D09_Grafcet_Tecnologico.pdf](04_Grafcet_y_Ladder/D09_Grafcet_Tecnologico.pdf) | Grafcet tecnológico con los tags del PLC |
| [IM_Tramo.ACD](04_Grafcet_y_Ladder/IM_Tramo.ACD) | Proyecto de Studio 5000 |
| [05_Programa_Tramo_Completo.pdf](04_Grafcet_y_Ladder/05_Programa_Tramo_Completo.pdf) | Programa peldaño por peldaño, tags y prueba |
| [08_Recetas_y_Lotes_PLC.pdf](04_Grafcet_y_Ladder/08_Recetas_y_Lotes_PLC.pdf) | Recetas y lotes en el PLC |
| [09_Peldanos_Antes_y_Despues.pdf](04_Grafcet_y_Ladder/09_Peldanos_Antes_y_Despues.pdf) | Cambios de peldaños al agregar recetas y lotes |
| [04_Logica_Grafcet_Ladder_E18.pdf](04_Grafcet_y_Ladder/04_Logica_Grafcet_Ladder_E18.pdf) | Primera prueba: Grafcet y Ladder de la inspección E18 |

<p align="right"><a href="#contenido">Volver al contenido</a></p>

---

## 5 · Gemelo digital en NX

<sub>Carpeta: [05_Gemelo_digital_NX](05_Gemelo_digital_NX)</sub>

Modelo del tramo de salida en **NX Mechatronics Concept Designer** (`modelo/Tramo_MCD.prt`): banda de entrada BT-01, robot de la celda (modelado como pórtico de dos ejes X y Z con ventosa), termoformadora E16, banda BT-02, inspección E18 con cilindro de rechazo y encajado E19. El robot delta real se simula en RobotStudio ([07_Celda_robotizada](07_Celda_robotizada)).

**13 señales enlazadas con el PLC por OPC** (RSLinx con Logix Emulate):

| Tipo | Señales |
|---|---|
| 4 sensores (NX → PLC) | `PE01_Detect`, `PE02_Detect`, `PE03_Detect`, `PE04_Detect` |
| 9 actuadores (PLC → NX) | `BT01_Run`, `BT02_Run`, `BT03_Run`, `R01_Z_Cmd`, `R01_X_Go`, `R01_Grip`, `E16_Run`, `E16_Seal`, `CY01_Extend` |

Las señales son de tipo entero en NX (RSLinx las entrega como Int) y BOOL en el PLC.

**Material de apoyo**

| Carpeta o archivo | Contenido |
|---|---|
| [modelo](05_Gemelo_digital_NX/modelo) | Ensamble del tramo y piezas en NX; `Tramo_MCD.prt` es el modelo con física y señales |
| [piezas_inventor](05_Gemelo_digital_NX/piezas_inventor) | Piezas fuente en Autodesk Inventor |
| [03_Propuesta_Gemelo_Digital_NX.pdf](05_Gemelo_digital_NX/03_Propuesta_Gemelo_Digital_NX.pdf) | Propuesta del gemelo, equipos modelados y señales |
| [02_Guia_NX_Prueba_Banda_Sensor_Cilindro.pdf](05_Gemelo_digital_NX/02_Guia_NX_Prueba_Banda_Sensor_Cilindro.pdf) | Primera prueba: banda, sensor y cilindro conectados al PLC |

<p align="right"><a href="#contenido">Volver al contenido</a></p>

---

## 6 · SCADA, MES y Node-RED

<sub>Carpeta: [06_SCADA_MES_NodeRED](06_SCADA_MES_NodeRED)</sub>

Tres flujos de Node-RED, uno por portátil, comunicados por MQTT (broker público, tópicos `integramotion5/...`).

| Flujo | Equipo | Función |
|---|---|---|
| [IntegraMotion_PC1.json](06_SCADA_MES_NodeRED/flujos/IntegraMotion_PC1.json) | PC 1 | Pasarela: lee el PLC por EtherNet/IP y publica el estado de la línea; escribe en el PLC las órdenes del SCADA; simula la controladora de peso y el detector de metales de E18 |
| [IntegraMotion_PC2.json](06_SCADA_MES_NodeRED/flujos/IntegraMotion_PC2.json) | PC 2 | Enlace con RobotStudio por OPC UA: arranque del robot, puerta de la celda y rearme |
| [IntegraMotion_PC3_v3_ISA101.json](06_SCADA_MES_NodeRED/flujos/IntegraMotion_PC3_v3_ISA101.json) | PC 3 | SCADA bajo ISA-101 y MES ligero: recetas y lotes, órdenes del ERP, alarmas por prioridad, tendencias, históricos, OEE de E16, fallas, mantenimiento por horas y correos automáticos |

Para usar los correos hay que configurar la cuenta SMTP en el nodo *Correo* del PC 3.

**Material de apoyo**

| Archivo | Contenido |
|---|---|
| [06_NodeRED_Pasarela_y_SCADA.pdf](06_SCADA_MES_NodeRED/06_NodeRED_Pasarela_y_SCADA.pdf) | Arquitectura, tópicos MQTT, instalación y cálculo del OEE |

Las capturas de la prueba final están en [capturas](06_SCADA_MES_NodeRED/capturas): lotes y órdenes, estado de la línea, tendencias y OEE, alarmas, bloqueo por mantenimiento y el correo de cierre de turno.

<p align="right"><a href="#contenido">Volver al contenido</a></p>

---

## 7 · Celda robotizada R-01

<sub>Carpeta: [07_Celda_robotizada](07_Celda_robotizada)</sub>

La celda carga la termoformadora E16: un **robot delta ABB IRB 360** con visión toma cada queso de la banda y lo deja en el alvéolo del molde, que la E16 sella al vacío. Es una celda *con* robot: el robot hace la operación auxiliar (alimentar la máquina) y la termoformadora es la que agrega valor.

El ciclo de carga baja de 9,4 s por pieza (manual) a 6,0 s, y la producción por E16 pasa de 2.377 a 4.526 piezas al día.

```mermaid
flowchart LR
  BT01["Banda BT-01<br/>queso sin empacar"] --> V["Visión<br/>ubica la pieza"] --> R["Robot delta<br/>ABB IRB 360"]
  R -->|"deja la pieza en el alvéolo"| E16["Termoformadora E16<br/>forma · sella al vacío · corta"]
  E16 --> E18["E18<br/>peso y metales"] --> E19["Encajado"]
```

Se compararon cuatro robots delta (ABB IRB 360, FANUC, KUKA KR 3 D1200 HM y Yaskawa); el IRB 360 obtuvo el mayor puntaje.

**Material de apoyo**

| Archivo | Contenido |
|---|---|
| [14_Seleccion_Robot_R01.pdf](07_Celda_robotizada/14_Seleccion_Robot_R01.pdf) | Comparación y selección del robot |
| [10_Celda_Robotizada_Layout_y_Seguridad.pdf](07_Celda_robotizada/10_Celda_Robotizada_Layout_y_Seguridad.pdf) | Layout de la celda, zonas y elementos de seguridad |
| [15_Analisis_Riesgos_Celda_R01.pdf](07_Celda_robotizada/15_Analisis_Riesgos_Celda_R01.pdf) | Análisis de riesgos de la celda |
| [APM.rspag.zip](07_Celda_robotizada/APM.rspag.zip) | Estación de RobotStudio (Pack and Go) con el IRB 360 y su controlador virtual. Se abre en RobotStudio con *Unpack and Work* |

<p align="right"><a href="#contenido">Volver al contenido</a></p>

---

## 8 · Simulación en Tecnomatix Plant Simulation

<sub>Carpeta: [08_Simulacion_Tecnomatix](08_Simulacion_Tecnomatix)</sub>

La línea de quesos se simuló a 37.000 L/día en dos escenarios con la misma demanda: **antes** (planta actual) y **después** (hiladora continua y celda robotizada). El takt es de 10,2 s; el tiempo entre piezas buenas baja de 21,2 s a 11,1 s, y las piezas buenas por hora suben de 170 a 323.

**Material de apoyo**

| Archivo | Contenido |
|---|---|
| [19_Resultados_Tecnomatix_37000L.pdf](08_Simulacion_Tecnomatix/19_Resultados_Tecnomatix_37000L.pdf) | Resultados de la simulación: throughput, takt, OEE y MLT |
| [11_Base_Tecnomatix_37000L.pdf](08_Simulacion_Tecnomatix/11_Base_Tecnomatix_37000L.pdf) | Datos base del modelo |
| [SimulacionAPMJ.spp](08_Simulacion_Tecnomatix/SimulacionAPMJ.spp) | Modelo de Plant Simulation con los escenarios antes y después |

<p align="right"><a href="#contenido">Volver al contenido</a></p>

---

## 9 · Gestión y finanzas

<sub>Carpeta: [09_Gestion_y_finanzas](09_Gestion_y_finanzas)</sub>

El proyecto dura **15 meses** (octubre de 2026 a diciembre de 2027) en cuatro fases con compuertas de decisión: el cliente solo invierte en la siguiente fase cuando la anterior demuestra resultados. Inversión total de **COP 2.237,3 M** sin IVA (1.432,3 M en equipos) y 4.243 horas de ingeniería. Todo se entrega llave en mano con 10 % de margen, menos la hiladora y el CIP, que van por gestión de compra.

```mermaid
gantt
  title Cronograma por fases (15 meses)
  dateFormat YYYY-MM
  axisFormat %b %y
  section Fase 0
  Ingeniería y validación virtual (12 semanas) :f0, 2026-10, 3M
  section Fase 1
  Instrumentación, control, SCADA y MES :f1, 2027-01, 4M
  section Fase 2
  Hiladora continua y CIP :f2, 2027-04, 4M
  section Fase 3
  Celda robotizada :f3, 2027-08, 5M
```

| Indicador | Valor |
|---|---:|
| Valor presente neto (12 %, 10 años, pesos de 2026) | COP 820,5 M |
| Tasa interna de retorno | 19,4 % |
| Recuperación | 4,5 años |
| Beneficio anual en régimen | COP 882,3 M |

**Material de apoyo**

| Archivo | Contenido |
|---|---|
| [D07_EDT_Responsables.pdf](09_Gestion_y_finanzas/D07_EDT_Responsables.pdf) | EDT con responsables |
| [D02_Cronograma_Gantt.pdf](09_Gestion_y_finanzas/D02_Cronograma_Gantt.pdf) | Cronograma por fases con compuertas |
| [Presupuesto_IntegraMotion_37k.xlsx](09_Gestion_y_finanzas/Presupuesto_IntegraMotion_37k.xlsx) | Presupuesto por áreas y equipos |
| [Modelo_Financiero_IntegraMotion_37k.xlsx](09_Gestion_y_finanzas/Modelo_Financiero_IntegraMotion_37k.xlsx) | Modelo financiero a 10 años |
| [20_Modelo_Financiero_37000L.pdf](09_Gestion_y_finanzas/20_Modelo_Financiero_37000L.pdf) | Explicación del modelo financiero y sensibilidades |
| [17_Como_se_calcula_el_precio.pdf](09_Gestion_y_finanzas/17_Como_se_calcula_el_precio.pdf) | Cómo se calcula el precio de la oferta |
| [16_Oferta_Comercial_IntegraMotion.pdf](09_Gestion_y_finanzas/16_Oferta_Comercial_IntegraMotion.pdf) | Oferta comercial |

<p align="right"><a href="#contenido">Volver al contenido</a></p>

---

## 10 · Evidencias y presentación

<sub>Carpeta: [10_Evidencias_y_presentacion](10_Evidencias_y_presentacion)</sub>

**Material de apoyo**

| Archivo o carpeta | Contenido |
|---|---|
| [PC1_PLC_NX_NodeRED](10_Evidencias_y_presentacion/PC1_PLC_NX_NodeRED) | Capturas del PC 1: Emulate, RSLinx, Studio 5000 en línea, Node-RED, SCADA y gemelo en NX |
| [11_NX_tramo_salida.png](10_Evidencias_y_presentacion/11_NX_tramo_salida.png) | Vista del gemelo del tramo de salida |
| [22_Diapositivas_Video.pdf](10_Evidencias_y_presentacion/22_Diapositivas_Video.pdf) | Diapositivas de la sustentación |
| [00_Glosario.pdf](10_Evidencias_y_presentacion/00_Glosario.pdf) | Glosario de términos del proyecto |

Las capturas del SCADA y del MES están en [06_SCADA_MES_NodeRED/capturas](06_SCADA_MES_NodeRED/capturas).

**Video de sustentación:** *(enlace de YouTube por agregar)*

<p align="right"><a href="#contenido">Volver al contenido</a></p>

## Equipo

<table>
<tr>
<td align="center" width="16%"><img src="assets/foto_santiago.png" width="110" alt="Santiago Ospina"><br><b>Santiago Ospina</b><br>CEO<br><sub>Gestión, ISA-95, ERP, web y repositorio</sub></td>
<td align="center" width="16%"><img src="assets/foto_marco.png" width="110" alt="Marco Morales"><br><b>Marco Morales</b><br>CTO<br><sub>ISA-88, PLC, Grafcet y Ladder, gemelo NX, comunicaciones</sub></td>
<td align="center" width="16%"><img src="assets/foto_dixon.png" width="110" alt="Dixon Cuesta"><br><b>Dixon Cuesta</b><br>CFO<br><sub>Finanzas, cronograma, SCADA y MES</sub></td>
<td align="center" width="16%"><img src="assets/foto_yesid.png" width="110" alt="Yesid Ojeda"><br><b>Yesid Ojeda</b><br>COO<br><sub>VSM y Tecnomatix</sub></td>
<td align="center" width="16%"><img src="assets/foto_juan.png" width="110" alt="Juan Andrés Moreno"><br><b>Juan Andrés Moreno</b><br>CDO<br><sub>Problema, medidas y Tecnomatix</sub></td>
<td align="center" width="16%"><img src="assets/foto_carlos.png" width="110" alt="Carlos Guzmán"><br><b>Carlos Guzmán</b><br>CCO<br><sub>Instrumentación y celda robotizada</sub></td>
</tr>
</table>

## Software

Studio 5000 Logix Designer v32 y Logix Emulate · RSLinx Classic · Siemens NX (Mechatronics Concept Designer) · Node-RED 4 con Dashboard 2 · ABB RobotStudio · Tecnomatix Plant Simulation · Autodesk Inventor.
