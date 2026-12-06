# 05 · Gemelo digital en NX

Modelo del tramo de salida en **NX Mechatronics Concept Designer** (`modelo/Tramo_MCD.prt`): banda de entrada BT-01, robot de la celda (modelado como pórtico de dos ejes X y Z con ventosa), termoformadora E16, banda BT-02, inspección E18 con cilindro de rechazo y encajado E19. El robot delta real se simula en RobotStudio ([07_Celda_robotizada](../07_Celda_robotizada)).

**13 señales enlazadas con el PLC por OPC** (RSLinx con Logix Emulate):

| Tipo | Señales |
|---|---|
| 4 sensores (NX → PLC) | `PE01_Detect`, `PE02_Detect`, `PE03_Detect`, `PE04_Detect` |
| 9 actuadores (PLC → NX) | `BT01_Run`, `BT02_Run`, `BT03_Run`, `R01_Z_Cmd`, `R01_X_Go`, `R01_Grip`, `E16_Run`, `E16_Seal`, `CY01_Extend` |

Las señales son de tipo entero en NX (RSLinx las entrega como Int) y BOOL en el PLC.

| Carpeta o archivo | Contenido |
|---|---|
| [modelo](modelo) | Ensamble del tramo y piezas en NX; `Tramo_MCD.prt` es el modelo con física y señales |
| [piezas_inventor](piezas_inventor) | Piezas fuente en Autodesk Inventor |
| [03_Propuesta_Gemelo_Digital_NX.pdf](03_Propuesta_Gemelo_Digital_NX.pdf) | Propuesta del gemelo, equipos modelados y señales |
| [02_Guia_NX_Prueba_Banda_Sensor_Cilindro.pdf](02_Guia_NX_Prueba_Banda_Sensor_Cilindro.pdf) | Primera prueba: banda, sensor y cilindro conectados al PLC |
