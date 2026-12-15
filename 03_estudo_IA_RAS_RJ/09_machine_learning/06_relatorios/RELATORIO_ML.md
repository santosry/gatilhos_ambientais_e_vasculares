# Relatório de machine learning — Frente 03

**Versão:** 2.0 (14/12/2026)  
**Estado:** versão atual do estudo; substitui o relatório anterior baseado na coorte de 71.623 internações no teste.  
**Semente:** `20261203`  
**Base descritiva:** 222.832 internações, 42.426 óbitos, 222 estabelecimentos, nove regiões de saúde, 2014–2024.

## 1. Objetivo

Desenvolver e avaliar modelos de aprendizado de máquina explicável para predizer óbito hospitalar por AVC agudo (I60–I64) e demanda mensal de internações cerebrovasculares no SUS do Rio de Janeiro, com validação temporal, validação de transportabilidade, auditoria de equidade e modelagem bayesiana.

## 2. Modelo de óbito

- Coorte analítica: I60–I64, **174.227 internações** e **38.130 óbitos**, 215 estabelecimentos.
- Ajuste: 2014–2020 (97.291 internações; 22.257 óbitos).
- Calibração: 2021 (16.874; 4.050 óbitos).
- Teste: 2022–2024 (60.062; 11.823 óbitos; prevalência 19,7%).
- Validação cruzada agrupada por CNES no ajuste (`GroupKFold(5)`).
- Modelos: regressão logística, LightGBM paciente, LightGBM completo, LightGBM + DSS; alternativos XGBoost, Random Forest e EBM com DSS.
- Calibração: isotônica para os modelos LightGBM; Platt para o EBM; escolha por Brier em validação cruzada no ano de calibração.
- Explicabilidade: SHAP.

### Desempenho no teste (Tabela 2 do manuscrito)

| Modelo | AUC (IC95%) | PR-AUC (IC95%) | Brier (IC95%) | Intercepto | Inclinação |
|---|---|---|---|---|---|
| Regressão logística | 0,623 (0,617–0,629) | 0,294 (0,287–0,302) | 0,154 (0,152–0,155) | -0,185 | 0,982 |
| LightGBM paciente | 0,598 (0,592–0,603) | 0,266 (0,260–0,272) | 0,157 (0,156–0,159) | -0,579 | 0,706 |
| LightGBM completo | 0,626 (0,621–0,631) | 0,287 (0,281–0,295) | 0,154 (0,153–0,156) | -0,447 | 0,778 |
| LightGBM + DSS | 0,631 (0,626–0,637) | 0,285 (0,279–0,292) | 0,154 (0,152–0,155) | -0,429 | 0,792 |
| XGBoost + DSS | 0,632 (0,626–0,637) | 0,286 (0,279–0,293) | 0,154 (0,152–0,156) | -0,438 | 0,790 |
| Random Forest + DSS | 0,640 (0,634–0,646) | 0,289 (0,283–0,296) | 0,153 (0,151–0,155) | -0,325 | 0,864 |
| EBM + DSS | 0,606 (0,600–0,612) | 0,251 (0,245–0,257) | 0,158 (0,157–0,160) | -0,577 | 0,703 |

Brier skill score do modelo principal: 0,027 (Brier de referência 0,158); log loss 0,482.

### Definição operacional de robustez

Modelo robusto = AUC pontual ≥ 0,60 e sobreposição do IC95% da AUC com o IC95% do modelo principal (0,626–0,637).

- 5 de 7 modelos são robustos: regressão logística, LightGBM completo, LightGBM + DSS, XGBoost + DSS e Random Forest + DSS.
- 4 de 6 variantes de ML são robustas.
- 2 de 3 algoritmos alternativos com DSS são robustos: XGBoost e Random Forest; EBM + DSS não.
- Nenhum modelo tem AUC ≥ 0,70; a calibração é insuficiente em todos (inclinação < 1, intercepto negativo).

### Sensibilidade

- UTI: AUC 0,704; diagnósticos secundários: AUC 0,685 (variáveis pós-admissão; fora do modelo principal).
- Capacidade hospitalar CNES em I60–I64: AUC 0,650, PR-AUC 0,298, Brier 0,154 contra AUC 0,631, PR-AUC 0,285, Brier 0,154 do modelo atual.
- Imputação de raça/cor (5 sorteios): AUC 0,620–0,623; Brier 0,155–0,156; Rubin: intercepto -0,520 (IC95% -0,595 a -0,446), inclinação 0,751 (0,683–0,819).
- Raça/cor ausente na coorte I60–I64: 25,4%.
- Curva de decisão: `04_tabelas/ml_dca.csv`; benefício líquido positivo em limiares baixos, sem consistência acima de cerca de 0,37.

### Validação de transportabilidade

| Estado | Modelo só paciente AUC bruta | Brier bruto | AUC recalibrada | Brier recalibrado |
|---|---:|---:|---:|---:|
| Espírito Santo (14.508; 1.720 óbitos) | 0,588 | 0,123 | 0,595 | 0,099 |
| Minas Gerais (86.193; 11.508 óbitos) | 0,588 | 0,128 | 0,590 | 0,114 |
| São Paulo (153.393; 25.113 óbitos) | 0,622 | 0,138 | 0,620 | 0,131 |

