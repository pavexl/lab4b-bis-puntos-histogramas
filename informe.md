# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence (Pavel Ganchala, Matias Lamiña) · **Fecha:** 21/12/2026


## Resumen ejecutivo

El piloto Express presenta diferencias importantes en las ventas según la tienda y el tipo de día. Los fines de semana registran una mediana de 2470.5 USD, frente a 1573.5 USD en días laborables. Samborondón presenta la mediana más alta entre las cuatro tiendas. Antes de ampliar el formato, gerencia debe considerar estas diferencias y revisar los valores extremos identificados.

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | 120 |
| Tiendas | 4 |
| Días por tienda | 30 |
| Días laborables | 80 |
| Días de fin de semana | 40 |
| Valores faltantes | 0 |

Se verificó que 4 tiendas × 30 días = 120 registros y que los 80 días laborables más los 40 de fin de semana completan el total. La misma cobertura permite comparar las tiendas utilizando igual cantidad de observaciones.

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
|Samborondón |30 |2115.3 |1858.0 |547.5 |1566 |3781 |
|Cumbayá| 30|1999.3 | 1780.0|456.5 | 1445|2738 |
|El Inca | 30|1789.0 | 1589.5| 440.4|1274 |2558 |
|El Batán | 30|1569.7 | 1482.0 | 503.4| 320|2472 |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Laborable | 80| 1583.1| 1573.5| 242.7|1025 |2534 |
| Fin de semana |40 | 2438.8|2470.5 |473.3 |320 |3781 |
| **Todos** | 120|1868.3 | 1731.5| 525.9| 320|3781 |

Samborondón presenta la mediana más alta, con 1858 USD. La diferencia entre las medianas de los fines de semana y los días laborables es de 897 USD, lo que evidencia un comportamiento comercial distinto entre ambos grupos. La mediana es más estable frente a valores extremos que la media, porque no se ve tan afectada por observaciones muy altas o muy bajas.

## 3. Gráfico de puntos

### Puntos por tienda

![Ventas diarias por tienda](figuras/puntos_ventas_tienda.png)

Cada punto representa una observación diaria, y las líneas doradas indican la mediana de cada tienda. Samborondón presenta la mediana más alta (1858 USD), mientras que El Batán tiene la menor (1482 USD). Se observan valores elevados en Samborondón, especialmente uno de 3781 USD.

### Puntos por tipo de día

![Ventas por tienda y tipo de día](figuras/puntos_ventas_tipo_dia.png)

Los días laborables (azul) se concentran principalmente entre 1200 y 2000 USD, mientras que los fines de semana (dorado) presentan valores generalmente superiores a 2000 USD. La mediana de los fines de semana supera en 897 USD a la de los laborables. Destaca el valor de 320 USD registrado en El Batán durante un fin de semana.

## 4. Histogramas y elección de intervalos

### Comparación de histogramas

| Bins | Lectura | Problema |
|---:|---|---|
| 10 | Muestra dos concentraciones generales de ventas. | Pierde detalles al utilizar intervalos amplios. |
| 20 | Permite distinguir mejor las concentraciones y comparar los grupos. | Algunos intervalos tienen pocas observaciones. |
| 40 | Presenta mayor detalle de la distribución. | Muchos intervalos quedan vacíos o tienen pocos registros. |

**Histograma de 10 intervalos**

![Histograma de 10 intervalos](figuras/hist_bins10.png)

El histograma muestra dos concentraciones principales de ventas, una alrededor de los valores correspondientes a días laborables y otra en los fines de semana. El intervalo de mayor frecuencia reúne 42 observaciones, por lo que permite reconocer la forma general, aunque agrupa demasiados valores y oculta algunos detalles.

**Histograma de 20 intervalos**

![Histograma de 20 intervalos](figuras/hist_bins20.png)

