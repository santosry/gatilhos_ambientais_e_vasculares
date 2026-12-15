# Model card — mortalidade intra-hospitalar por AVC agudo (I60–I64)

**Versão do documento:** 2.0 (14/12/2026)  
**Estado:** versão atual do estudo. Substitui integralmente a versão anterior (coorte de teste de 71.623 internações).  
**Semente:** `20261203`  
**Diretório de referência:** `03_estudo_IA_RAS_RJ/09_machine_learning/`

## Uso pretendido

Apoiar gestores, reguladores e pesquisadores na identificação de perfis de maior risco de óbito hospitalar por doenças cerebrovasculares e na discussão de organização da Rede de Atenção à Saúde. Não é dispositivo médico, não é decisão clínica individual e não deve ser usado para ranking punitivo de hospitais.

## Dados e coortes

- Coorte descritiva completa: **222.832 internações**, **42.426 óbitos intra-hospitalares**, **222 estabelecimentos**, **9 regiões de saúde**, 2014–2024.
- Coorte analítica do modelo de óbito: restrita a **I60–I64** (AVC agudo), **174.227 internações**, **38.130 óbitos**, **215 estabelecimentos**.
- Ajuste: 2014–2020 — **97.291 internações**, **22.257 óbitos**.
- Calibração: 2021 — **16.874 internações**, **4.050 óbitos**.
- Teste temporal: 2022–2024 — **60.062 internações**, **11.823 óbitos** (prevalência **19,7%**).
- Hospitais: 192 no ajuste, 177 no teste, 23 não vistos no ajuste.
- Fontes: SIH/SUS, SIM, CNES e IBGE/SIDRA.

## Variáveis

Paciente: `idade_anos`, `sexo`, `raca_cor`, `cid4`, `car_int`, `fluxo_inter`, `pandemia`.

Hospital/território: `regiao_saude`, `nat_jur_lab`, `complex_lab`, `log_hospital_volume`.

Determinantes sociais da saúde (DSS): `alfabetizacao_2022`, `log_renda_media`, `log_renda_mediana`, `log_densidade`.

Excluídas do modelo principal: tempo de permanência (`DIAS_PERM`), custo (`VAL_TOT`), uso de UTI (`uti`), `N_AIH`, `CNES` e `ano`. UTI e diagnósticos secundários foram avaliados apenas em sensibilidade porque são posteriores à admissão ou combinam gravidade, capacidade e registro. `raca_cor` ausente foi mantida como categoria explícita `Sem informacao`, com análise de imputação separada.

Lista exata de features: `06_relatorios/ml_mortalidade_config.json`.

## Modelos

- Regressão logística (baseline).
- LightGBM paciente.
- LightGBM completo (paciente + hospital/território).
- LightGBM + DSS (modelo principal).
- Alternativos com DSS: XGBoost, Random Forest e EBM.

Hiperparâmetros do LightGBM: `num_leaves=15`, `learning_rate=0,03`, `n_estimators=400`, `min_child_samples=100`, selecionados por `GroupKFold(5)` agrupado por CNES no período de ajuste. Calibração escolhida por Brier em validação cruzada no ano de calibração (isotônica para os modelos LightGBM).

## Desempenho no teste temporal (2022–2024)

Fonte: `04_tabelas/ml_mortalidade_metricas.csv` e `04_tabelas/ml_comparacao_modelos.csv`; valores reproduzidos na Tabela 2 do manuscrito.

| Modelo | AUC (IC95%) | PR-AUC (IC95%) | Brier (IC95%) | Intercepto (IC95%) | Inclinação (IC95%) |
|---|---|---|---|---|---|
| Regressão logística | 0,623 (0,617–0,629) | 0,294 (0,287–0,302) | 0,154 (0,152–0,155) | -0,185 (-0,243 a -0,127) | 0,982 (0,936–1,028) |
| LightGBM paciente | 0,598 (0,592–0,603) | 0,266 (0,260–0,272) | 0,157 (0,156–0,159) | -0,579 (-0,631 a -0,528) | 0,706 (0,664–0,748) |
| LightGBM completo | 0,626 (0,621–0,631) | 0,287 (0,281–0,295) | 0,154 (0,153–0,156) | -0,447 (-0,495 a -0,400) | 0,778 (0,741–0,816) |
| LightGBM + DSS | 0,631 (0,626–0,637) | 0,285 (0,279–0,292) | 0,154 (0,152–0,155) | -0,429 (-0,476 a -0,382) | 0,792 (0,755–0,829) |
| XGBoost + DSS | 0,632 (0,626–0,637) | 0,286 (0,279–0,293) | 0,154 (0,152–0,156) | -0,438 (-0,485 a -0,392) | 0,790 (0,753–0,827) |
| Random Forest + DSS | 0,640 (0,634–0,646) | 0,289 (0,283–0,296) | 0,153 (0,151–0,155) | -0,325 (-0,373 a -0,278) | 0,864 (0,827–0,901) |
| EBM + DSS | 0,606 (0,600–0,612) | 0,251 (0,245–0,257) | 0,158 (0,157–0,160) | -0,577 (-0,628 a -0,527) | 0,703 (0,662–0,745) |

