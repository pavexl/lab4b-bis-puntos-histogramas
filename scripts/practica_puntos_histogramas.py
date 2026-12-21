# practica_puntos_histogramas.py — Práctica guiada 4b-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_puntos_histogramas.py
#
# Requiere: pandas, numpy, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)

def main():

    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_express.csv en `ventas`
    #         Imprime shape, dtypes y las primeras filas.
    #         Pista: pd.read_csv("data/ventas_express.csv")
    # ------------------------------------------------------------------

    # Cargar el archivo CSV
    ventas = pd.read_csv("data/ventas_express.csv")

    # Consultar dimensiones
    print("\n===== DIMENSIONES DEL DATASET =====")
    print(ventas.shape)

    # Consultar tipos de datos
    print("\n===== TIPOS DE DATOS =====")
    print(ventas.dtypes)

    # Mostrar primeras filas
    print("\n===== PRIMERAS FILAS =====")
    print(ventas.head())

    # ------------------------------------------------------------------
    # TODO 2: tablas resumen por tienda y por tipo_dia
    #         Columnas: count, mean, median, std, min, max.
    #         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
    #         Pista: ventas.groupby("tienda")["ventas"].agg([...])
    # ------------------------------------------------------------------

    # Tabla resumen por tienda
    resumen_tienda = (
        ventas.groupby("tienda")["ventas"]
        .agg(["count", "mean", "median", "std", "min", "max"])
        .round(1)
        .sort_values("median", ascending=False)
    )

    print("\n===== RESUMEN POR TIENDA =====")
    print(resumen_tienda)

    # Tabla resumen por tipo de día
    resumen_tipo_dia = (
        ventas.groupby("tipo_dia")["ventas"]
        .agg(["count", "mean", "median", "std", "min", "max"])
        .round(1)
    )

    print("\n===== RESUMEN POR TIPO DE DÍA =====")
    print(resumen_tipo_dia)

    # Verificar cantidad de registros
    print("\n===== VERIFICACIÓN DE REGISTROS =====")
    print("Total de registros:", len(ventas))
    print("\nRegistros por tienda:")
    print(ventas["tienda"].value_counts())

    print("\nRegistros por tipo de día:")
    print(ventas["tipo_dia"].value_counts())

    # Verificar valores faltantes
    print("\n===== VALORES FALTANTES =====")
    print(ventas.isnull().sum())

    # ------------------------------------------------------------------
    # TODO 3: gráfico de puntos por tienda
    #         - Ordena las tiendas por mediana descendente.
    #         - Un punto por observación: ax.scatter(x + jitter, ventas)
    #         - Jitter reproducible: rng = np.random.default_rng(7)
    #           jitter = rng.uniform(-0.16, 0.16, size=len(ventas))
    #         - Marca la mediana de cada tienda con un segmento dorado (ax.hlines).
    #         - Título, xlabel "Tienda", ylabel "Ventas diarias (USD)", ylim (0, 4000).
    #         - Leyenda con la mediana; guardar "puntos_ventas_tienda".
    # ------------------------------------------------------------------

    # 1. Ordenar las tiendas por mediana de mayor a menor
    orden = (
        ventas.groupby("tienda")["ventas"]
        .median()
        .sort_values(ascending=False)
        .index.tolist()
    )

    # 2. Asignar una posición numérica a cada tienda
    posicion = {tienda: i for i, tienda in enumerate(orden)}

    x = ventas["tienda"].map(posicion).to_numpy(dtype=float)

    # 3. Generar jitter reproducible
    rng = np.random.default_rng(7)
    jitter = rng.uniform(-0.16, 0.16, size=len(ventas))

    # 4. Crear el gráfico de puntos
    fig, ax = plt.subplots(figsize=(7, 4))

    ax.scatter(
        x + jitter,
        ventas["ventas"],
        s=30,
        color=AZUL,
        alpha=0.65,
        edgecolor="white",
        linewidth=0.4
    )

    # 5. Marcar la mediana de cada tienda
    for i, tienda in enumerate(orden):

        mediana = ventas.loc[
            ventas["tienda"] == tienda, "ventas"
        ].median()

        ax.hlines(
            mediana,
            i - 0.22,
            i + 0.22,
            color=ORO,
            linewidth=2.5
        )

    # 6. Configurar el gráfico
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)

    ax.set_ylim(0, 4000)

    ax.set_title("Ventas diarias por tienda")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")

    # 7. Agregar leyenda
    ax.legend(
        handles=[
            Line2D(
                [0], [0],
                color=ORO,
                linewidth=2.5,
                label="Mediana"
            )
        ]
    )

    # 8. Guardar el gráfico
    guardar(fig, "puntos_ventas_tienda")

    # ------------------------------------------------------------------
    # TODO 4: los mismos puntos, coloreados por tipo_dia
    #         - Un color por tipo de día (AZUL laborable, ORO fin de semana).
    #         - Leyenda con el título "Tipo de día"; mismo orden de tiendas y mismo jitter.
    #         - Guardar "puntos_ventas_tipo_dia".
    # ------------------------------------------------------------------

    # 1. Asignar colores según el tipo de día
    colores = ventas["tipo_dia"].map({
        "Laborable": AZUL,
        "Fin de semana": ORO
    })

    # 2. Crear el gráfico de puntos
    fig, ax = plt.subplots(figsize=(7, 4))

    ax.scatter(
        x + jitter,
        ventas["ventas"],
        s=30,
        color=colores,
        alpha=0.65,
        edgecolor="white",
        linewidth=0.4
    )

    # 3. Configurar los ejes
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)

    ax.set_ylim(0, 4000)

    ax.set_title("Ventas diarias por tienda y tipo de día")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")

    # 4. Agregar leyenda
    ax.legend(
        handles=[
            Line2D(
                [0], [0],
                marker="o",
                color="w",
                markerfacecolor=AZUL,
                markersize=8,
                label="Laborable"
            ),
            Line2D(
                [0], [0],
                marker="o",
                color="w",
                markerfacecolor=ORO,
                markersize=8,
                label="Fin de semana"
            )
        ],
        title="Tipo de día"
    )

    # 5. Guardar el gráfico
    guardar(fig, "puntos_ventas_tipo_dia")

    # ------------------------------------------------------------------
    # TODO 5: histogramas de 10 y 40 intervalos
    #         - Mismos límites en los dos: range=(ventas.min(), ventas.max()).
    #         - Título, xlabel "Ventas diarias (USD)", ylabel "Días", xlim (0, 4000).
    #         - Guardar "hist_bins10" y "hist_bins40".
    # ------------------------------------------------------------------

    # 1. Seleccionar los valores de ventas
    valores = ventas["ventas"]

    # 2. Definir los límites comunes
    limites = (valores.min(), valores.max())

    # 3. Histograma de 10 intervalos
    fig, ax = plt.subplots(figsize=(7, 4))

    ax.hist(
        valores,
        bins=10,
        range=limites,
        color=AZUL,
        edgecolor="white"
    )

    ax.set_title("Distribución de ventas diarias - 10 intervalos")
    ax.set_xlabel("Ventas diarias (USD)")
    ax.set_ylabel("Días")
    ax.set_xlim(0, 4000)

    guardar(fig, "hist_bins10")

    # 4. Histograma de 40 intervalos
    fig, ax = plt.subplots(figsize=(7, 4))

    ax.hist(
        valores,
        bins=40,
        range=limites,
        color=ORO,
        edgecolor="white"
    )

    ax.set_title("Distribución de ventas diarias - 40 intervalos")
    ax.set_xlabel("Ventas diarias (USD)")
    ax.set_ylabel("Días")
    ax.set_xlim(0, 4000)

    guardar(fig, "hist_bins40")

    # ------------------------------------------------------------------
    # TODO 6: histograma elegido (20 intervalos) con media y mediana
    #         - ax.axvline para la media (línea sólida) y la mediana (discontinua).
    #         - Leyenda con los valores redondeados.
    #         - Guardar "hist_bins20".
    # ------------------------------------------------------------------

    # 1. Calcular la media y la mediana
    media = valores.mean()
    mediana = valores.median()

    # 2. Crear el histograma de 20 intervalos
    fig, ax = plt.subplots(figsize=(7, 4))

    ax.hist(
        valores,
        bins=20,
        range=limites,
        color=AZUL,
        edgecolor="white"
    )

    # 3. Representar la media
    ax.axvline(
        media,
        color="red",
        linestyle="-",
        linewidth=2,
        label=f"Media: {media:,.1f} USD"
    )

    # 4. Representar la mediana
    ax.axvline(
        mediana,
        color=ORO,
        linestyle="--",
        linewidth=2,
        label=f"Mediana: {mediana:,.1f} USD"
    )

    # 5. Configurar el gráfico
    ax.set_title("Distribución de ventas diarias - 20 intervalos")
    ax.set_xlabel("Ventas diarias (USD)")
    ax.set_ylabel("Días")
    ax.set_xlim(0, 4000)

    # 6. Mostrar la leyenda
    ax.legend()

    # 7. Guardar el gráfico
    guardar(fig, "hist_bins20")

    # ------------------------------------------------------------------
    # TODO 7: histograma por tipo de día (dos paneles)
    #         - fig, axes = plt.subplots(1, 2, sharex=True, sharey=True)
    #         - Mismos bins (20) y el mismo range en los dos paneles.
    #         - Una línea vertical con la mediana de cada grupo.
    #         - Guardar "hist_por_tipo_dia".
    # ------------------------------------------------------------------

    # 1. Crear dos paneles para comparar los grupos
    fig, axes = plt.subplots(
        1, 2,
        figsize=(10, 4),
        sharex=True,
        sharey=True
    )

    # 2. Definir los grupos y sus colores
    grupos = ["Laborable", "Fin de semana"]
    colores = [AZUL, ORO]

    # 3. Crear un histograma para cada grupo
    for ax, grupo, color in zip(axes, grupos, colores):

        datos = ventas.loc[
            ventas["tipo_dia"] == grupo,
            "ventas"
        ]

        ax.hist(
            datos,
            bins=20,
            range=limites,
            color=color,
            edgecolor="white"
        )

        # Marcar la mediana del grupo
        mediana = datos.median()

        ax.axvline(
            mediana,
            color="red",
            linestyle="--",
            linewidth=2,
            label=f"Mediana: {mediana:,.1f} USD"
        )

        ax.set_title(f"{grupo} (n={len(datos)})")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.legend()

    # 4. Configurar los ejes generales
    axes[0].set_ylabel("Días")

    axes[0].set_xlim(0, 4000)

    fig.suptitle(
        "Distribución de ventas diarias por tipo de día"
    )

    # 5. Guardar el gráfico
    guardar(fig, "hist_por_tipo_dia")

    # ------------------------------------------------------------------
    # TODO 8: verificación final
    #         - Imprime los conteos por bin para 10, 20 y 40
    #           (np.histogram con el mismo range).
    #         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
    #         - Confirma que hay 6 gráficos en figuras/.
    # ------------------------------------------------------------------

    # 1. Imprimir los conteos por intervalo
    print("\n===== CONTEOS POR INTERVALO =====")

    for bins in [10, 20, 40]:
        conteos, bordes = np.histogram(
            valores,
            bins=bins,
            range=limites
        )

        print(f"\nHistograma de {bins} intervalos:")
        print(conteos)

        print("Total de observaciones:", conteos.sum())

    # 2. Identificar las tres ventas más bajas
    print("\n===== TRES VENTAS MÁS BAJAS =====")

    ventas_bajas = ventas.nsmallest(3, "ventas")[
        ["fecha", "tienda", "tipo_dia", "ventas"]
    ]

    print(ventas_bajas.to_string(index=False))

    # 3. Identificar las tres ventas más altas
    print("\n===== TRES VENTAS MÁS ALTAS =====")

    ventas_altas = ventas.nlargest(3, "ventas")[
        ["fecha", "tienda", "tipo_dia", "ventas"]
    ]

    print(ventas_altas.to_string(index=False))

    # 4. Confirmar los seis gráficos generados
    print("\n===== VERIFICACIÓN DE GRÁFICOS =====")

    archivos = [
        "puntos_ventas_tienda.png",
        "puntos_ventas_tipo_dia.png",
        "hist_bins10.png",
        "hist_bins20.png",
        "hist_bins40.png",
        "hist_por_tipo_dia.png"
    ]

    for archivo in archivos:
        existe = (SALIDA / archivo).exists()
        print(f"{archivo}: {'OK' if existe else 'FALTA'}")

    print("\nTotal de gráficos esperados:", len(archivos))

    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
