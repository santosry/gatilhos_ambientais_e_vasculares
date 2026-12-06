# -*- coding: utf-8 -*-
"""Reprocessa as sensibilidades CNES/SIDRA com as especificações atuais do KIC.

1. Ablação de demanda (base / +CNES / +SIDRA / +CNES+SIDRA) COM correção de
   Duan (smearing), para alinhar ao modelo principal de demanda.
2. Sensibilidade de mortalidade com capacidade hospitalar (CNES) restrita a
   I60-I64, com os mesmos hiperparâmetros e protocolo de calibração do modelo
   principal.
"""
from __future__ import annotations

import warnings
from pathlib import Path

import lightgbm as lgb
import numpy as np
import pandas as pd
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score, brier_score_loss, mean_absolute_error,
    mean_squared_error, r2_score, roc_auc_score,
)
from sklearn.model_selection import KFold

warnings.filterwarnings("ignore")

ML = Path(__file__).resolve().parent.parent
DADOS = ML / "01_dados"
CNES_DIR = ML.parent / "01_dados" / "cnes"
TAB = ML / "04_tabelas"
TAB.mkdir(exist_ok=True)
R = 20261203


def met_reg(y, p):
    return dict(
        n=int(len(y)),
        mae=float(mean_absolute_error(y, p)),
        rmse=float(np.sqrt(mean_squared_error(y, p))),
        r2=float(r2_score(y, p)),
        mape=float(100 * np.mean(np.abs((y - p) / np.clip(y, 1e-6, None)))),
    )


def ablacao_demanda_smearing():
    df = pd.read_csv(DADOS / "ml_internacoes_cnes_sidra.csv")
    df["ano_mes"] = pd.to_datetime(df["ano_mes"])
    df["regiao_saude"] = df["regiao_saude"].astype("category")
    df = df.sort_values(["regiao_saude", "ano_mes"]).reset_index(drop=True)
    base = ["regiao_saude", "mes_sin", "mes_cos", "log_populacao", "hospitais_lag1",
            "taxa_lag1", "taxa_ma3", "taxa_lag12", "taxa_ma12", "pandemia"]
    cnes = ["leitos_por_100k_lag1", "uti_por_100k_lag1", "uti_por_100leitos_lag1",
            "n_hosp_uti_lag1", "pct_hosp_uti_lag1"]
    sidra = ["pct_60mais", "pct_0_14", "pct_fem", "indice_envelhecimento",
             "alfabetizacao_2022", "log_renda_media", "log_densidade"]
    tr = df[(df.ano >= 2015) & (df.ano <= 2021)]
    te = df[(df.ano >= 2022) & (df.ano <= 2024)]
    y_tr = tr["log_taxa"].values
    params = dict(objective="regression", n_estimators=300, learning_rate=0.03,
                  num_leaves=7, min_child_samples=30, subsample=0.8,
                  colsample_bytree=0.8, reg_lambda=1.0, random_state=R,
                  n_jobs=-1, verbosity=-1)
    linhas = []
    for nome, fs in [("base", base), ("base_cnes", base + cnes),
                     ("base_sidra", base + sidra), ("base_cnes_sidra", base + cnes + sidra)]:
        m = lgb.LGBMRegressor(**params)
        m.fit(tr[fs], y_tr, categorical_feature=["regiao_saude"])
        # Correção de Duan (smearing) estimada no treino, igual ao modelo principal.
        resid = y_tr - m.predict(tr[fs])
        smearing = float(np.mean(np.exp(resid)))
        p = np.expm1(m.predict(te[fs]) + np.log(smearing))
        x = met_reg(te["taxa_internacao"].values, p)
        x["modelo"] = nome
        x["smearing"] = smearing
        linhas.append(x)
    tab = pd.DataFrame(linhas)
    tab.to_csv(TAB / "ml_cnes_ablacao_demanda_smearing.csv", index=False)
    print("=== Ablação demanda COM smearing ===")
    print(tab[["modelo", "mae", "rmse", "r2", "mape", "smearing"]].to_string(index=False))
    return tab


def logit(p):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return np.log(p / (1 - p))


def cv_brier(p, y, metodo):
    kf = KFold(5, shuffle=True, random_state=R)
    scores = []
    for tr, va in kf.split(p):
        if metodo == "platt":
            lr = LogisticRegression(max_iter=1000).fit(logit(p[tr]).reshape(-1, 1), y[tr])
            pp = lr.predict_proba(logit(p[va]).reshape(-1, 1))[:, 1]
        else:
            iso = IsotonicRegression(out_of_bounds="clip").fit(p[tr], y[tr])
            pp = iso.predict(p[va])
        scores.append(brier_score_loss(y[va], pp))
    return float(np.mean(scores))


