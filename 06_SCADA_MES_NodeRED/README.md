# 06 · SCADA, MES y Node-RED

Tres flujos de Node-RED, uno por portátil, comunicados por MQTT (broker público, tópicos `integramotion5/...`).

| Flujo | Equipo | Función |
|---|---|---|
| [IntegraMotion_PC1.json](flujos/IntegraMotion_PC1.json) | PC 1 | Pasarela: lee el PLC por EtherNet/IP y publica el estado de la línea; escribe en el PLC las órdenes del SCADA; simula la controladora de peso y el detector de metales de E18 |
| [IntegraMotion_PC2.json](flujos/IntegraMotion_PC2.json) | PC 2 | Enlace con RobotStudio por OPC UA: arranque del robot, puerta de la celda y rearme |
| [IntegraMotion_PC3_v3_ISA101.json](flujos/IntegraMotion_PC3_v3_ISA101.json) | PC 3 | SCADA bajo ISA-101 y MES ligero: recetas y lotes, órdenes del ERP, alarmas por prioridad, tendencias, históricos, OEE de E16, fallas, mantenimiento por horas y correos automáticos |

Los flujos no contienen credenciales. Para usar los correos hay que configurar la cuenta SMTP en el nodo *Correo* del PC 3.

| Archivo | Contenido |
|---|---|
| [06_NodeRED_Pasarela_y_SCADA.pdf](06_NodeRED_Pasarela_y_SCADA.pdf) | Arquitectura, tópicos MQTT, instalación y cálculo del OEE |

Las capturas de la prueba final están en [capturas](capturas): lotes y órdenes, estado de la línea, tendencias y OEE, alarmas, bloqueo por mantenimiento y el correo de cierre de turno.
