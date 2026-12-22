# practica_puntos_histogramas.R — Práctica guiada 4b-bis (R)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_puntos_histogramas.R
#
# Requiere: ggplot2, dplyr.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

library(ggplot2)
library(dplyr)

AZUL <- "#205080"
ORO <- "#8a6d1f"

guardar <- function(p, nombre, width = 7, height = 4.2) {
  ggsave(file.path("figuras", paste0(nombre, ".png")), p,
         width = width, height = height, dpi = 150, bg = "white")
}

# TODO 0: crea la carpeta figuras/ si no existe.
#         Pista: dir.create("figuras", showWarnings = FALSE)
if (!dir.exists("figuras")) {
  dir.create("figuras", showWarnings = FALSE)
}

# ---------------------------------------------------------------------------
# TODO 1: carga data/ventas_express.csv en `ventas` e inspecciona la estructura
#         Pista: read.csv("data/ventas_express.csv"); str(ventas); head(ventas)
# ---------------------------------------------------------------------------
ventas <- read.csv("data/ventas_express.csv")

str(ventas)

head(ventas)
# ---------------------------------------------------------------------------
# TODO 2: tablas resumen por tienda y por tipo_dia
#         Columnas: n, media, mediana, desv, minimo, maximo.
#         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
#         Pista: group_by(...) |> summarise(n = n(), media = mean(ventas), ...)
# ---------------------------------------------------------------------------

# Tabla resumen por tienda
resumen_tienda <- ventas |>
  group_by(tienda) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  )

# Tabla resumen por tipo de día
resumen_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  )

# Mostrar las tablas
cat("\nResumen de ventas por tienda:\n")
print(resumen_tienda)

cat("\nResumen de ventas por tipo de día:\n")
print(resumen_tipo)

# Verificar cantidades de registros
cat("\nCantidad total de registros:", nrow(ventas), "\n")
cat("\nRegistros por tienda:\n")
print(count(ventas, tienda))

cat("\nRegistros por tipo de día:\n")
print(count(ventas, tipo_dia))

# ---------------------------------------------------------------------------
# TODO 3: ordena las tiendas por mediana descendente y conviértelas en factor.
#         Pista: levels = resumen_tienda$tienda (después de arrange(desc(mediana)))
#         Convierte tipo_dia en factor con niveles c("Laborable", "Fin de semana").
# ---------------------------------------------------------------------------
# Ordenar las tiendas por mediana descendente
resumen_tienda <- resumen_tienda |>
  arrange(desc(mediana))

# Convertir las variables en factores
ventas <- ventas |>
  mutate(
    tienda = factor(tienda, levels = resumen_tienda$tienda),
    tipo_dia = factor(tipo_dia,
                      levels = c("Laborable", "Fin de semana"))
  )

# Verificar el orden de las categorías
cat("\nOrden de las tiendas según su mediana:\n")
print(levels(ventas$tienda))

cat("\nOrden de los tipos de día:\n")
print(levels(ventas$tipo_dia))

# ---------------------------------------------------------------------------
# TODO 4: gráfico de puntos por tienda
#         - geom_jitter(width = 0.16, height = 0, alpha = 0.65, color = AZUL)
#         - mediana de cada tienda: stat_summary(fun = median, fun.min = median,
#           fun.max = median, geom = "errorbar", width = 0.5, color = ORO)
#         - labs(title, x = "Tienda", y = "Ventas diarias (USD)")
#         - coord_cartesian(ylim = c(0, 4000)) + theme_minimal()
#         - Guardar "puntos_ventas_tienda".
# ---------------------------------------------------------------------------

# Fijar semilla para que el jitter sea reproducible
set.seed(123)

# Crear gráfico de puntos por tienda
puntos_tienda <- ggplot(ventas, aes(x = tienda, y = ventas)) +
  geom_jitter(
    width = 0.16,
    height = 0,
    alpha = 0.65,
    color = AZUL
  ) +
  stat_summary(
    fun = median,
    fun.min = median,
    fun.max = median,
    geom = "errorbar",
    width = 0.5,
    color = ORO
  ) +
  labs(
    title = "Distribución de ventas diarias por tienda",
    x = "Tienda",
    y = "Ventas diarias (USD)"
  ) +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()

