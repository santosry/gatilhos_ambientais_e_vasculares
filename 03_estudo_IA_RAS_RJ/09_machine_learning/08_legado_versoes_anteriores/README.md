# Arquivos legados — versões anteriores da análise

Esta pasta preserva, apenas para rastreabilidade histórica, arquivos gerados com a coorte antiga de 71.623 internações no teste (todos os códigos CID-10) ou com configurações anteriores do pipeline.

**Não usar como fonte de resultados do manuscrito atual.** Os arquivos canônicos estão em:

- `04_tabelas/ml_mortalidade_metricas.csv`
- `04_tabelas/ml_comparacao_modelos.csv`
- `04_tabelas/ml_validacao_externa_multiestado.csv`
- `04_tabelas/ml_internacoes_metricas.csv`
- `04_tabelas/ml_cnes_mortalidade_metricas_i6064.csv`
- `04_tabelas/ml_cnes_ablacao_demanda_smearing.csv`
- `03_resultados/manifest_ml_sha256.csv`

## Arquivos legados

- `03_resultados/log_mortalidade.txt`: log da coorte antiga (130.930/20.279/71.623).
- `03_resultados/log_validacao_externa_multiestado.txt`: validação externa com todos os códigos (18.631/104.259/178.700).
- `03_resultados/log_externo_es.txt`, `log_externo_mg.txt`, `log_externo_sp.txt`: logs antigos.
- `03_resultados/log_robustez_revisao.txt`: inclinação de calibração calculada por método antigo.
- `03_resultados/previsoes_mortalidade_cnes.csv`: previsões da coorte antiga.
- `04_tabelas/ml_cnes_mortalidade_metricas.csv`: métricas CNES da coorte antiga; substituído por `ml_cnes_mortalidade_metricas_i6064.csv`.
- `04_tabelas/ml_cnes_ablacao_demanda.csv`: ablação sem correção de Duan; substituído por `ml_cnes_ablacao_demanda_smearing.csv`.
- `04_tabelas/ml_cnes_equidade.csv`, `ml_cnes_dca.csv`: análises da coorte antiga.
- `04_tabelas/ml_cnes_demanda_*.csv`, `ml_cnes_mortalidade_shap.csv`, `ml_cnes_calibracao_atual*.csv`: saídas antigas de CNES/SIDRA.
- `04_tabelas/ml_validacao_externa.csv`: validação externa com todos os códigos; substituída por `ml_validacao_externa_multiestado.csv`.
- `05_figuras/fig_ml_mortalidade_desempenho_pt.png`, `fig_ml_comparacao_modelos.png`, `fig_ml_validacao_externa_roc_calibracao.png`, `fig_ml_recalibracao_protocolo.png`, `fig_ml_calibracao_rolante.png`, `fig_ml_economia_custo_efetividade.png`: figuras da versão anterior.
- `07_literatura_externa/fig_benchmark_auc.png`: figura de benchmark anterior (AUC antiga de 0,678/0,628).
