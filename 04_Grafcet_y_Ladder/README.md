# 04 · Grafcet y lógica Ladder

El tramo automatizado va desde la banda de entrada hasta el encajado: banda BT-01, celda robotizada R-01, termoformadora E16, banda BT-02 e inspección E18. Las tres estaciones trabajan al mismo tiempo con piezas distintas, por eso el control se divide en **tres Grafcet en paralelo** que arrancan y paran juntos.

| Grafcet | Etapas | Qué hace |
|---|---|---|
| G1 · Celda robotizada R-01 | R0 a R9 | La banda trae la pieza; el robot la toma y la deja en el molde de la termoformadora |
| G2 · Termoformadora E16 | S0 a S4 | El molde avanza; bajo el sellador se detiene, sella al vacío y la pieza sigue |
| G3 · Inspección E18 | I0 a I5 | Decide: si no cumple peso o tiene metal, el cilindro la expulsa; si cumple, pasa al encajado |

**Programa.** `IM_Tramo.ACD` (Studio 5000 v32, Logix Emulate en el slot 2), rutina `MainRoutine` de 48 peldaños, ordenada como el Grafcet: etapas, temporizadores, salidas hacia el gemelo, contadores y gestión de recetas y lotes. Cada etapa se activa con la etapa anterior más su transición, se enclava y se apaga con la etapa siguiente o con el paro.

**Recetas y lotes (valor agregado).** Con la línea detenida, el PLC copia la receta, el lote, la cantidad y el peso mínimo que envía el SCADA. Cuenta las piezas cargadas por el robot y, al completar la cantidad, activa `Batch_Done`: el robot deja de tomar piezas y la línea se vacía para el cambio de lote.

| Archivo | Contenido |
|---|---|
| [Grafcet_completo_coordinacion_y_niveles.pdf](Grafcet_completo_coordinacion_y_niveles.pdf) | Grafcet de coordinación, nivel 1 (funcional), nivel 2 (tecnológico) y paso a Ladder |
| [D08_Grafcet_Funcional.pdf](D08_Grafcet_Funcional.pdf) | Grafcet funcional de las tres estaciones |
| [D09_Grafcet_Tecnologico.pdf](D09_Grafcet_Tecnologico.pdf) | Grafcet tecnológico con los tags del PLC |
| [IM_Tramo.ACD](IM_Tramo.ACD) | Proyecto de Studio 5000 |
| [05_Programa_Tramo_Completo.pdf](05_Programa_Tramo_Completo.pdf) | Programa peldaño por peldaño, tags y prueba |
| [08_Recetas_y_Lotes_PLC.pdf](08_Recetas_y_Lotes_PLC.pdf) | Recetas y lotes en el PLC |
| [09_Peldanos_Antes_y_Despues.pdf](09_Peldanos_Antes_y_Despues.pdf) | Cambios de peldaños al agregar recetas y lotes |
| [04_Logica_Grafcet_Ladder_E18.pdf](04_Logica_Grafcet_Ladder_E18.pdf) | Primera prueba: Grafcet y Ladder de la inspección E18 |
