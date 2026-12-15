# Checklist de avaliação do repositório — manuscrito IV KIC 2027

**Versão:** 14/12/2026  
**Escopo:** pasta `03_estudo_IA_RAS_RJ/09_machine_learning/`  
**Observação:** as pastas editoriais dos artigos (`IV_KIC_Saude_Brasil_2027/` e `Revista Brasileira de Epidemiologia/`) são mantidas fora do versionamento por decisão do projeto. Este checklist cobre os arquivos de código, dados derivados, resultados, relatórios e manifesto usados pelo manuscrito de ML.

## 1. Consistência texto-código

| Item | Situação | Evidência |
|---|---|---|
| Coorte de óbito restrita a I60–I64 | Atendido | `01_dados/ml_mortalidade.csv.gz` (174.227 linhas; 38.130 óbitos) |
| Coorte descritiva completa | Atendido | 222.832 internações; 42.426 óbitos; 222 CNES |
| Separação temporal | Atendido | ajuste 2014–2020; calibração 2021; teste 2022–2024 |
| Sem vazamento pós-desfecho | Atendido | `DIAS_PERM`, `VAL_TOT`, `uti` e `n_diag_sec` fora do modelo principal |
| Sem CNES como feature | Atendido | CNES apenas em sensibilidade; modelo usa `log_hospital_volume` |
| Métricas do modelo principal | Atendido | AUC 0,631 (0,626–0,637); PR-AUC 0,285; Brier 0,154; intercepto -0,429; inclinação 0,792 em `ml_comparacao_modelos.csv` |
| PR-AUC do XGBoost + DSS | Atendido | 0,286 em `ml_comparacao_modelos.csv`; não existe 1,286 |
| Definição de robustez | Atendido | AUC ≥ 0,60 e IC95% sobreposto ao modelo principal; 5/7 gerais, 4/6 ML, 2/3 alternativos |
| Demanda | Atendido | LightGBM MAE 2,302; R² 0,694; naive MAE 2,951; R² 0,516 |
| Validação externa I60–I64 | Atendido | ES 14.508; MG 86.193; SP 153.393; AUC 0,588–0,622 |
| Bayesiano | Atendido | intercepto -0,560; inclinação 0,807; hospital 0,256–1,221; BYM2 densidade 0,100 |
| Divergências MMT/HAC | Atendido | não se aplicam ao pipeline de ML; documentado em README, model cards e rastreabilidade |

## 2. Reprodutibilidade

| Item | Situação | Evidência |
|---|---|---|
| Semente fixa | Atendido | `20261203` em configs e scripts |
| Versões de pacotes | Atendido | `requirements.txt` e configs JSON |
| Dicionário de dados | Atendido | `01_dados/DICIONARIO_ML.md` |
| Configurações de modelos | Atendido | `06_relatorios/ml_mortalidade_config.json`, `ml_internacoes_config.json` |
| Dados derivados necessários | Atendido | dados de ML, coortes externas e bases derivadas em `01_dados/` |
| Previsões | Atendido | previsões de teste, 30 dias, externas e de demanda em `03_resultados/` |
| Modelos treinados | Atendido | modelos LightGBM e arquivos Bayesianos/RDS necessários em `03_resultados/` |
| Manifesto SHA-256 | Atendido | `03_resultados/manifest_ml_sha256.csv`; caminhos relativos, 193 arquivos |
| Script de verificação | Atendido | `02_scripts/43_verificar_reprodutibilidade_kic.py` |
| Arquivos legados separados | Atendido | `08_legado_versoes_anteriores/` com README próprio |

## 3. Governança e documentação

| Item | Situação | Evidência |
|---|---|---|
| Model card de mortalidade | Atendido | `06_relatorios/MODEL_CARD_MORTALIDADE.md` |
| Model card de demanda | Atendido | `06_relatorios/MODEL_CARD_INTERNACOES.md` |
| Relatório atual | Atendido | `06_relatorios/RELATORIO_ML.md` |
| Relatório CNES/SIDRA/espacial | Atendido | `06_relatorios/RELATORIO_CNES_SIDRA_ESPACIAL.md` |
| Rastreabilidade manuscrito-código | Atendido | `06_relatorios/RASTREABILIDADE_MANUSCRITO.md` |
| Auditoria de leakage e integridade | Atendido | `03_resultados/AUDITORIA_ML.md` |
| Uso pretendido e restrições | Atendido | model cards e README |
| Ética, LGPD e vigilância | Atendido | dados secundários públicos; sem decisão clínica individual |
| Uso de IA declarado | Atendido | README/model cards e declaração do manuscrito |

## 4. Pendências conhecidas (não bloqueantes para auditoria de código)

- O desfecho em 30 dias e o modelo bayesiano de calibração usam a coorte completa de 71.623 internações no teste; isso está declarado nos cards e no relatório.
- Não foi realizada análise formal de sensibilidade a priors bayesianos.
- O modelo de óbito tem discriminação modesta e calibração insuficiente; o uso é restrito a apoio à gestão e auditoria exploratória, não a decisão clínica.

## 5. Verificação executável

```bash
cd 03_estudo_IA_RAS_RJ/09_machine_learning
python 02_scripts/43_verificar_reprodutibilidade_kic.py
```

Saída esperada: `OK: ... arquivos no manifesto, métricas e coortes conferem com o manuscrito.`
