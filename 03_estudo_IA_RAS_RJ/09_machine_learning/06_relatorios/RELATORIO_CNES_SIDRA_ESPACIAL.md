# Análises adicionais: CNES, SIDRA, SIGTAP e estrutura espacial

**Versão:** 2.0 (14/12/2026)  
**Estado:** valores atualizados para a coorte analítica I60–I64 (60.062 internações no teste).  
**Semente:** `20261203`

## 1. Objetivo

Testar se capacidade hospitalar (CNES), estrutura etária e indicadores municipais (SIDRA) e dependência espacial (`geobr`, `spdep`, `spatialreg`) melhoram a predição de demanda e de óbito por doenças cerebrovasculares no Rio de Janeiro, 2014–2024.

## 2. Dados e métodos

- CNES: snapshots anuais de dezembro de 2014 a 2024; leitos totais, leitos SUS, UTI adulto, pediátrica e neonatal, leitos complementares e estabelecimentos com UTI.
- SIDRA: Censo 2022, tabela 9606; população por idade e sexo; indicadores municipais de alfabetização, renda e densidade.
- SIGTAP/SIH: busca de trombólise (0303040300), trombectomia mecânica (0403070171) e tratamento geral de AVC (0303040149) no procedimento principal.
- Espacial: malha municipal de 2022 (`geobr`), vizinhança queen (`spdep`), I de Moran global, LISA e modelos de defasagem/erro espacial (`spatialreg`).
- Avaliação: bootstrap agrupado por hospital, curva de decisão, calibração e métricas por sexo, raça/cor e região.

## 3. Capacidade hospitalar e demanda

Ablação de demanda com correção de Duan (`04_tabelas/ml_cnes_ablacao_demanda_smearing.csv`):

| Modelo | MAE | RMSE | R² | MAPE |
|---|---:|---:|---:|---:|
| Base | 2,302 | 3,132 | 0,694 | 12,76% |
| Base + CNES | 2,363 | 3,266 | 0,668 | 12,96% |
| Base + SIDRA | 2,458 | 3,287 | 0,663 | 13,66% |
| Base + CNES + SIDRA | 2,457 | 3,359 | 0,649 | 13,35% |

Não houve ganho. O modelo base permaneceu o melhor; capacidade hospitalar e estrutura etária são absorvidas pelos efeitos de região e pelas defasagens temporais.

## 4. Mortalidade e capacidade hospitalar

Teste 2022–2024, coorte I60–I64: 60.062 internações e 11.823 óbitos (`04_tabelas/ml_cnes_mortalidade_metricas_i6064.csv`):

| Modelo | N | Eventos | AUC | PR-AUC | Brier | Calibrador |
|---|---:|---:|---:|---:|---:|---|
| Atual | 60.062 | 11.823 | 0,631 | 0,285 | 0,154 | isotônica |
| Atual + CNES | 60.062 | 11.823 | 0,650 | 0,298 | 0,154 | isotônica |

Houve ganho de discriminação sem ganho de calibração. A capacidade hospitalar foi mantida apenas como sensibilidade por ser atributo estrutural da oferta.

## 5. Reperfusão

`04_tabelas/ml_sigtap_reperfusao.csv`:

| Procedimento | Código SIGTAP | N | % |
|---|---|---:|---:|
| Trombólise | 0303040300 | 0 | 0,00 |
| Trombectomia mecânica | 0403070171 | 0 | 0,00 |
| Tratamento geral de AVC | 0303040149 | 166.816 | 74,86% |

O SIH não permitiu medir reperfusão pelo procedimento principal. Isso é limitação de mensuração, não evidência de ausência de procedimentos.

## 6. Estrutura espacial

I de Moran global (`04_tabelas/ml_espacial_moran.csv`):

| Variável | I de Moran | p |
|---|---:|---:|
| Taxa de internação | 0,387 | <0,001 |
| Taxa de mortalidade | 0,338 | <0,001 |
| Letalidade hospitalar | 0,506 | <0,001 |
| Leitos totais por 100 mil | 0,163 | 0,005 |
| Leitos de UTI por 100 mil | -0,087 | 0,858 |

Modelos espaciais (`04_tabelas/ml_espacial_modelos.csv`):