Con 20 intervalos se distinguen mejor las concentraciones de ventas, cuyos intervalos de mayor frecuencia reúnen 26 y 15 observaciones. Esta cantidad permite observar la distribución con mayor detalle sin fragmentarla excesivamente, por lo que se selecciona como la alternativa más equilibrada.

**Histograma de 40 intervalos**

![Histograma de 40 intervalos](figuras/hist_bins40.png)

El histograma de 40 intervalos presenta una distribución más fragmentada, con numerosos intervalos de frecuencia baja o nula. Aunque ofrece mayor detalle, dificulta reconocer el comportamiento general de las ventas y hace menos clara su interpretación.

**Bins elegidos: 20.**

**Justificación con conteos:** con 10 intervalos, las principales concentraciones alcanzan 42 y 25 observaciones. Con 20 intervalos, los máximos son 26 y 15, permitiendo apreciar mejor la distribución. Con 40 intervalos aparecen numerosos intervalos vacíos o con pocas observaciones, por lo que 20 ofrece un equilibrio entre detalle y claridad.

La media general es de 1868.3 USD y la mediana de 1731.5 USD. La media es superior debido a la influencia de algunas ventas elevadas, que desplazan el promedio hacia la derecha. La separación también está relacionada con la combinación de los dos tipos de día.

## 5. Histograma por tipo de día

![Distribución de ventas por tipo de día](figuras/hist_por_tipo_dia.png)

Los días laborables presentan una distribución concentrada alrededor de 1500–1700 USD, mientras que los fines de semana se concentran aproximadamente entre 2400–2600 USD. Al separar ambos grupos se observan concentraciones diferenciadas. Por tanto, la forma bimodal del histograma general se explica principalmente por mezclar dos grupos con niveles de ventas distintos, y no necesariamente por una distribución bimodal dentro de cada grupo.

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible |
|---|---|---|---|---:|---|
| 15/11/2026 | Domingo | El Batán | Fin de semana | 320 | Posible cierre parcial, interrupción operativa o error de registro. |
| 21/11/2026 | Sábado | Samborondón | Fin de semana | 3781 | Posible promoción, evento comercial o aumento extraordinario de demanda. |
| 06/11/2026 | Viernes | Cumbayá | Laborable | 2534 | Posible promoción o incremento inusual de clientes. |

Las fechas corresponden al período del piloto (24/10–22/11/2026). Las explicaciones son hipótesis que deben verificarse con los registros operativos. Un valor puede parecer normal al analizar todos los datos, pero ser atípico dentro de su grupo; por ejemplo, 2534 USD es elevado para un día laborable, aunque se aproxima a las ventas habituales de algunos fines de semana.

## 7. Interpretación para gerencia

Las ventas del piloto presentan dos comportamientos diferenciados: los fines de semana registran mayores ventas que los días laborables, y Samborondón destaca por su mediana de 1858 USD. Se identificaron valores extremos, como los 320 USD de El Batán y los 3781 USD de Samborondón. Antes de escalar el formato, gerencia debería investigar estas observaciones y desarrollar estrategias comerciales diferenciadas según la tienda y el tipo de día.

## Checklist antes de entregar

- [x] Las verificaciones cierran en 120 registros, 30 por tienda y 80/40 por tipo de día.
- [x] La tabla resumen incluye n, media, mediana, desviación estándar, mínimo y máximo.
- [x] Los puntos muestran una observación por día, no promedios.
- [x] El jitter es pequeño, reproducible y permite visualizar las observaciones.
- [x] Los tres histogramas utilizan los mismos límites.
- [x] Los 20 intervalos elegidos están justificados mediante los conteos.
- [x] El histograma por tipo de día utiliza los mismos intervalos y escala en ambos paneles.
- [x] Se identifican tres días atípicos con fecha y explicación plausible.
- [x] Los gráficos cuentan con sus respectivas interpretaciones.
- [x] El código se ejecuta desde la raíz del repositorio y guarda los gráficos en `figuras/`.
