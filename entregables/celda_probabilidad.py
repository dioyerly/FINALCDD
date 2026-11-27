# === Probabilidad: simple, condicional y Bayes ===
# Usa `base` (celda 2): viajes con pasaje NORMAL y ATRIBUTO SOCIAL, con ANIO, MES y JURISDICCION.
# Experimento: elegimos al azar un viaje en colectivo de 2019 (enero a octubre, el período con datos).

v19 = base[(base["ANIO"] == 2019) & (base["MES"] <= 10)]
tabla = v19.pivot_table(index="JURISDICCION", columns="TIPO_PASAJE", values="CANTIDAD", aggfunc="sum")
tabla = tabla.rename(columns={TIPO_NORMAL: "normal", TIPO_SOCIAL: "social"})
tabla["total"] = tabla["normal"] + tabla["social"]
N = tabla["total"].sum()

# 1. Probabilidad simple: P(social)
p_social = tabla["social"].sum() / N
print("=== 1. Probabilidad simple ===")
print(f"P(viaje con tarifa social) = {p_social:.3f} -> {p_social*100:.1f}%")
print(f"P(viaje con pasaje normal) = {1-p_social:.3f} -> {(1-p_social)*100:.1f}%  (complemento)")

# 2. Probabilidad condicional: P(social | jurisdicción) = P(social y J) / P(J)
print("\n=== 2. Probabilidad condicional ===")
for j in ["MUNICIPAL", "PROVINCIAL", "NACIONAL"]:
    p_j = tabla.loc[j, "total"] / N
    p_s_y_j = tabla.loc[j, "social"] / N
    print(f"P(social | {j.title():10}) = {p_s_y_j:.3f} / {p_j:.3f} = {p_s_y_j/p_j*100:.1f}%")

# 3. ¿Son independientes? Si lo fueran, P(social | J) sería igual a P(social) en las tres
print("\n=== 3. Independencia ===")
print(f"P(social) = {p_social*100:.1f}%. Como P(social | J) cambia según la jurisdicción, "
      "el tipo de pasaje y la jurisdicción NO son independientes.")

# 4. Teorema de Bayes: P(J | social) frente a P(J)
print("\n=== 4. Bayes: si el viaje es social, ¿de qué jurisdicción es? ===")
for j in ["MUNICIPAL", "PROVINCIAL", "NACIONAL"]:
    p_j = tabla.loc[j, "total"] / N
    p_s_dado_j = tabla.loc[j, "social"] / tabla.loc[j, "total"]
    p_j_dado_s = p_s_dado_j * p_j / p_social
    print(f"{j.title():10}: P(J) = {p_j*100:4.1f}%  ->  P(J | social) = {p_j_dado_s*100:4.1f}%")
