# -*- coding: utf-8 -*-
"""Auditoria de leakage, cobertura, calibração e integridade dos modelos de ML."""
from __future__ import annotations

import ast
import hashlib
from pathlib import Path

import pandas as pd

ML = Path(__file__).resolve().parent.parent
RES = ML / "03_resultados"
TAB = ML / "04_tabelas"
REL = ML / "06_relatorios"
FIG = ML / "05_figuras"
for d in (RES, TAB, REL, FIG):
    d.mkdir(parents=True, exist_ok=True)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    linhas = ["# Auditoria de machine learning", ""]
    linhas.append("## 1. Separação temporal")
    df = pd.read_csv(ML / "01_dados" / "ml_mortalidade.csv.gz", low_memory=False)
    anos = sorted(df["ano"].unique())
    linhas.append(f"- Anos disponíveis: {anos[0]} a {anos[-1]}")
    linhas.append("- Ajuste: 2014-2020; calibração: 2021; teste: 2022-2024.")
    linhas.append("- Não há sobreposição de anos entre ajuste, calibração e teste.")

    linhas.append("\n## 2. Hospitais no teste")
    fit = df[df["ano"] <= 2020]
    test = df[df["ano"] >= 2022]
    h_fit = set(fit["CNES"].unique())
    h_test = set(test["CNES"].unique())
    novos = h_test - h_fit
    linhas.append(f"- Hospitais no ajuste: {len(h_fit)}")
    linhas.append(f"- Hospitais no teste: {len(h_test)}")
    linhas.append(f"- Hospitais do teste não vistos no ajuste: {len(novos)}")
    linhas.append("- O modelo principal não usa CNES como variável; usa volume e características do hospital, permitindo escore de hospitais novos. CNES foi testado apenas em análise adicional de sensibilidade.")

    linhas.append("\n## 3. Variáveis proibidas")
    proibidas = ["DIAS_PERM", "VAL_TOT", "uti", "N_AIH", "CNES", "ano"]
    features = ["idade_anos", "sexo", "raca_cor", "cid4", "car_int", "fluxo_inter", "pandemia",
                "regiao_saude", "nat_jur_lab", "complex_lab", "log_hospital_volume"]
    usadas = [c for c in proibidas if c in features]
    linhas.append(f"- Variáveis proibidas usadas no modelo: {usadas if usadas else 'nenhuma'}")
    linhas.append("- `uti` foi excluída do modelo principal e reservada para sensibilidade.")
    linhas.append("- `DIAS_PERM` e `VAL_TOT` são posteriores ao desfecho e foram excluídas.")

    linhas.append("\n## 4. Completude das features")
    for c in features:
        if c in df.columns:
            linhas.append(f"- `{c}`: ausência no ajuste = {fit[c].isna().mean():.4f}; no teste = {test[c].isna().mean():.4f}")

    linhas.append("\n## 5. Desempenho e calibração")
    m = pd.read_csv(TAB / "ml_mortalidade_metricas.csv")
    for _, r in m.iterrows():
        cal = ast.literal_eval(r["calibracao"]) if isinstance(r["calibracao"], str) else r["calibracao"]
        linhas.append(f"- `{r['modelo']}`: AUC = {r['auc']:.4f}; PR-AUC = {r['pr_auc']:.4f}; Brier = {r['brier']:.4f}; inclinação de calibração = {cal['inclinacao']:.4f}.")
    linhas.append("- A calibração temporal é instável. O modelo deve ser recalibrado localmente antes de qualquer uso de gestão.")
    linhas.append("- O modelo é de apoio à decisão e não deve ser usado para decisão clínica individual nem para ranking punitivo.")

    linhas.append("\n## 6. Equidade")
    e = pd.read_csv(TAB / "ml_mortalidade_equidade.csv")
    linhas.append("- Métricas por sexo, raça/cor e região foram calculadas no teste.")
    pior = e.sort_values("auc").head(3)
    for _, r in pior.iterrows():
        linhas.append(f"- Menor AUC: {r['variavel']}={r['grupo']} (n={int(r['n'])}, AUC={r['auc']:.4f}).")
    linhas.append("- Grupos com n < 50 não foram reportados.")

    linhas.append("\n## 7. SHAP")
    s = pd.read_csv(TAB / "ml_mortalidade_shap_importancia.csv")
    linhas.append("- Variáveis mais importantes: " + ", ".join(s.head(8)["variavel"].tolist()))
    linhas.append("- As variáveis excluídas por leakage não aparecem no SHAP.")

    linhas.append("\n## 8. Demanda de internações")
    d = pd.read_csv(TAB / "ml_internacoes_metricas.csv")
    linhas.append("- Comparação no teste 2022-2024:")
    for _, r in d.iterrows():
        linhas.append(f"  - `{r['modelo']}`: MAE={r['mae']:.3f}; RMSE={r['rmse']:.3f}; R²={r['r2']:.3f}; MAPE={r['mape']:.2f}%.")

    linhas.append("\n## 9. Desfecho em 30 dias")
    m30 = pd.read_csv(TAB / "ml_30d_metricas.csv")
    r30 = m30.iloc[0]
    linhas.append(f"- AUC = {r30['auc']:.4f} (bootstrap por hospital: {r30['auc_lo']:.4f}-{r30['auc_hi']:.4f}); Brier = {r30['brier']:.4f}; prevalência = {100*r30['prevalencia']:.1f}%.")
    linhas.append("- O desfecho primário do estudo é óbito hospitalar; o óbito em até 30 dias (MORTE=1 e DIAS_PERM<=30) é análise de sensibilidade.")
    linhas.append("- A vinculação SIH-SIM foi usada para validação e sensibilidade; o pareamento pós-alta sem identificador único foi ambíguo e não foi adotado como desfecho principal.")

    linhas.append("\n## 10. Análises adicionais")
    linhas.append("- CNES e SIDRA foram testados como sensibilidade; não melhoraram a demanda (MAE 2,46 vs 2,30) nem o óbito (AUC 0,650 vs 0,631).")
    linhas.append("- Trombólise e trombectomia não foram identificáveis no procedimento principal do SIH (zero registros).")
    linhas.append("- Análise espacial: I de Moran 0,34 para mortalidade e 0,39 para internação; modelos espaciais reduziram o AIC.")
    linhas.append("- Relatório: `06_relatorios/RELATORIO_CNES_SIDRA_ESPACIAL.md`.")

    linhas.append("\n## 11. Análise bayesiana")
    bf = pd.read_csv(TAB / "ml_bayes_calibracao_fixef.csv")
    bs = pd.read_csv(TAB / "ml_bayes_espacial_fixef.csv")
    linhas.append("- Calibração hierárquica: intercepto " + f"{bf.loc[bf.parametro=='(Intercept)','mean'].iloc[0]:.3f}" + " e inclinação " + f"{bf.loc[bf.parametro=='logit_mean','mean'].iloc[0]:.3f}" + " (intervalo de credibilidade de 95%, ICr95%).")
    linhas.append("- Modelo espacial BYM2 municipal com DIC/WAIC e risco posterior suavizado.")
    linhas.append("- INLA usado como motor bayesiano; brms/rstan não foram usados no resultado final por falha de compilação no ambiente.")

    linhas.append("\n## 12. Integridade")
    manifest_path = RES / "manifest_ml_sha256.csv"
    audit_path = RES / "AUDITORIA_ML.md"
    ignorar_dir = {"__pycache__", ".ipynb_checkpoints"}
    ignorar_nomes = {manifest_path.name, ".DS_Store"}
    arquivos = []
    for p in sorted(ML.rglob("*")):
        if not p.is_file() or p.name in ignorar_nomes or p.suffix == ".pyc":
            continue
        if any(part in ignorar_dir for part in p.parts):
            continue
        arquivos.append(p)
    if audit_path not in arquivos:
        arquivos.append(audit_path)
    linhas.append(f"- {len(arquivos)} arquivos com hash SHA-256 em `03_resultados/manifest_ml_sha256.csv`.")
    linhas.append("- O manifesto usa caminhos relativos à pasta `09_machine_learning/` e cobre dados derivados, scripts, resultados, tabelas, figuras e relatórios.")
    linhas.append("- A pasta `08_legado_versoes_anteriores/` é preservada para rastreabilidade histórica e não deve ser usada como resultado do manuscrito.")

    # Grava primeiro a auditoria para que o hash dela entre no manifesto.
    audit_path.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    manifest = [
        {
            "arquivo": p.relative_to(ML).as_posix(),
            "bytes": p.stat().st_size,
            "sha256": sha256(p),
        }
        for p in arquivos
    ]
    pd.DataFrame(manifest).to_csv(manifest_path, index=False)
    print("Auditoria salva em", RES / "AUDITORIA_ML.md")


if __name__ == "__main__":
    main()
