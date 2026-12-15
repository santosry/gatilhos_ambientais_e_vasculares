# Machine learning — Frente 03 (versão atual)

Esta pasta concentra as análises de aprendizado de máquina da Frente 03. O objetivo é apoiar gestão pública da Rede de Atenção à Saúde (RAS), planejamento regional e auditoria de serviços, sem substituir julgamento clínico ou decisão individual.

**Versão de referência:** 2.0 (14/12/2026)  
**Semente:** `20261203`  
**Coorte descritiva:** 222.832 internações, 42.426 óbitos, 222 estabelecimentos, nove regiões de saúde, 2014–2024.  
**Coorte analítica de óbito:** I60–I64, 174.227 internações, 38.130 óbitos, 215 estabelecimentos; teste 2022–2024 com 60.062 internações e 11.823 óbitos.

> **Estado documental:** os arquivos canônicos são os listados neste README e no manifesto `03_resultados/manifest_ml_sha256.csv`. Arquivos de versões anteriores foram movidos para `08_legado_versoes_anteriores/` e não devem ser usados como resultado do manuscrito.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `01_dados/` | Bases derivadas de ML, dicionário e coortes externas |
| `02_scripts/` | Pipeline de preparação, treino, auditoria e figuras |
| `03_resultados/` | Modelos, previsões, logs, auditoria e manifesto |
| `04_tabelas/` | Tabelas de desempenho, calibração, equidade, sensibilidade e SHAP |
| `05_figuras/` | Figuras em paleta viridis |
| `06_relatorios/` | Model cards, relatório, configuração e rastreabilidade |
| `07_literatura_externa/` | Comparação com 12 estudos e figura de benchmark |
| `08_legado_versoes_anteriores/` | Arquivos históricos da coorte antiga; não usar |

## Resultados canônicos

### Modelo de óbito hospitalar (I60–I64)

- Ajuste: 2014–2020 (97.291 internações; 22.257 óbitos).
- Calibração: 2021 (16.874; 4.050 óbitos).
- Teste: 2022–2024 (60.062; 11.823 óbitos; prevalência 19,7%).
- Validação cruzada: `GroupKFold(5)` agrupada por CNES.
- Modelo principal: LightGBM + DSS; AUC 0,631 (IC95% 0,626–0,637), PR-AUC 0,285 (0,279–0,292), Brier 0,154 (0,152–0,155), intercepto -0,429 (IC95% -0,476 a -0,382), inclinação 0,792 (0,755–0,829).
- Comparação: regressão logística AUC 0,623; XGBoost + DSS 0,632; Random Forest + DSS 0,640; EBM + DSS 0,606; LightGBM paciente 0,598; LightGBM completo 0,626.
- Tabelas: `04_tabelas/ml_mortalidade_metricas.csv`, `04_tabelas/ml_comparacao_modelos.csv`.
- Validação externa I60–I64: ES AUC 0,588/Brier 0,123; MG 0,588/0,128; SP 0,622/0,138 (`04_tabelas/ml_validacao_externa_multiestado.csv`).
- UTI: AUC 0,704; diagnósticos secundários: AUC 0,685 (sensibilidade pós-admissão).
- Capacidade hospitalar CNES: AUC 0,650 vs 0,631; Brier 0,154 em ambos (`ml_cnes_mortalidade_metricas_i6064.csv`).
- Raça/cor ausente na coorte I60–I64: 25,4%; imputação múltipla exploratória com 5 sorteios: AUC 0,620–0,623 e Brier 0,155–0,156.

### Definição operacional de robustez

Modelo robusto = AUC pontual ≥ 0,60 e sobreposição do IC95% da AUC com o IC95% do modelo principal (LightGBM + DSS, 0,626–0,637).

- 5 de 7 modelos gerais: regressão logística, LightGBM completo, LightGBM + DSS, XGBoost + DSS e Random Forest + DSS.
- 4 de 6 variantes de ML.
- 2 de 3 algoritmos alternativos com DSS: XGBoost e Random Forest; EBM + DSS não.

### Modelo de demanda de internações

- Unidade: região de saúde × mês; 1.080 linhas; treino 2015–2021; teste 2022–2024 (324 unidades).
- Alvo: taxa por 100 mil habitantes em escala logarítmica, com correção de Duan (smearing 1,016988811).
- LightGBM: MAE 2,302; RMSE 3,132; R² 0,694; MAPE 12,76%.
- Naive sazonal: MAE 2,951; RMSE 3,943; R² 0,516; MAPE 17,59%.
- Regressão linear: MAE 4,298; RMSE 5,365; R² 0,103; MAPE 25,16%.
- Tabela canônica: `04_tabelas/ml_internacoes_metricas.csv`.

