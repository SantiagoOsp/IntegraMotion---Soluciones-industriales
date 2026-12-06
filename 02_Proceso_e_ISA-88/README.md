# 02 · Proceso de quesos e ISA-88

La línea automatizada es la de quesos: **Q1 campesino**, **Q2 doble crema** y **Q3 mozzarella**. Con 37.000 L/día en la planta, la quesería procesa **21.000 L/día en 7 lotes repartidos en 3 tinas**, y produce 3.283 piezas de Q1, 1.652 piezas de Q2 y 54 bloques de Q3 al día.

| Tina | Lotes al día | Leche |
|---|---|---:|
| TQ-301 | 2 lotes de Q1 campesino de 4.500 L | 9.000 L |
| TQ-302 | 2 lotes de Q2 doble crema de 3.000 L (base y cadena) | 6.000 L |
| TQ-303 | 1 lote de Q3 mozzarella de 1.500 L y, en la tarde, el tercer lote de Q1 de 4.500 L | 6.000 L |
| **Total** | **7 lotes** | **21.000 L** |

En la demostración, el SCADA envía al PLC la receta, el número de lote, la cantidad y el peso mínimo; el PLC cuenta el lote y vacía la línea al terminarlo (ver [04_Grafcet_y_Ladder](../04_Grafcet_y_Ladder)).

| Archivo | Contenido |
|---|---|
| [PID_planta_y_queseria.pdf](PID_planta_y_queseria.pdf) | P&ID de la planta y de la quesería (ISA-5.1) |
| [PID_queseria_Plant3D.pdf](PID_queseria_Plant3D.pdf) | P&ID de las tinas en AutoCAD Plant 3D |

---

## 1. Planta, productos y selección de línea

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

### Justificación técnica de quesos

La selección se sustenta en rutas diferenciadas y recursos compartidos. Campesino requiere lavado, prensado y oreo; doble crema y mozzarella requieren acidificación de cuajada e hilado, con ingredientes y acondicionamiento diferentes.

El VSM a 37.000 L/día ([D05](../01_Caso_y_diagnostico/D05_VSM_Antes_Despues_37k.pdf)) identifica dos cuellos de botella: el hilado compartido de Q2 y Q3 y la carga manual de la termoformadora E16. Con la planta actual saldría solo el 48 % de las piezas pedidas. La propuesta incorpora una hiladora continua de 300 kg/h y una celda robotizada en la carga de E16.

Esta línea permite relacionar la selección de recetas con la reserva de equipos, las condiciones de proceso y la trazabilidad de producto y suero.

## 2. Distribución y flujo de proceso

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

![Distribución de diseño de la planta de quesos de 67 por 30 metros](imagenes/distribucion_planta_quesos.png)

![Flujo de referencia con las 22 estaciones de quesos](imagenes/flujo_estaciones_quesos.png)

Los planos corresponden a la base de diseño del equipo. La numeración se conserva en los diagramas y las tablas de este documento.

</details>

## 3. Aplicación de ISA-88

### 3.1 Modelo físico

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

IntegraMotion actúa como integradora de la solución; Lácteos Fúquene es la empresa representada en la jerarquía del proceso.

### 3.2 Modelo procedimental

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

### 3.3 Recetas y formulación de diseño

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

### 3.4 Condiciones de proceso

| Receta | Elaboración | Operación diferenciadora | Acondicionamiento |
|---|---|---|---|
| Q1 | Leche 34–35 °C; coagulación 30–40 min; corte 1,5–2 cm. | Lavado, salado, moldeo y prensa 30–60 min; referencia 45 min. | Oreo 4–6 °C, 2–4 h, hasta centro menor de 10 °C; E16. |
| Q2 | Leche 32–34 °C; cultivo hasta acidez 0,20–0,22 %; coagulación 30–40 min. | Acidificación E11 hasta pH 5,1–5,3; referencia 2,5 h; hilado 75–80 °C, crema y sal. | Enfriamiento E14 a 4–6 °C; referencia 6 h; E16. |
| Q3 | Leche 35–37 °C; cultivo termófilo; cocción hasta 38–40 °C. | Acidificación E12 hasta pH 5,1–5,3; referencia 3,5 h; hilado 75–80 °C. | Agua 4–8 °C, 1 h; salmuera 18–20 %, 6–8 h; E17. |

La pasteurización E04 considera 72–75 °C durante 15–20 s. El control supervisa temperatura, caudal y retención. El producto terminado se almacena en E21 a 2–4 °C.

Los tiempos son referencias de programación. El corte exige firmeza confirmada; el hilado exige pH medido y prueba de elasticidad satisfactoria. La temperatura del agua y la de la masa se registran como variables distintas.

### 3.5 Fases, permisos e interbloqueos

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

## 4. Instrumentación propuesta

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
