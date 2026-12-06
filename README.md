<p align="center"><img src="assets/logo.png" alt="IntegraMotion" width="320"></p>

<h3 align="center">Automatización de la línea de quesos de Lácteos Fúquene para 37.000 L/día</h3>

<p align="center">Integradora: <b>IntegraMotion S.A.S.</b> · Cliente: <b>Lácteos Fúquene S.A.S.</b>, planta de Ubaté (Cundinamarca)</p>

<p align="center">Proyecto integrador · Automatización de Procesos de Manufactura · Universidad Nacional de Colombia · 2026-2 · Equipo 5</p>

<p align="center">
<a href="https://santiagoosp.github.io/integramotion-web">Página web</a> ·
<a href="#">Video de sustentación (por agregar)</a> ·
<a href="#organización-del-repositorio">Repositorio</a>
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

**Valor agregado** (más allá de lo que pide la guía): recetas y lotes manejados en el PLC, un MES funcional con OEE y mantenimiento, correos automáticos de fallas y de cierre de turno, y comunicación entre los tres equipos por un broker MQTT en la nube.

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

El detalle de protocolos y del recorrido de una orden está en [03_Arquitectura_ISA-95](03_Arquitectura_ISA-95).

---

## Organización del repositorio

| Carpeta | Contenido |
|---|---|
| [01_Caso_y_diagnostico](01_Caso_y_diagnostico) | Estado inicial de la empresa, árboles de problemas y objetivos, VSM antes y después, medidas organizacionales |
| [02_Proceso_e_ISA-88](02_Proceso_e_ISA-88) | Línea de quesos, distribución de planta, P&ID, modelo físico y procedimental ISA-88, recetas, fases e instrumentación |
| [03_Arquitectura_ISA-95](03_Arquitectura_ISA-95) | Arquitectura de comunicaciones, pirámide ISA-95, recorrido de una orden y casos de decisión |
| [04_Grafcet_y_Ladder](04_Grafcet_y_Ladder) | Grafcet de coordinación, funcional y tecnológico; programa en Studio 5000 con recetas y lotes |
| [05_Gemelo_digital_NX](05_Gemelo_digital_NX) | Modelo del tramo de salida en NX Mechatronics Concept Designer y sus 13 señales |
| [06_SCADA_MES_NodeRED](06_SCADA_MES_NodeRED) | Flujos de Node-RED de los tres equipos, SCADA y MES, capturas de la prueba final |
| [07_Celda_robotizada](07_Celda_robotizada) | Selección del robot, layout, seguridad y análisis de riesgos de la celda R-01 |
| [08_Simulacion_Tecnomatix](08_Simulacion_Tecnomatix) | Simulación de la línea antes y después en Plant Simulation |
| [09_Gestion_y_finanzas](09_Gestion_y_finanzas) | EDT, cronograma, presupuesto, modelo financiero y oferta comercial |
| [10_Evidencias_y_presentacion](10_Evidencias_y_presentacion) | Evidencias de la línea funcionando, diapositivas de la sustentación y glosario |

La versión de noviembre (entrega 1) quedó guardada con la etiqueta [`entrega-1-noviembre`](../../tree/entrega-1-noviembre); el historial de commits muestra la evolución del proyecto.

---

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
