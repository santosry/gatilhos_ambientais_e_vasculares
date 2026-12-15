# Model card — demanda mensal de internações cerebrovasculares

**Versão do documento:** 2.0 (14/12/2026)  
**Estado:** versão atual do estudo.  
**Semente:** `20261203`  
**Diretório de referência:** `03_estudo_IA_RAS_RJ/09_machine_learning/`

## Uso pretendido

Apoiar planejamento de demanda, alocação de leitos, pactuação regional e monitoramento da RAS. Não é previsão individual de internação e não deve ser usado para decisão clínica.

## Dados

- Unidade: região de saúde × mês.
- Período: 2015–2024; **1.080 linhas** (9 regiões × 120 meses).
- Alvo: taxa de internação por 100 mil habitantes, modelada em escala logarítmica (`log_taxa = log1p(taxa_internacao)`).
- Fontes: SIH/SUS, IBGE/SIDRA e CNES.
- Treino: 2015–2021; teste: 2022–2024 (324 unidades região-mês).
- Coorte de internações: todos os códigos I60–I69 e G45/G46 da coorte descritiva (222.832 internações na coorte total 2014–2024).

## Variáveis

`regiao_saude`, `mes_sin`, `mes_cos`, `log_populacao`, `hospitais_lag1`, `taxa_lag1`, `taxa_ma3`, `taxa_lag12`, `taxa_ma12`, `pandemia`.

Todas as defasagens usam apenas meses anteriores. A lista exata está em `06_relatorios/ml_internacoes_config.json`.

## Modelos

- Naive sazonal (mesmo mês do ano anterior).
- Regressão linear.
- LightGBM regressor (`n_estimators=300`, `learning_rate=0,03`, `num_leaves=7`, `min_child_samples=30`, `subsample=0,8`, `colsample_bytree=0,8`, `reg_lambda=1,0`, semente 20261203).
- Correção de retransformação de Duan (smearing) estimada no treino: fator 1,016988811 (`06_relatorios/ml_internacoes_smearing.json`).

## Desempenho no teste (2022–2024)

Fonte: `04_tabelas/ml_internacoes_metricas.csv`.

| Modelo | N | MAE | RMSE | R² | MAPE |
|---|---:|---:|---:|---:|---:|
| LightGBM com Duan | 324 | 2,302 | 3,132 | 0,694 | 12,76% |
| Naive sazonal | 324 | 2,951 | 3,943 | 0,516 | 17,59% |
| Regressão linear | 324 | 4,298 | 5,365 | 0,103 | 25,16% |

Backtesting com origem móvel (`04_tabelas/ml_internacoes_backtesting_kic.csv`):

| Ano de teste | MAE LightGBM | MAE naive | R² LightGBM | R² naive |
|---|---:|---:|---:|---:|
| 2022 | 2,599 | 4,213 | 0,659 | 0,216 |
| 2023 | 2,076 | 2,621 | 0,744 | 0,593 |
| 2024 | 1,726 | 2,021 | 0,827 | 0,776 |

## Robustez e análises adicionais

- CNES/SIDRA não melhoraram a demanda: base MAE 2,302; base + CNES + SIDRA MAE 2,457, R² 0,649 (`04_tabelas/ml_cnes_ablacao_demanda_smearing.csv`).
- Acesso territorial: não houve ganho material (`04_tabelas/ml_acesso_demanda_metricas.csv`).
- Módulo `forecast` (séries alternativas sem a mesma correção de Duan): LightGBM MAE 2,362, R² 0,673; ensemble MAE 3,271; ARIMA MAE 3,697; ETS MAE 4,578 (`04_tabelas/ml_forecast_demanda_metricas.csv`). A tabela principal do estudo é `ml_internacoes_metricas.csv`.
- O modelo de demanda não tem critério de "modelo robusto" análogo ao modelo de óbito; a referência de desempenho é a comparação com naive sazonal e regressão linear.

## Explicabilidade

SHAP (`04_tabelas/ml_internacoes_shap_importancia.csv`), em ordem decrescente: `taxa_ma12`, `taxa_ma3`, `regiao_saude`, `mes_cos`, `taxa_lag12`, `taxa_lag1`, `mes_sin`, `log_populacao`, `hospitais_lag1`, `pandemia`.

## Limitações

- Série curta e agregada por região de saúde.
- Mudanças de cobertura, codificação e capacidade podem alterar a demanda.
- O modelo não incorpora clima, oferta de leitos ou greves.
- Não é causal e não deve ser usado para prever internação individual.
- A agregação regional não mede risco individual de internação.

## Governança

- Uso como apoio ao planejamento, com supervisão humana.
- Recalibração e monitoramento periódicos.
- Transparência, auditoria e documentação de limites.
- Sem uso para ranking punitivo.
- Dados secundários, públicos e anonimizados; Resolução CNS 510/2016 e LGPD.
- Declaração de IA: DeepSeek-V4-Flash usado para estruturação de scripts e ajustes finos de texto; não gerou dados, resultados, referências ou interpretações estatísticas.

## Proveniência e arquivos de verificação

- Configuração: `06_relatorios/ml_internacoes_config.json`.
- Métricas: `04_tabelas/ml_internacoes_metricas.csv`, `ml_internacoes_backtesting_kic.csv`, `ml_cnes_ablacao_demanda_smearing.csv`.
- Modelo treinado: `03_resultados/modelo_internacoes_lgbm.txt`.
- Previsões: `03_resultados/previsoes_internacoes_mensais.csv`.
- Manifesto SHA-256: `03_resultados/manifest_ml_sha256.csv`.
- Auditoria: `03_resultados/AUDITORIA_ML.md`.
- Script de verificação: `02_scripts/43_verificar_reprodutibilidade_kic.py`.