| Desfecho | Modelo | AIC | Rho/Lambda |
|---|---|---:|---:|
| Mortalidade | OLS | 78,0 | — |
| Mortalidade | Defasagem espacial | 69,0 | 0,416 |
| Mortalidade | Erro espacial | 67,9 | 0,460 |
| Internação | OLS | 116,5 | — |
| Internação | Defasagem espacial | 110,3 | 0,347 |
| Internação | Erro espacial | 114,3 | 0,310 |

Após incorporar dependência espacial, as covariáveis de capacidade e SIDRA não permaneceram associadas aos desfechos. LISA da mortalidade é exploratório (`04_tabelas/ml_espacial_lisa.csv`).

## 7. Desfecho em 30 dias e vinculação SIH–SIM

`04_tabelas/ml_linkage_sih_sim_validacao.csv`:

| Indicador | N |
|---|---:|
| Internações | 222.832 |
| Óbitos hospitalares | 42.426 |
| Óbitos hospitalares em até 30 dias | 39.837 |
| Óbitos hospitalares vinculados ao SIM | 35.372 (83,4%) |
| Óbitos pós-alta conservadores | 6.736 |
| Óbitos em 30 dias na sensibilidade SIH–SIM | 48.391 |
| Pares ambíguos | 16.537 |

Modelo de 30 dias (`04_tabelas/ml_30d_metricas.csv`): N=71.623, eventos=12.144, prevalência 17,0%, AUC 0,672 (IC95% 0,646–0,701), PR-AUC 0,292, Brier 0,134, calibrador isotônico. O desfecho primário do estudo permanece óbito hospitalar; o óbito em 30 dias é sensibilidade.

## 8. Decisão, equidade e análises complementares

- Curva de decisão do modelo principal: `04_tabelas/ml_dca.csv`; benefício líquido positivo em limiares baixos e sem consistência acima de cerca de 0,37.
- Equidade na coorte primária I60–I64: `04_tabelas/ml_mortalidade_equidade.csv`; AUC por sexo 0,623 (M) e 0,639 (F); por cor/raça 0,614 (parda) a 0,657 (branca); por região 0,592 a 0,672.
- Acesso territorial: `04_tabelas/ml_acesso_demanda_metricas.csv` e `ml_acesso_mortalidade_metricas.csv`; ganho praticamente nulo.
- `forecast`: `04_tabelas/ml_forecast_demanda_metricas.csv`.
- GAM e painel: `04_tabelas/ml_gam_demanda_metricas.csv`, `ml_gam_mortalidade_metricas.csv`, `ml_fixest_painel_coef.csv`.
- Conformal: `04_tabelas/ml_conformal_demanda.csv`, `ml_conformal_mortalidade.csv`.
- Bayesiano: `04_tabelas/ml_bayes_calibracao_fixef.csv`, `ml_bayes_espacial_fixef.csv`, `ml_bayes_calibracao_hospital.csv`.

## 9. Limitações

- Snapshots de dezembro, não média anual.
- Autorreferência e qualidade de preenchimento do CNES.
- Análise ecológica municipal; sem ajuste por gravidade individual.
- Municípios pequenos geram taxas instáveis; LISA é exploratório.
- O modelo de óbito é prova de conceito, não instrumento de decisão clínica individual.

## 10. Arquivos gerados

- `04_tabelas/ml_cnes_ablacao_demanda_smearing.csv`
- `04_tabelas/ml_cnes_mortalidade_metricas_i6064.csv`
- `04_tabelas/ml_cnes_demanda_metricas.csv`
- `04_tabelas/ml_cnes_demanda_anuais.csv`
- `04_tabelas/ml_cnes_demanda_shap.csv`
- `04_tabelas/ml_cnes_mortalidade_shap.csv`
- `04_tabelas/ml_cnes_dca.csv`
- `04_tabelas/ml_cnes_equidade.csv`
- `04_tabelas/ml_sigtap_reperfusao.csv`
- `04_tabelas/ml_espacial_moran.csv`
- `04_tabelas/ml_espacial_lisa.csv`
- `04_tabelas/ml_espacial_modelos.csv`
- `04_tabelas/ml_espacial_coef_log_mortalidade.csv`
- `04_tabelas/ml_espacial_coef_log_internacao.csv`
- `05_figuras/suplementares/fig_ml_lisa_mortalidade.png`
