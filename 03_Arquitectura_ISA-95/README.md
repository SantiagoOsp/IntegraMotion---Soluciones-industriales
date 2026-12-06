# 03 · Arquitectura de automatización ISA-95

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

| Archivo | Contenido |
|---|---|
| [D01_Arquitectura_Comunicaciones.pdf](D01_Arquitectura_Comunicaciones.pdf) | Arquitectura de comunicaciones por niveles |
| [D03_Piramide_ISA95.pdf](D03_Piramide_ISA95.pdf) | Pirámide ISA-95 con los equipos y sistemas de cada nivel |
| [D04_Secuencia_Orden.pdf](D04_Secuencia_Orden.pdf) | Recorrido de una orden de producción del ERP a la máquina y de vuelta |
| [Casos_piramide.pdf](Casos_piramide.pdf) | Casos de decisión a través de la pirámide |
| [07_Arquitectura_y_Conclusiones_Reto.pdf](07_Arquitectura_y_Conclusiones_Reto.pdf) | Arquitectura final y conclusiones del reto |
