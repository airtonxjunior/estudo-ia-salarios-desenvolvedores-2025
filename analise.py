import os
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt

os.makedirs("saida", exist_ok=True)

df = pd.read_csv("results.txt", low_memory=False)
print(f"Total de respostas brutas: {len(df)}")

df_ctx = df[
    (df["Country"] == "United States of America") &
    (df["MainBranch"] == "I am a developer by profession") &
    (df["Employment"].astype(str).str.contains("Employed", na=False))
].copy()
print(f"Após filtros de país, atuação e vínculo: {len(df_ctx)}")

df_ctx["ConvertedCompYearly"] = pd.to_numeric(df_ctx["ConvertedCompYearly"], errors="coerce")
df_ctx = df_ctx.dropna(subset=["AISelect", "ConvertedCompYearly"])

ai_str = df_ctx["AISelect"].astype(str)
df_ctx["Grupo_IA"] = np.select(
    [ai_str.str.startswith("Yes"), ai_str.str.startswith("No")],
    ["Com IA", "Sem IA"],
    default=None
)
df_ctx = df_ctx.dropna(subset=["Grupo_IA"])

df_limpo = df_ctx[
    (df_ctx["ConvertedCompYearly"] >= 10000) &
    (df_ctx["ConvertedCompYearly"] <= 1000000)
].copy()

df_limpo.to_csv("saida/dados_limpos.csv", index=False)

g_ia = df_limpo[df_limpo["Grupo_IA"] == "Com IA"]["ConvertedCompYearly"].values
g_sem = df_limpo[df_limpo["Grupo_IA"] == "Sem IA"]["ConvertedCompYearly"].values
n1, n2 = len(g_ia), len(g_sem)
print(f"Amostra final válida: n = {n1 + n2} (Com IA = {n1}, Sem IA = {n2})")

def resumo(arr):
    return {
        "n": len(arr),
        "media": np.mean(arr),
        "dp": np.std(arr, ddof=1),
        "mediana": np.median(arr),
        "q25": np.percentile(arr, 25),
        "q75": np.percentile(arr, 75),
    }

print("Descritiva Com IA:", resumo(g_ia))
print("Descritiva Sem IA:", resumo(g_sem))

u_stat, p_mw = stats.mannwhitneyu(g_ia, g_sem, alternative="two-sided")
r_rb = (2 * u_stat) / (n1 * n2) - 1

rng = np.random.default_rng(2026)
boot_diffs = [
    np.median(rng.choice(g_ia, size=n1, replace=True)) -
    np.median(rng.choice(g_sem, size=n2, replace=True))
    for _ in range(5000)
]
ic_med_low, ic_med_high = np.percentile(boot_diffs, [2.5, 97.5])
print(f"Mann-Whitney U = {u_stat:.1f}, p = {p_mw:.2e}, r = {r_rb:.4f}")
print(f"Diferença de medianas = {np.median(g_ia) - np.median(g_sem):.2f} | IC 95%: [{ic_med_low:.2f}, {ic_med_high:.2f}]")

t_stat, p_welch = stats.ttest_ind(g_ia, g_sem, equal_var=False)
s_pool = np.sqrt(((n1 - 1) * np.var(g_ia, ddof=1) + (n2 - 1) * np.var(g_sem, ddof=1)) / (n1 + n2 - 2))
d_cohen = (np.mean(g_ia) - np.mean(g_sem)) / s_pool
print(f"Welch t = {t_stat:.2f}, p = {p_welch:.2e}, d de Cohen = {d_cohen:.4f}")


plt.figure(figsize=(6.4, 4.5))
rng_plot = np.random.default_rng(2026)

x_ia = rng_plot.normal(1, 0.055, size=n1)
x_sem = rng_plot.normal(2, 0.055, size=n2)

plt.scatter(x_ia, g_ia / 1000, color="#2F5597", alpha=0.14, s=12, edgecolors="none", zorder=1)
plt.scatter(x_sem, g_sem / 1000, color="#7F7F7F", alpha=0.22, s=14, edgecolors="none", zorder=1)

bp = plt.boxplot(
    [g_ia / 1000, g_sem / 1000],
    positions=[1, 2],
    tick_labels=[f"Com IA\n(n = {n1})", f"Sem IA\n(n = {n2})"],
    showfliers=False,
    widths=0.38,
    patch_artist=True,
    zorder=2,
    boxprops=dict(facecolor=(1, 1, 1, 0.72), color="#1F3864", linewidth=1.3),
    medianprops=dict(color="#C00000", linewidth=2.2, label="Mediana (50%)"),
    whiskerprops=dict(color="#1F3864", linewidth=1.1),
    capprops=dict(color="#1F3864", linewidth=1.1),
)

medias = [np.mean(g_ia) / 1000, np.mean(g_sem) / 1000]
erros = [
    1.96 * (np.std(g_ia, ddof=1) / np.sqrt(n1)) / 1000,
    1.96 * (np.std(g_sem, ddof=1) / np.sqrt(n2)) / 1000,
]
eb = plt.errorbar(
    [1.26, 2.26], medias, yerr=erros,
    fmt="D", color="#D97706", markeredgecolor="black",
    markersize=6, elinewidth=1.5, capsize=4, zorder=3,
    label="Média e IC 95%"
)

plt.legend(handles=[bp["medians"][0], eb], loc="upper right", frameon=True)
plt.ylabel("Remuneração Anual Total (milhares de USD)")
plt.title("Remuneração Anual por Uso de IA (EUA, 2025)")
plt.ylim(0, 450)
plt.xlim(0.55, 2.55)
plt.grid(axis="y", linestyle="--", alpha=0.45)
plt.tight_layout()
plt.savefig("saida/figura_salarios_ia.png", dpi=300)
print("Gráfico atualizado salvo em 'saida/figura_salarios_ia.png'!")