O Brier skill score do modelo principal foi 0,027 em relação à predição pela prevalência (Brier de referência 0,158); log loss 0,482.

## Definição operacional de robustez

Considerou-se robusto o modelo que atendeu simultaneamente a: (i) AUC pontual ≥ 0,60; e (ii) sobreposição do IC95% da AUC com o IC95% do modelo principal (LightGBM + DSS, 0,626–0,637).

- Robustos entre os 7 modelos da Tabela 2: regressão logística, LightGBM completo, LightGBM + DSS, XGBoost + DSS e Random Forest + DSS (**5 de 7**).
- Robustos entre as 6 variantes de aprendizado de máquina: LightGBM completo, LightGBM + DSS, XGBoost + DSS e Random Forest + DSS (**4 de 6**).
- Robustos entre os 3 algoritmos alternativos com DSS: XGBoost e Random Forest (**2 de 3**). O EBM + DSS (AUC 0,606; IC95% 0,600–0,612) não atendeu ao critério.
- Nenhum modelo atingiu AUC ≥ 0,70. Robustez discriminativa não implica calibração adequada: todos os modelos apresentaram inclinação abaixo de 1 e intercepto negativo.

## Robustez, sensibilidade e auditoria

- UTI: AUC 0,704; diagnósticos secundários: AUC 0,685. Ambas são variáveis pós-admissão e não integram o modelo principal (`04_tabelas/ml_sensibilidade_clinica.csv`).
- Capacidade hospitalar (CNES) em I60–I64: AUC 0,650, PR-AUC 0,298, Brier 0,154 contra AUC 0,631, PR-AUC 0,285 e Brier 0,154 do modelo atual. Ganho de discriminação sem ganho de calibração (`04_tabelas/ml_cnes_mortalidade_metricas_i6064.csv`).
- Imputação de raça/cor (5 sorteios): AUC 0,620–0,623; Brier 0,155–0,156; coeficientes combinados por regras de Rubin: intercepto -0,520 (IC95% -0,595 a -0,446), inclinação 0,751 (IC95% 0,683–0,819) (`04_tabelas/ml_imputacao_raca_metricas.csv`, `ml_imputacao_raca_rubin.csv`).
- Raça/cor ausente na coorte de análise I60–I64: **25,4%** (`ml_missingness_raca.csv`: 30.880 de 174.227 no ajuste; prevalência de óbito 25,8% nos ausentes versus 21,5% nos informados).
- Calibração por subgrupo: inclinações entre 0,415 e 1,665; nenhum grupo com calibração adequada (`04_tabelas/ml_calibracao_subgrupos.csv`).
- Curva de decisão: `04_tabelas/ml_dca.csv`. O benefício líquido é positivo em limiares baixos e deixa de ser consistente acima de cerca de 0,37; os valores em 0,40 e 0,45 são próximos de zero ou negativos.
- Recalibração em janelas móveis e protocolo local: ver `04_tabelas/ml_recalibracao_protocolo.csv`; nenhum método levou a inclinação a 1,0.

## Validação de transportabilidade

Modelo transportável restrito a I60–I64, apenas variáveis do paciente; calibração local em 2022 e teste em 2023–2024. Fonte: `04_tabelas/ml_validacao_externa_multiestado.csv`.

| Estado | Coorte bruta | N | Óbitos | AUC bruta | Brier bruto | AUC recalibrada | Brier recalibrado |
|---|---|---:|---:|---:|---:|---:|---:|
| Espírito Santo | 2022–2024 | 14.508 | 1.720 | 0,588 | 0,123 | 0,595 | 0,099 |
| Minas Gerais | 2022–2024 | 86.193 | 11.508 | 0,588 | 0,128 | 0,590 | 0,114 |
| São Paulo | 2022–2024 | 153.393 | 25.113 | 0,622 | 0,138 | 0,620 | 0,131 |

O modelo com variáveis do hospital teve AUC de 0,578 (ES), 0,572 (MG) e 0,626 (SP) na coorte bruta, indicando que características organizacionais e de codificação não se transportam. A validação é retrospectiva e restrita a três estados.

## Equidade (coorte I60–I64, teste 2022–2024)

Fonte: `04_tabelas/ml_mortalidade_equidade.csv`.

