# Hipótesis 1: aumento de abril de 2016 (Wilcoxon pareado por línea)
# H0: la variación interanual de los viajes normales no cambia entre los meses previos y posteriores al aumento
# H1: la variación interanual de los viajes normales sí cambia

pv = panel.pivot(index="LINEA_ID", columns="FECHA", values="normal")

# Variación interanual de cada línea en 2016 (contra el mismo mes de 2015)
yoy_2016 = pd.DataFrame({m: (pv[pd.Timestamp(2016, m, 1)] / pv[pd.Timestamp(2015, m, 1)] - 1) * 100
                         for m in range(1, 7)})
yoy_2016 = yoy_2016.replace([np.inf, -np.inf], np.nan)

def test_antes_despues(meses_antes, meses_despues):
    comp = pd.DataFrame({"antes": yoy_2016[meses_antes].mean(axis=1),
                         "despues": yoy_2016[meses_despues].mean(axis=1)}).dropna()
    # Descartamos líneas con base casi nula en 2015 (variaciones de más de 200%)
    comp = comp[(comp["antes"].abs() < 200) & (comp["despues"].abs() < 200)]
    dif = comp["despues"] - comp["antes"]
    res = stats.wilcoxon(comp["antes"], comp["despues"])
    print(f"Líneas analizadas: {len(comp)}")
    print(f"Variación interanual mediana: antes {comp['antes'].median():+.1f}% | después {comp['despues'].median():+.1f}%")
    print(f"Líneas que empeoraron: {(dif < 0).mean() * 100:.1f}%")
    print(f"Wilcoxon: p-valor = {res.pvalue:.2e}")

print("=== Principal: Ene-Mar vs Abr-Jun 2016 ===")
test_antes_despues([1, 2, 3], [4, 5, 6])

# Control por Semana Santa: repetimos la prueba sin abril
print("\n=== Control: Ene-Mar vs May-Jun 2016 (sin abril) ===")
test_antes_despues([1, 2, 3], [5, 6])

print("\n📌 Lectura: si el p-valor es menor a 0.05 se rechaza H0 (la variación interanual cambió después del aumento).")
