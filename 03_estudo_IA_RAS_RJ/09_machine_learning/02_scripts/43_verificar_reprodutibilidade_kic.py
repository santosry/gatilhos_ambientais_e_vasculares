# -*- coding: utf-8 -*-
"""Verificação automática da consistência entre manuscrito, código e resultados.

Executar a partir de 03_estudo_IA_RAS_RJ/09_machine_learning:
    python 02_scripts/43_verificar_reprodutibilidade_kic.py
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd

ML = Path(__file__).resolve().parent.parent
DADOS = ML / "01_dados"
TAB = ML / "04_tabelas"
RES = ML / "03_resultados"
REL = ML / "06_relatorios"

erros: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        erros.append(msg)


def approx(a: float, b: float, tol: float = 0.001) -> bool:
    return abs(float(a) - float(b)) <= tol


def main() -> None:
    # 1. Coortes
    mort = pd.read_csv(DADOS / "ml_mortalidade.csv.gz", usecols=["CNES", "ano", "obito_hospitalar", "cid3"])
    check(len(mort) == 174227, f"Coorte I60-I64: esperado 174227, encontrado {len(mort)}")
    check(int(mort["obito_hospitalar"].sum()) == 38130, "Óbitos I60-I64 esperados: 38130")
    check(set(mort["cid3"].unique()) == {"I60", "I61", "I62", "I63", "I64"}, "CID3 da coorte de óbito diferente de I60-I64")
    fit = mort[mort.ano <= 2020]
    cal = mort[mort.ano == 2021]
    test = mort[mort.ano >= 2022]
    check((len(fit), int(fit.obito_hospitalar.sum())) == (97291, 22257), "Ajuste esperado: 97291/22257")
    check((len(cal), int(cal.obito_hospitalar.sum())) == (16874, 4050), "Calibração esperada: 16874/4050")
    check((len(test), int(test.obito_hospitalar.sum())) == (60062, 11823), "Teste esperado: 60062/11823")
    check(mort.CNES.nunique() == 215, f"CNES na coorte I60-I64: esperado 215, encontrado {mort.CNES.nunique()}")

    dem = pd.read_csv(DADOS / "ml_internacoes_mensais.csv")
    check(len(dem) == 1080, f"Painel de demanda: esperado 1080 linhas, encontrado {len(dem)}")

    # 2. Configurações
    cfg_m = json.loads((REL / "ml_mortalidade_config.json").read_text(encoding="utf-8"))
    cfg_d = json.loads((REL / "ml_internacoes_config.json").read_text(encoding="utf-8"))
    check(cfg_m.get("random_state") == 20261203, "Semente do modelo de óbito diferente de 20261203")
    check(cfg_d.get("random_state") == 20261203, "Semente da demanda diferente de 20261203")
    check("cid4" in cfg_m.get("features_paciente", []), "Modelo de óbito deve usar cid4")
    check("subtipo" not in cfg_m.get("features_paciente", []), "Modelo de óbito não deve listar subtipo como feature")
    check("taxa_lag12" in cfg_d.get("features", []) and "taxa_ma12" in cfg_d.get("features", []),
          "Features de demanda devem incluir taxa_lag12 e taxa_ma12")

    # 3. Métricas do modelo de óbito
    mm = pd.read_csv(TAB / "ml_mortalidade_metricas.csv").set_index("modelo")
    esperado = {
        "logistica": 0.623220,
        "lgbm_paciente_calibrado": 0.597779,
        "lgbm_completo_calibrado": 0.625735,
        "lgbm_completo_sdh_calibrado": 0.631468,
    }
    for mod, auc in esperado.items():
        check(mod in mm.index and approx(mm.loc[mod, "auc"], auc), f"AUC de {mod} divergente")

    comp = pd.read_csv(TAB / "ml_comparacao_modelos.csv").set_index("modelo")
    check(approx(comp.loc["lightgbm_sdh", "auc"], 0.631468), "AUC LightGBM + DSS divergente")
    check(approx(comp.loc["lightgbm_sdh", "pr_auc"], 0.285402), "PR-AUC LightGBM + DSS divergente")
    check(approx(comp.loc["lightgbm_sdh", "brier"], 0.153788), "Brier LightGBM + DSS divergente")
    check(approx(comp.loc["lightgbm_sdh", "intercepto"], -0.428975), "Intercepto LightGBM + DSS divergente")
    check(approx(comp.loc["lightgbm_sdh", "inclinacao"], 0.791954), "Inclinação LightGBM + DSS divergente")
    check(approx(comp.loc["xgboost_sdh", "pr_auc"], 0.285786), "PR-AUC XGBoost + DSS divergente")
    check(approx(comp.loc["random_forest_sdh", "auc"], 0.639643), "AUC Random Forest + DSS divergente")
    check(approx(comp.loc["ebm_sdh", "auc"], 0.605631), "AUC EBM + DSS divergente")
    check(bool((comp["pr_auc"].between(0, 1)).all()), "PR-AUC fora do intervalo [0,1]")

    # 4. Demanda
    md = pd.read_csv(TAB / "ml_internacoes_metricas.csv").set_index("modelo")
    check(approx(md.loc["lgbm", "mae"], 2.302289), "MAE da demanda divergente")
    check(approx(md.loc["lgbm", "r2"], 0.694463), "R² da demanda divergente")
    check(approx(md.loc["naive_sazonal", "mae"], 2.951379), "MAE do naive divergente")
    check(approx(md.loc["naive_sazonal", "r2"], 0.515661), "R² do naive divergente")

    # 5. Validação externa
    ext = pd.read_csv(TAB / "ml_validacao_externa_multiestado.csv")
    for estado, auc, brier in [("ES", 0.588154, 0.122540), ("MG", 0.588325, 0.127907), ("SP", 0.622099, 0.137682)]:
        r = ext[(ext.modelo == "so_paciente") & (ext.estado == estado) & (ext.conjunto == "2022-2024 bruto")]
        check(len(r) == 1, f"Validação externa: linha ausente para {estado}")
        if len(r) == 1:
            check(approx(r.iloc[0]["auc"], auc, 0.0015), f"AUC externa divergente em {estado}")
            check(approx(r.iloc[0]["brier"], brier, 0.0015), f"Brier externo divergente em {estado}")

    # 6. Equidade, 30 dias e bayesiano
    eq = pd.read_csv(TAB / "ml_mortalidade_equidade.csv")
    check(len(eq) == 16, f"Equidade: esperado 16 linhas, encontrado {len(eq)}")
    check(approx(eq.auc.min(), 0.592263) and approx(eq.auc.max(), 0.671962), "Amplitude de AUC de equidade divergente")
    m30 = pd.read_csv(TAB / "ml_30d_metricas.csv").iloc[0]
    check(approx(m30["auc"], 0.672374), "AUC de 30 dias divergente")
    check(approx(m30["brier"], 0.133992), "Brier de 30 dias divergente")
    bf = pd.read_csv(TAB / "ml_bayes_calibracao_fixef.csv").set_index("parametro")
    check(approx(bf.loc["(Intercept)", "mean"], -0.559994), "Intercepto bayesiano divergente")
    check(approx(bf.loc["logit_mean", "mean"], 0.806696), "Inclinação bayesiana divergente")
    bs = pd.read_csv(TAB / "ml_bayes_espacial_fixef.csv").set_index("parametro")
    check(approx(bs.loc["log_dens", "mean"], 0.099705), "Coeficiente de densidade BYM2 divergente")

    # 7. Manifesto SHA-256
    man_path = RES / "manifest_ml_sha256.csv"
    check(man_path.exists(), "Manifesto SHA-256 ausente")
    if man_path.exists():
        man = pd.read_csv(man_path)
        check(len(man) >= 100, f"Manifesto com poucos arquivos: {len(man)}")
        for _, row in man.iterrows():
            rel = str(row["arquivo"])
            check(not (":" in rel or "\\" in rel), f"Caminho não relativo/portátil no manifesto: {rel}")
            p = ML / rel
            if not p.exists():
                erros.append(f"Arquivo do manifesto ausente: {rel}")
                continue
            h = hashlib.sha256(p.read_bytes()).hexdigest()
            if h != row["sha256"]:
                erros.append(f"Hash divergente: {rel}")
        # arquivos canônicos presentes no manifesto
        for canon in [
            "01_dados/ml_mortalidade.csv.gz",
            "01_dados/ml_internacoes_mensais.csv",
            "03_resultados/previsoes_30d.csv",
            "03_resultados/previsoes_teste_mortalidade.csv",
            "04_tabelas/ml_mortalidade_metricas.csv",
            "04_tabelas/ml_comparacao_modelos.csv",
            "04_tabelas/ml_validacao_externa_multiestado.csv",
            "04_tabelas/ml_internacoes_metricas.csv",
            "06_relatorios/MODEL_CARD_MORTALIDADE.md",
            "06_relatorios/MODEL_CARD_INTERNACOES.md",
            "06_relatorios/RELATORIO_ML.md",
            "06_relatorios/RASTREABILIDADE_MANUSCRITO.md",
        ]:
            check(canon in set(man["arquivo"].astype(str)), f"Arquivo canônico fora do manifesto: {canon}")

    if erros:
        print("FALHOU:")
        for e in erros:
            print(" -", e)
        raise SystemExit(1)
    print(f"OK: {len(man)} arquivos no manifesto, métricas e coortes conferem com o manuscrito.")


if __name__ == "__main__":
    main()