O modelo com variáveis do hospital teve AUC 0,578 (ES), 0,572 (MG) e 0,626 (SP) na coorte bruta.

### Equidade

Coorte primária I60–I64 (`04_tabelas/ml_mortalidade_equidade.csv`):

- Sexo: M 0,623; F 0,639.
- Raça/cor: parda 0,614; branca 0,657; preta 0,632; amarela 0,622; sem informação 0,625 (Brier 0,179).
- Região: 0,592 (Metropolitana I) a 0,672 (Baixada Litorânea).

Análise descritiva; não prova discriminação algorítmica.

## 3. Modelo de demanda

- Unidade: região de saúde × mês; 1.080 linhas; treino 2015–2021; teste 2022–2024 (324 unidades).
- Alvo: taxa de internação por 100 mil habitantes, em escala logarítmica; correção de Duan (smearing 1,016988811).

| Modelo | MAE | RMSE | R² | MAPE |
|---|---:|---:|---:|---:|
| LightGBM com Duan | 2,302 | 3,132 | 0,694 | 12,76% |
| Naive sazonal | 2,951 | 3,943 | 0,516 | 17,59% |
| Regressão linear | 4,298 | 5,365 | 0,103 | 25,16% |

Backtesting (MAE LightGBM versus naive): 2022 2,599 vs 4,213; 2023 2,076 vs 2,621; 2024 1,726 vs 2,021. CNES/SIDRA não melhoraram a predição (base 2,302; base + CNES + SIDRA 2,457).

## 4. Análises bayesianas

- Calibração hierárquica (desfecho em 30 dias, coorte completa, 71.623 internações no teste, após calibração isotônica): intercepto -0,560 (ICr95% -0,683 a -0,437); inclinação 0,807 (0,743–0,870); inclinações por hospital 0,256–1,221.
- Modelo espacial BYM2: densidade 0,100 (ICr95% 0,029–0,170); distância à UTI 0,003 (-0,002 a 0,009).
- O desfecho em 30 dias teve AUC 0,672 (IC95% 0,646–0,701) e Brier 0,134.
- Não foi realizada análise formal de sensibilidade a priors.

## 5. Análises adicionais

- Trombólise e trombectomia não foram identificáveis no procedimento principal do SIH (`04_tabelas/ml_sigtap_reperfusao.csv`).
- Dependência espacial: I de Moran 0,34 para mortalidade e 0,39 para internação; modelos espaciais reduziram o AIC (`04_tabelas/ml_espacial_moran.csv`, `ml_espacial_modelos.csv`).
- Avaliação econômica descritiva (`04_tabelas/ml_economia_cenarios.csv`): cenário base top 20%, RRR 10%, 477 óbitos evitados, custo de R$ 7,35 milhões, R$ 15.390 por óbito evitado; efeito de intervenção assumido, não estimado.
- Linkage SIH–SIM: 83,4% dos óbitos hospitalares vinculados; 6.736 óbitos pós-alta conservadores; 16.537 pares ambíguos (`04_tabelas/ml_linkage_sih_sim_validacao.csv`).

## 6. Limitações

- Dados administrativos com codificação imperfeita; I64 em 60,2% da coorte descritiva.
- Ausência de NIHSS, neuroimagem, exames, comorbidades completas e reperfusão no SIH.
- Calibração temporal instável e necessidade de recalibração local.
- Validação de transportabilidade retrospectiva em três estados.
- Raça/cor ausente em 25,4% da coorte de análise, de forma informativa.
- Sem validação prospectiva, sem análise de sensibilidade a priors e sem DPIA formal.
- O escore não deve ser usado para decisão clínica individual nem ranking punitivo.

## 7. Divergências texto-código resolvidas

- **MMT:** não se aplica ao manuscrito de ML; o pipeline não usa variáveis meteorológicas.
- **IC HAC:** não se aplica; intervalos são bootstrap/Wald e bayesianos são ICr95%.
- **Robustez:** critério definido acima; 5 de 7 modelos gerais, 4 de 6 ML, 2 de 3 alternativos.
- **I60–I64:** restrição do modelo de óbito declarada; I65–I69 e G45/G46 ficam na descrição e na demanda.
- **Tabela 2 do manuscrito:** PR-AUC do XGBoost + DSS é 0,286, não 1,286.

## 8. Arquivos e reprodutibilidade

- Configurações: `06_relatorios/ml_mortalidade_config.json`, `ml_internacoes_config.json`.
- Tabelas principais: `04_tabelas/`.
- Previsões e modelos: `03_resultados/`.
- Model cards: `06_relatorios/MODEL_CARD_MORTALIDADE.md`, `MODEL_CARD_INTERNACOES.md`.
- Manifesto: `03_resultados/manifest_ml_sha256.csv`.
- Auditoria: `03_resultados/AUDITORIA_ML.md`.
- Verificação automática: `python 02_scripts/43_verificar_reprodutibilidade_kic.py`.