# Guardar gráfico
guardar(puntos_tienda, "puntos_ventas_tienda")

# ---------------------------------------------------------------------------
# TODO 5: los mismos puntos, coloreados por tipo_dia
#         - aes(color = tipo_dia) + scale_color_manual(values = c("Laborable" = AZUL,
#           "Fin de semana" = ORO))
#         - Leyenda con labs(color = "Tipo de día").
#         - Guardar "puntos_ventas_tipo_dia".
# ---------------------------------------------------------------------------

# Fijar semilla para reproducir la separación de los puntos
set.seed(123)

# Crear gráfico de puntos por tipo de día
puntos_tipo_dia <- ggplot(
  ventas,
  aes(x = tienda, y = ventas, color = tipo_dia)
) +
  geom_jitter(
    width = 0.16,
    height = 0,
    alpha = 0.65
  ) +
  scale_color_manual(
    values = c(
      "Laborable" = AZUL,
      "Fin de semana" = ORO
    )
  ) +
  labs(
    title = "Ventas diarias por tienda según tipo de día",
    x = "Tienda",
    y = "Ventas diarias (USD)",
    color = "Tipo de día"
  ) +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()

# Guardar gráfico
guardar(puntos_tipo_dia, "puntos_ventas_tipo_dia")

# ---------------------------------------------------------------------------
# TODO 6: histogramas de 10 y 40 intervalos
#         - geom_histogram(bins = b, boundary = limites[1], fill = AZUL, color = "white")
#         - limites <- range(ventas$ventas) para que todos los gráficos sean comparables.
#         - coord_cartesian(xlim = c(0, 4000)).
#         - Guardar "hist_bins10" y "hist_bins40".
# ---------------------------------------------------------------------------

# Obtener los límites de las ventas
limites <- range(ventas$ventas)

# Histograma de 10 intervalos
hist_10 <- ggplot(ventas, aes(x = ventas)) +
  geom_histogram(
    bins = 10,
    boundary = limites[1],
    fill = AZUL,
    color = "white"
  ) +
  labs(
    title = "Distribución de ventas diarias: 10 intervalos",
    x = "Ventas diarias (USD)",
    y = "Frecuencia"
  ) +
  coord_cartesian(xlim = c(0, 4000)) +
  theme_minimal()

# Guardar histograma de 10 intervalos
guardar(hist_10, "hist_bins10")

# Histograma de 40 intervalos
hist_40 <- ggplot(ventas, aes(x = ventas)) +
  geom_histogram(
    bins = 40,
    boundary = limites[1],
    fill = AZUL,
    color = "white"
  ) +
  labs(
    title = "Distribución de ventas diarias: 40 intervalos",
    x = "Ventas diarias (USD)",
    y = "Frecuencia"
  ) +
  coord_cartesian(xlim = c(0, 4000)) +
  theme_minimal()

# Guardar histograma de 40 intervalos
guardar(hist_40, "hist_bins40")

# ---------------------------------------------------------------------------
# TODO 7: histograma elegido (20 intervalos) con media y mediana
#         - geom_vline(xintercept = media, color = ORO) y otra discontinua para la mediana.
#         - subtitle que explique qué línea es cuál.
#         - Guardar "hist_bins20".
# ---------------------------------------------------------------------------

# Calcular la media y la mediana de las ventas
media <- mean(ventas$ventas)
mediana <- median(ventas$ventas)

# Crear histograma de 20 intervalos
hist_20 <- ggplot(ventas, aes(x = ventas)) +
  geom_histogram(
    bins = 20,
    boundary = limites[1],
    fill = AZUL,
    color = "white"
  ) +
  geom_vline(
    xintercept = media,
    color = ORO,
    linewidth = 1
  ) +
  geom_vline(
    xintercept = mediana,
    color = "red",
    linetype = "dashed",
    linewidth = 1
  ) +
  labs(
    title = "Distribución de ventas diarias: 20 intervalos",
    subtitle = "Línea dorada: media | Línea roja discontinua: mediana",
    x = "Ventas diarias (USD)",
    y = "Frecuencia"
  ) +
  coord_cartesian(xlim = c(0, 4000)) +
  theme_minimal()