- Sexo: masculino 0,623 (n=30.921); feminino 0,639 (n=29.141).
- Cor/raça: parda 0,614; branca 0,657; preta 0,632; amarela 0,622; sem informação 0,625 (prevalência 24,6%; Brier 0,179).
- Região de saúde: 0,592 (Metropolitana I) a 0,672 (Baixada Litorânea).
- A análise é descritiva, não prova discriminação algorítmica e serve para monitoramento. O arquivo `ml_equidade_ic95_kic.csv` contém IC clusterizado por CNES para o desfecho em 30 dias da coorte completa, não para a coorte primária I60–I64.

## Análise bayesiana (desfecho em 30 dias, coorte completa)

Fonte: `04_tabelas/ml_bayes_calibracao_fixef.csv`, `ml_bayes_calibracao_hospital.csv`, `ml_bayes_espacial_fixef.csv`.

- Calibração hierárquica: intercepto -0,560 (intervalo de credibilidade de 95%: -0,683 a -0,437); inclinação 0,807 (0,743–0,870); inclinações por hospital entre 0,256 e 1,221.
- Modelo espacial BYM2: densidade 0,100 (0,029–0,170); distância à UTI 0,003 (-0,002 a 0,009), sem associação.
- O modelo bayesiano de calibração usa previsões do óbito em 30 dias na coorte completa (71.623 internações no teste), após calibração isotônica; não é o modelo intra-hospitalar I60–I64.

## Explicabilidade

SHAP (`04_tabelas/ml_mortalidade_shap_importancia.csv`), em ordem decrescente: idade, região de saúde, CID-10 em quatro caracteres, volume hospitalar, complexidade, natureza jurídica, raça/cor, densidade, renda média, caráter da internação, fluxo intermunicipal, renda mediana, alfabetização, sexo e pandemia. A leitura é preditiva, não causal.

## Limitações

- Dados administrativos sujeitos a erro de codificação e sub-registro; I64 corresponde a 60,2% da coorte descritiva.
- Ausência de NIHSS, neuroimagem, exames laboratoriais, comorbidades completas e reperfusão no SIH.
- Calibração temporal instável: intercepto negativo e inclinação abaixo de 1, exigindo recalibração local.
- Validação de transportabilidade retrospectiva, restrita a três estados.
- A análise principal de mortalidade é restrita a I60–I64; I65–I69 e G45/G46 permanecem na descrição da coorte e no modelo de demanda, não no modelo de óbito.
- A raça/cor ausente é informativa e não deve ser tratada como aleatória.
- Não foi realizada análise formal de sensibilidade a priors bayesianos.
- O modelo não estabelece causalidade nem mede qualidade assistencial individual.

## Conformidade e divergências texto-código resolvidas

- **MMT não se aplica:** o modelo de óbito não usa variáveis meteorológicas nem MMT; o pipeline de ML não lê INMET/ERA5.
- **IC HAC não se aplica:** os intervalos do ML são bootstrap percentil (AUC/PR-AUC/Brier) e Wald de GLM binomial (intercepto/inclinação); intervalos bayesianos são intervalos de credibilidade (ICr95%).
- **Modelos robustos:** 5 de 7 modelos gerais; 4 de 6 variantes de ML; 2 de 3 algoritmos alternativos (XGBoost e Random Forest), conforme definição acima.
- **Restrição I60–I64:** 48.605 internações (21,8%) da coorte total ficaram fora do modelo de óbito; a decisão é declarada como restrição ao AVC agudo e não usa G45/G46.
- **Tabela 1 do manuscrito de ML:** valores de PR-AUC não incluem o erro tipográfico 1,286; o XGBoost + DSS tem PR-AUC 0,286.

## Ética, LGPD e governança

- Dados secundários, públicos e anonimizados; Resolução CNS 510/2016 e LGPD.
- Sem identificadores individuais, sem uso para decisão clínica individual e sem ranking punitivo.
- Supervisão humana obrigatória; transparência, auditabilidade e monitoramento contínuo.
- Declaração de IA: DeepSeek-V4-Flash usado para estruturação de scripts e ajustes finos de texto; não gerou dados, resultados, referências ou interpretações estatísticas.

## Proveniência e arquivos de verificação

- Configuração: `06_relatorios/ml_mortalidade_config.json`.
- Métricas: `04_tabelas/ml_mortalidade_metricas.csv`, `ml_comparacao_modelos.csv`, `ml_validacao_externa_multiestado.csv`.
- Modelos treinados: `03_resultados/modelo_lgbm_paciente.txt`, `modelo_lgbm_completo.txt`, `modelo_lgbm_completo_sdh.txt`.
- Previsões: `03_resultados/previsoes_teste_mortalidade.csv`, `previsoes_teste_comparacao_modelos.csv`.
- Manifesto SHA-256: `03_resultados/manifest_ml_sha256.csv`.
- Auditoria: `03_resultados/AUDITORIA_ML.md`.
- Script de verificação: `02_scripts/43_verificar_reprodutibilidade_kic.py`.