### Análise bayesiana

- Calibração hierárquica (desfecho em 30 dias, coorte completa, 71.623 internações no teste): intercepto -0,560 (ICr95% -0,683 a -0,437); inclinação 0,807 (0,743–0,870); inclinações por hospital 0,256–1,221 (`04_tabelas/ml_bayes_calibracao_fixef.csv`, `ml_bayes_calibracao_hospital.csv`).
- BYM2 espacial: densidade 0,100 (ICr95% 0,029–0,170); distância à UTI 0,003 (-0,002 a 0,009) (`04_tabelas/ml_bayes_espacial_fixef.csv`).
- O desfecho em 30 dias teve AUC 0,672 (IC95% 0,646–0,701) e Brier 0,134 (`04_tabelas/ml_30d_metricas.csv`).

## Scripts principais

Executar a partir de `03_estudo_IA_RAS_RJ/09_machine_learning/`:

```bash
python 02_scripts/01_preparar_dados_ml.py
python 02_scripts/02_treinar_mortalidade.py
python 02_scripts/03_treinar_internacoes.py
python 02_scripts/04_auditoria_ml.py
python 02_scripts/05_testes_robustez.py
python 02_scripts/08b_validacao_externa_multiestado.py
python 02_scripts/09_recalibracao_protocolo.py
python 02_scripts/10_avaliacao_economica.py
python 02_scripts/14_sensibilidade_coorte_kic.py
python 02_scripts/15_backtesting_demanda_kic.py
python 02_scripts/16_diagnostico_calibracao_kic.py
python 02_scripts/19_modelo_30d.py
python 02_scripts/41_reprocessar_sensibilidades_kic.py
python 02_scripts/43_verificar_reprodutibilidade_kic.py
```

Scripts R auxiliares:

```bash
Rscript 02_scripts/36_forecast_demanda.R
Rscript 02_scripts/38_avaliacao_pacotes.R
Rscript 02_scripts/39_validacao_pointblank.R
Rscript 02_scripts/40_bayes_calibracao_inla.R
Rscript ../02_scripts/41_bayes_espacial_inla.R
Rscript ../02_scripts/42_figura_bayes_painel.R
```

## Regras de integridade

- Não usar `DIAS_PERM`, `VAL_TOT` ou `uti` no modelo principal.
- Não usar CNES como feature do modelo principal; a capacidade hospitalar foi avaliada apenas em sensibilidade.
- Não usar o ano como feature no modelo de mortalidade.
- Usar apenas defasagens anteriores no modelo de demanda.
- Não usar o teste para calibrar ou escolher hiperparâmetros.
- Tratar `raca_cor` ausente com indicador `raca_ausente` e análise de imputação; `Sem informacao` não é um grupo populacional.
- Reportar calibração, equidade e limitações.
- Não usar o modelo para decisão clínica individual ou ranking punitivo.

## Discrepâncias texto-código resolvidas

- **MMT:** não se aplica a este manuscrito; não há variável meteorológica no pipeline de ML.
- **IC HAC:** não se aplica; intervalos do ML são bootstrap percentil e Wald de GLM; intervalos bayesianos são ICr95%.
- **Modelos robustos:** 3/6/2 interpretados como 5 de 7 modelos gerais, 4 de 6 variantes de ML e 2 de 3 algoritmos alternativos (XGBoost e Random Forest); ver definição acima.
- **I60–I64:** restrição do modelo de óbito declarada; I65–I69 e G45/G46 ficam na descrição e no modelo de demanda.
- **Tabela 2 do manuscrito:** PR-AUC do XGBoost + DSS é 0,286 (não 1,286).

## Proveniência

- Semente: `20261203`.
- Versões: `06_relatorios/*_config.json` e `requirements.txt`.
- Hashes: `03_resultados/manifest_ml_sha256.csv` (caminhos relativos e cobertura de todos os arquivos da pasta, exceto cache).
- Auditoria: `03_resultados/AUDITORIA_ML.md`.
- Model cards: `06_relatorios/MODEL_CARD_MORTALIDADE.md`, `MODEL_CARD_INTERNACOES.md`.
- Relatório atual: `06_relatorios/RELATORIO_ML.md`.
- Relatório CNES/SIDRA/espacial: `06_relatorios/RELATORIO_CNES_SIDRA_ESPACIAL.md`.
- Rastreabilidade manuscrito-código: `06_relatorios/RASTREABILIDADE_MANUSCRITO.md`.
- Checklist de avaliação do repositório: `06_relatorios/CHECKLIST_AVALIACAO_REPOSITORIO.md`.
- Verificação automática: `02_scripts/43_verificar_reprodutibilidade_kic.py`.
