# Hipótesis 2: dependencia de la tarifa social según jurisdicción (Kruskal-Wallis)
# H0: el % social por línea es igual en las tres jurisdicciones
# H1: el % social por línea difiere en al menos una jurisdicción

# % social por línea en 2018 (solo líneas con más de 100 mil viajes)
lineas_2018 = (panel[panel["FECHA"].dt.year == 2018]
               .groupby(["LINEA_ID", "JURISDICCION"])[["social", "total"]].sum().reset_index())
lineas_2018 = lineas_2018[lineas_2018["total"] > 100_000].copy()
lineas_2018["pct_social"] = lineas_2018["social"] / lineas_2018["total"] * 100

print("=== % social por línea según jurisdicción (2018) ===")
display(lineas_2018.groupby("JURISDICCION")["pct_social"].agg(["count", "median", "mean", "std"]))

grupos = [g["pct_social"] for _, g in lineas_2018.groupby("JURISDICCION")]
kw = stats.kruskal(*grupos)
epsilon2 = (kw.statistic - len(grupos) + 1) / (len(lineas_2018) - len(grupos))
print(f"\nKruskal-Wallis: H = {kw.statistic:.1f} | p-valor = {kw.pvalue:.2e} | tamaño del efecto = {epsilon2:.2f}")

# Comparación de a pares (Mann-Whitney con corrección de Bonferroni)
jurisdicciones = sorted(lineas_2018["JURISDICCION"].unique())
for i in range(len(jurisdicciones)):
    for j in range(i + 1, len(jurisdicciones)):
        a, b = jurisdicciones[i], jurisdicciones[j]
        u = stats.mannwhitneyu(lineas_2018[lineas_2018["JURISDICCION"] == a]["pct_social"],
                               lineas_2018[lineas_2018["JURISDICCION"] == b]["pct_social"])
        print(f"{a} vs {b}: p-valor ajustado = {min(1, u.pvalue * 3):.2e}")

print("\n📌 Lectura: si el p-valor es menor a 0.05 se rechaza H0 (el % social depende de la jurisdicción).")
