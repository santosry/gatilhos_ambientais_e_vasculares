# Rastreabilidade manuscrito × código × resultados

**Manuscrito:** “Modelos explicáveis para predição de óbito hospitalar e demanda por internações cerebrovasculares no SUS do Rio de Janeiro: calibração bayesiana, equidade e padrão espacial, 2014–2024”  
**Versão auditada:** 14/12/2026  
**Semente:** `20261203`  
**Manifesto:** `03_resultados/manifest_ml_sha256.csv`

## 1. Correspondência de valores

| Afirmação do manuscrito | Valor | Arquivo-fonte | Verificação |
|---|---:|---|---|
| Coorte descritiva | 222.832 internações; 42.426 óbitos; 222 estabelecimentos | `../01_dados/processados/coorte_glmm_2014_2024.csv` | contagem direta |
| Coorte de óbito I60–I64 | 174.227 internações; 38.130 óbitos | `01_dados/ml_mortalidade.csv.gz` | filtro `cid3` I60–I64 |
| Ajuste / calibração / teste | 97.291 / 16.874 / 60.062 | `01_dados/ml_mortalidade.csv.gz` | anos ≤2020, 2021, ≥2022 |
| Óbitos no teste | 11.823 (19,7%) | `04_tabelas/ml_mortalidade_metricas.csv` | campo `eventos`/`prevalencia` |
| AUC LightGBM + DSS | 0,631 (IC95% 0,626–0,637) | `04_tabelas/ml_comparacao_modelos.csv` | linha `lightgbm_sdh` |
| PR-AUC LightGBM + DSS | 0,285 (IC95% 0,279–0,292) | `04_tabelas/ml_comparacao_modelos.csv` | linha `lightgbm_sdh` |
| Brier LightGBM + DSS | 0,154 (IC95% 0,152–0,155) | `04_tabelas/ml_comparacao_modelos.csv` | linha `lightgbm_sdh` |
| Intercepto / inclinação | -0,429 / 0,792 (0,755–0,829) | `04_tabelas/ml_comparacao_modelos.csv` | colunas de calibração |
| XGBoost + DSS | AUC 0,632; PR-AUC 0,286 | `04_tabelas/ml_comparacao_modelos.csv` | linha `xgboost_sdh` |
| Random Forest + DSS | AUC 0,640; PR-AUC 0,289 | `04_tabelas/ml_comparacao_modelos.csv` | linha `random_forest_sdh` |
| EBM + DSS | AUC 0,606; PR-AUC 0,251 | `04_tabelas/ml_comparacao_modelos.csv` | linha `ebm_sdh` |
| LightGBM paciente / completo | AUC 0,598 / 0,626 | `04_tabelas/ml_mortalidade_metricas.csv` | linhas correspondentes |
| Validação externa ES/MG/SP | AUC 0,588 / 0,588 / 0,622 | `04_tabelas/ml_validacao_externa_multiestado.csv` | conjunto bruto, `so_paciente` |
| Recalibração externa | Brier 0,099 / 0,114 / 0,131 | `04_tabelas/ml_validacao_externa_multiestado.csv` | conjunto 2023–2024 |
| UTI / diagnósticos secundários | AUC 0,704 / 0,685 | `04_tabelas/ml_sensibilidade_clinica.csv` | sensibilidade |
| Capacidade hospitalar CNES | AUC 0,650; Brier 0,154 | `04_tabelas/ml_cnes_mortalidade_metricas_i6064.csv` | coorte I60–I64 |
| Demanda LightGBM | MAE 2,302; R² 0,694; RMSE 3,132 | `04_tabelas/ml_internacoes_metricas.csv` | linha `lgbm` |
| Demanda naive sazonal | MAE 2,951; R² 0,516 | `04_tabelas/ml_internacoes_metricas.csv` | linha `naive_sazonal` |
| Backtesting 2022/2023/2024 | MAE 2,599 / 2,076 / 1,726 | `04_tabelas/ml_internacoes_backtesting_kic.csv` | linhas `lgbm` |
| Bayes calibração | intercepto -0,560; inclinação 0,807; hospital 0,256–1,221 | `04_tabelas/ml_bayes_calibracao_fixef.csv`, `ml_bayes_calibracao_hospital.csv` | quantis 0,025/0,975 |
| BYM2 | densidade 0,100 (0,029–0,170); distância UTI 0,003 | `04_tabelas/ml_bayes_espacial_fixef.csv` | quantis 0,025/0,975 |
| Óbito em 30 dias | AUC 0,672 (0,646–0,701); Brier 0,134 | `04_tabelas/ml_30d_metricas.csv` | linha `lgbm_30d` |
| Equidade | AUC 0,592–0,672 | `04_tabelas/ml_mortalidade_equidade.csv` | grupo `variavel` |
| Raça/cor ausente | 25,4% na coorte I60–I64 | `04_tabelas/ml_missingness_raca.csv` | 30.880/174.227 |
| Imputação de raça/cor | AUC 0,620–0,623; Brier 0,155–0,156 | `04_tabelas/ml_imputacao_raca_metricas.csv` | 5 sorteios |
| Rubin | intercepto -0,520; inclinação 0,751 | `04_tabelas/ml_imputacao_raca_rubin.csv` | regras de Rubin |

## 2. Definição de robustez

Aplicada aos 7 modelos da Tabela 2 do manuscrito:

- Critério: AUC pontual ≥ 0,60 e sobreposição do IC95% da AUC com o IC95% do LightGBM + DSS (0,626–0,637).
- Robustos (5/7): regressão logística, LightGBM completo, LightGBM + DSS, XGBoost + DSS e Random Forest + DSS.
- Robustos entre variantes de ML (4/6): LightGBM completo, LightGBM + DSS, XGBoost + DSS e Random Forest + DSS.
- Robustos entre algoritmos alternativos com DSS (2/3): XGBoost e Random Forest; EBM + DSS não (AUC 0,606; IC95% 0,600–0,612).
- Nenhum modelo atinge AUC ≥ 0,70.

## 3. Itens do parecer de outra frente que não se aplicam a este manuscrito

- **MMT:** não há variável MMT no pipeline de ML; o modelo não usa INMET/ERA5.
- **IC HAC:** não há HAC no ML; intervalos são bootstrap percentil, Wald de GLM binomial e ICr95% bayesiano.
- **Tabela 2 com PR-AUC 1,286:** não ocorre; o XGBoost + DSS tem PR-AUC 0,286.
- **Tabela 1 de regiões e soma 222.832:** pertence ao manuscrito de ML descritivo; a Tabela 2 do manuscrito de ML é a tabela de desempenho dos modelos.
- **AUC 0,631 / PR-AUC 0,285 / Brier 0,154 no Resumo:** confirmados em `ml_comparacao_modelos.csv`; o modelo é LightGBM + DSS.
- **Inclinação bayesiana 0,807 vs intra-hospitalar 0,792:** a primeira é do desfecho em 30 dias na coorte completa (71.623 internações no teste); a segunda é do modelo intra-hospitalar I60–I64 (60.062 no teste). Não comparar diretamente.
- **I64 e I65–I69:** o modelo de óbito é restrito a I60–I64; I65–I69 e G45/G46 permanecem na descrição da coorte e no modelo de demanda.

## 4. Comando de verificação

```bash
cd 03_estudo_IA_RAS_RJ/09_machine_learning
python 02_scripts/43_verificar_reprodutibilidade_kic.py
```

O script verifica contagens, métricas principais, integridade do manifesto SHA-256 e presença dos arquivos canônicos.
