# 07 · Celda robotizada R-01

La celda carga la termoformadora E16: un **robot delta ABB IRB 360** con visión toma cada queso de la banda y lo deja en el alvéolo del molde, que la E16 sella al vacío. Es una celda *con* robot: el robot hace la operación auxiliar (alimentar la máquina) y la termoformadora es la que agrega valor.

El ciclo de carga baja de 9,4 s por pieza (manual) a 6,0 s, y la producción por E16 pasa de 2.377 a 4.526 piezas al día. ```mermaid
flowchart LR
  BT01["Banda BT-01<br/>queso sin empacar"] --> V["Visión<br/>ubica la pieza"] --> R["Robot delta<br/>ABB IRB 360"]
  R -->|"deja la pieza en el alvéolo"| E16["Termoformadora E16<br/>forma · sella al vacío · corta"]
  E16 --> E18["E18<br/>peso y metales"] --> E19["Encajado"]
```

Se compararon cuatro robots delta (ABB IRB 360, FANUC, KUKA KR 3 D1200 HM y Yaskawa); el IRB 360 obtuvo el mayor puntaje.

| Archivo | Contenido |
|---|---|
| [14_Seleccion_Robot_R01.pdf](14_Seleccion_Robot_R01.pdf) | Comparación y selección del robot |
| [10_Celda_Robotizada_Layout_y_Seguridad.pdf](10_Celda_Robotizada_Layout_y_Seguridad.pdf) | Layout de la celda, zonas y elementos de seguridad |
| [15_Analisis_Riesgos_Celda_R01.pdf](15_Analisis_Riesgos_Celda_R01.pdf) | Análisis de riesgos de la celda |