def ajustar_calibrador(p, y):
    b_platt = cv_brier(p, y, "platt")
    b_iso = cv_brier(p, y, "isotonic")
    metodo = "platt" if b_platt <= b_iso else "isotonic"
    if metodo == "platt":
        cal = LogisticRegression(max_iter=1000).fit(logit(p).reshape(-1, 1), y)
        return metodo, lambda q: cal.predict_proba(logit(q).reshape(-1, 1))[:, 1]
    cal = IsotonicRegression(out_of_bounds="clip").fit(p, y)
    return metodo, lambda q: cal.predict(q)


def avaliar_mortalidade_cnes():
    cnes = pd.read_csv(CNES_DIR / "cnes_features_ano.csv", dtype={"CNES": str, "CODUFMUN": str})
    cnes["CNES"] = cnes["CNES"].str.strip().str.zfill(7)
    cnes = cnes.sort_values(["CNES", "ano"]).drop_duplicates(["CNES", "ano"], keep="last")
    use = ["CNES", "ano", "leitos_total", "leitos_sus", "uti_total", "uti_adulto",
           "uti_ped_neo", "leitos_compl", "uti_por_100leitos", "uti_flag",
           "hospital_nivel", "urgencia", "atend_hosp"]
    cnes = cnes[use].copy()
    df = pd.read_csv(DADOS / "ml_mortalidade.csv.gz", low_memory=False)
    df["CNES"] = df["CNES"].astype(str).str.strip().str.zfill(7)
    df = df.merge(cnes, on=["CNES", "ano"], how="left")
    for c in ["leitos_total", "leitos_sus", "uti_total", "uti_adulto", "uti_ped_neo",
              "leitos_compl", "uti_por_100leitos", "uti_flag", "hospital_nivel",
              "urgencia", "atend_hosp"]:
        df[c] = df[c].fillna(0)
    df["log_leitos_total"] = np.log1p(df["leitos_total"])
    df["log_uti_total"] = np.log1p(df["uti_total"])
    df["uti_por_100leitos"] = df["uti_por_100leitos"].clip(0, 100)
    df.to_csv(DADOS / "ml_mortalidade_cnes_i6064.csv.gz", index=False, compression="gzip")
    match = (df["leitos_total"] > 0).mean()
    print(f"=== Mortalidade CNES (I60-I64): {len(df):,} linhas; match leitos {100*match:.1f}% ===")

    cat_full = ["sexo", "raca_cor", "cid4", "car_int", "regiao_saude", "nat_jur_lab", "complex_lab"]
    for c in cat_full:
        df[c] = df[c].astype("category")
    full_sdh = ["idade_anos", "sexo", "raca_cor", "cid4", "car_int", "fluxo_inter", "pandemia",
                "regiao_saude", "nat_jur_lab", "complex_lab", "log_hospital_volume",
                "alfabetizacao_2022", "log_renda_media", "log_renda_mediana", "log_densidade"]
    cnes_feats = ["log_leitos_total", "log_uti_total", "uti_por_100leitos", "uti_flag",
                  "hospital_nivel", "urgencia", "atend_hosp"]
    fit = df[df.ano <= 2020].copy()
    cal = df[df.ano == 2021].copy()
    te = df[df.ano >= 2022].copy()
    yfit = fit["obito_hospitalar"].astype(int)
    ycal = cal["obito_hospitalar"].astype(int)
    yte = te["obito_hospitalar"].astype(int)
    print(f"Ajuste {len(fit):,} | calibração {len(cal):,} | teste {len(te):,}")
    params = dict(objective="binary", num_leaves=15, learning_rate=0.03, n_estimators=400,
                  min_child_samples=100, random_state=R, n_jobs=-1, verbosity=-1,
                  subsample=0.8, colsample_bytree=0.8, reg_lambda=1.0)
    linhas = []
    for nome, fs in [("atual", full_sdh), ("atual_cnes", full_sdh + cnes_feats)]:
        m = lgb.LGBMClassifier(**params)
        m.fit(fit[fs], yfit, categorical_feature=cat_full)
        p_cal = m.predict_proba(cal[fs])[:, 1]
        metodo, calib = ajustar_calibrador(p_cal, ycal.values)
        p = calib(m.predict_proba(te[fs])[:, 1])
        linhas.append(dict(modelo=nome, n=len(yte), eventos=int(yte.sum()),
                           auc=float(roc_auc_score(yte, p)),
                           pr_auc=float(average_precision_score(yte, p)),
                           brier=float(brier_score_loss(yte, p)), calibrador=metodo))
    tab = pd.DataFrame(linhas)
    tab.to_csv(TAB / "ml_cnes_mortalidade_metricas_i6064.csv", index=False)
    print(tab[["modelo", "n", "eventos", "auc", "pr_auc", "brier", "calibrador"]].to_string(index=False))
    return tab


if __name__ == "__main__":
    ablacao_demanda_smearing()
    avaliar_mortalidade_cnes()