# Guardar histograma
guardar(hist_20, "hist_bins20")

# ---------------------------------------------------------------------------
# TODO 8: histograma por tipo de día (dos paneles)
#         - aes(x = ventas, fill = tipo_dia) + geom_histogram(bins = 20, ...)
#         - facet_wrap(~ tipo_dia, ncol = 2)
#         - geom_vline con la mediana de cada grupo (data = medianas por tipo).
#         - coord_cartesian(xlim = c(0, 4000), ylim = c(0, 30)).
#         - Guardar "hist_por_tipo_dia" (width = 9.2, height = 4).
# ---------------------------------------------------------------------------

# Calcular la mediana de ventas por tipo de día
medianas_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(
    mediana = median(ventas),
    .groups = "drop"
  )

# Crear histograma por tipo de día
hist_tipo_dia <- ggplot(
  ventas,
  aes(x = ventas, fill = tipo_dia)
) +
  geom_histogram(
    bins = 20,
    boundary = limites[1],
    color = "white"
  ) +
  geom_vline(
    data = medianas_tipo,
    aes(xintercept = mediana),
    color = ORO,
    linewidth = 1,
    linetype = "dashed",
    inherit.aes = FALSE
  ) +
  scale_fill_manual(
    values = c(
      "Laborable" = AZUL,
      "Fin de semana" = ORO
    )
  ) +
  facet_wrap(~ tipo_dia, ncol = 2) +
  labs(
    title = "Distribución de ventas según tipo de día",
    x = "Ventas diarias (USD)",
    y = "Frecuencia",
    fill = "Tipo de día"
  ) +
  coord_cartesian(
    xlim = c(0, 4000),
    ylim = c(0, 30)
  ) +
  theme_minimal()

# Guardar gráfico
guardar(
  hist_tipo_dia,
  "hist_por_tipo_dia",
  width = 9.2,
  height = 4
)

# ---------------------------------------------------------------------------
# TODO 9: verificación final
#         - Imprime los conteos por bin para 10, 20 y 40 con hist(..., plot = FALSE).
#         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
#         - Confirma que hay 6 gráficos en figuras/.
# ---------------------------------------------------------------------------

# Conteos por intervalo de los histogramas
cat("\nConteos por intervalo: 10 bins\n")
conteos_10 <- hist(ventas$ventas, breaks = 10, plot = FALSE)
print(conteos_10$counts)

cat("\nConteos por intervalo: 20 bins\n")
conteos_20 <- hist(ventas$ventas, breaks = 20, plot = FALSE)
print(conteos_20$counts)

cat("\nConteos por intervalo: 40 bins\n")
conteos_40 <- hist(ventas$ventas, breaks = 40, plot = FALSE)
print(conteos_40$counts)

# Verificar que todos los conteos sumen 120 registros
cat("\nTotal de observaciones por histograma:\n")
cat("10 bins:", sum(conteos_10$counts), "\n")
cat("20 bins:", sum(conteos_20$counts), "\n")
cat("40 bins:", sum(conteos_40$counts), "\n")

# Obtener los tres valores más bajos
cat("\nTres ventas más bajas:\n")
ventas_bajas <- ventas |>
  arrange(ventas) |>
  select(fecha, tienda, tipo_dia, ventas) |>
  slice_head(n = 3)

print(ventas_bajas)

# Obtener los tres valores más altos
cat("\nTres ventas más altas:\n")
ventas_altas <- ventas |>
  arrange(desc(ventas)) |>
  select(fecha, tienda, tipo_dia, ventas) |>
  slice_head(n = 3)

print(ventas_altas)

# Verificar la cantidad de gráficos generados
graficos <- list.files(
  "figuras",
  pattern = "\\.png$",
  full.names = TRUE
)

cat("\nCantidad de gráficos en figuras/:",
    length(graficos), "\n")

print(basename(graficos))

cat("Listo: revisa los gráficos en figuras/\n")
