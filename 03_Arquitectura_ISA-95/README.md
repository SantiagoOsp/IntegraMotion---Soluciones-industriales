# 03 · Arquitectura de automatización ISA-95

La solución integra los cinco niveles de la pirámide: instrumentos y actuadores (nivel 0), PLC CompactLogix 5380 (nivel 1), SCADA (nivel 2), MES (nivel 3) y ERP SAP Business One (nivel 4), con un firewall entre la red de planta y la red administrativa.

**Recorrido de una orden.** El ERP crea la orden, el MES la convierte en lote y receta, el SCADA la envía al PLC, la línea produce, y la producción, los rechazos y el OEE suben de vuelta al MES y al ERP.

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
