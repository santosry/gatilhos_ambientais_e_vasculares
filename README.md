# Gatilhos Ambientais e Doenças Cardiovasculares e Cerebrovasculares no Rio de Janeiro

[![Licença](https://img.shields.io/badge/licen%C3%A7a-MIT-blue.svg)](LICENSE)
[![Versão](https://img.shields.io/badge/vers%C3%A3o-v1.2.0-blue.svg)](https://github.com/santosry/gatilhos_ambientais_e_vasculares/releases)
[![Status](https://img.shields.io/badge/status-em%20andamento-yellow.svg)]
[![R](https://img.shields.io/badge/R-%E2%89%A54.4-276DC3.svg)](#reprodutibilidade)
[![Python](https://img.shields.io/badge/Python-%E2%89%A53.10-3776AB.svg)](#reprodutibilidade)
[![Linguagens](https://img.shields.io/badge/linguagens-R%20%7C%20Python-276DC3.svg)](#reprodutibilidade)
[![Dados](https://img.shields.io/badge/dados-fontes%20p%C3%BAblicas-green.svg)](#fontes-de-dados)
[![Ética](https://img.shields.io/badge/%C3%A9tica-CNS%20510%2F2016-success.svg)](#fontes-de-dados)
[![FAIR](https://img.shields.io/badge/FAIR-com%20lacunas-orange.svg)](FAIR.md)
[![Reprodutibilidade](https://img.shields.io/badge/reprodutibilidade-scripts%20%2B%20manifesto-brightgreen.svg)](#reprodutibilidade)
[![DOI](https://img.shields.io/badge/DOI-pendente-lightgrey.svg)](#fair-e-auditabilidade)
[![CNPq](https://img.shields.io/badge/CNPq-170192%2F2026--1-blue.svg)](#financiamento-e-licen%C3%A7a)
[![Último commit](https://img.shields.io/github/last-commit/santosry/gatilhos_ambientais_e_vasculares/auditoria-rbepid-2026?label=ultimo%20commit)](https://github.com/santosry/gatilhos_ambientais_e_vasculares/commits/auditoria-rbepid-2026)

Repositório de pesquisa sobre a associação entre exposições ambientais
(temperatura, umidade, índice de calor e PM2,5) e morbimortalidade por doenças
cardiovasculares e cerebrovasculares no estado do Rio de Janeiro, Brasil.

**Pergunta central:** como exposições ambientais modificáveis se associam a
esses desfechos e o que isso implica para a organização da Rede de Atenção à
Saúde (RAS) do SUS no estado?

---

## Sumário

- [Frentes de pesquisa](#frentes-de-pesquisa)
- [Resultados principais](#resultados-principais)
- [Fontes de dados](#fontes-de-dados)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Reprodutibilidade](#reprodutibilidade)
- [Artigos e auditorias](#artigos-e-auditorias)
- [FAIR e auditabilidade](#fair-e-auditabilidade)
- [Como citar](#como-citar)
- [Financiamento e licença](#financiamento-e-licença)
- [Limitações](#limitações)
- [Contato](#contato)

---

## Frentes de pesquisa

| Frente | Objeto | Desenho | Período |
|---|---|---|---|
| **01 — Cerebrovascular** | Internações e óbitos por CID-10 I60–I69 e G45–G46 | DLNM (clima × desfecho) | 2010–2024 |
| **02 — Cardiovascular** | Doenças cardiovasculares não cerebrovasculares (I00–I99 exceto I60–I69) | DLNM + comparação formal com a Frente 01 | 2010–2025 |
| **03 — Vulnerabilidade e RAS** | Mortalidade intra-hospitalar cerebrovascular e rede assistencial | Estudo observacional + GLMM + IA explicável | 2014–2024 |

### 01 — DLNM cerebrovascular

📁 [`01_DLNMs_RJ_cerebrovascular/`](01_DLNMs_RJ_cerebrovascular/README.md)

- Associação entre temperatura, umidade e índice de calor e desfechos
  cerebrovasculares, com defasagens de exposição.
- Reanálise 2010–2024 com **128 combinações** e **120 modelos estimáveis**;
  priorização por FDR, magnitude de RR, AUC de excesso de RR, IC95%, MMT e
  robustez; validação bayesiana hierárquica exploratória.
- Inclui extração de PM2,5 (MonitorAr/VIGIAR), auditorias de qualidade
  (INMET, SIH, SIM) e superfícies 3D de RR.
- Scripts da reanálise em
  [`04_REANALISE_2010_2024/`](01_DLNMs_RJ_cerebrovascular/04_REANALISE_2010_2024/).
  Pipeline anterior: <https://github.com/santosry/dlnm-gam-cerebrovascular-rj>.

### 02 — DLNM cardiovascular e comparação

📁 [`02_DLNMs_RJ_cardiovascular/`](02_DLNMs_RJ_cardiovascular/README.md)

- Aplica a mesma estrutura DLNM às doenças cardiovasculares não
  cerebrovasculares, sem sobreposição com o desfecho da Frente 01.
- **7 grupos:** total cardiovascular, isquemia cardíaca (I20–I25),
  insuficiência cardíaca (I50), hipertensivas (I10–I15), arritmias (I44–I49),
  arteriais (I70–I79) e venosas/linfáticas (I80–I89).
- **250 modelos** (7 grupos × 2 desfechos × 2 exposições × 9 macrorregiões;
  2 falhas de convergência).
- Comparação com o grupo cerebrovascular: refit harmonizado, contrastes
  invariantes à centragem (P01/P50 e P99/P50), teste formal de interação em
  modelo empilhado e vcov clusterizada por data.

### 03 — Vulnerabilidade climática e RAS

📁 [`03_estudo_IA_RAS_RJ/`](03_estudo_IA_RAS_RJ/README.md)

- Coorte de internações por DCV (I60–I69 + G45/G46) em 222 hospitais e
  9 regiões de saúde.
- **GLMM logístico de 3 níveis** (`glmmTMB`, conferido em `lme4`), com VPC/ICC,
  MOR, FDR, análises de robustez e dependência espacial.
- **IA explicável:** LightGBM + SHAP para óbito hospitalar e demanda mensal,
  com validação temporal, GroupKFold por hospital, calibração e auditoria de
  equidade. Documentação em
  [`09_machine_learning/`](03_estudo_IA_RAS_RJ/09_machine_learning/README.md).
- Análises complementares: óbito em 30 dias, CNES/SIDRA, acesso territorial e
  modelos bayesianos hierárquicos (INLA/BYM2).

> **Revisão sistemática:** a antiga frente de revisão sistemática e
> meta-análise não está neste checkout; o material histórico permanece no
> histórico do Git.

---

## Resultados principais

### Frente 01 — Cerebrovascular (reanálise 2010–2024)

| Indicador | Valor |
|---|---|
| Internações | **267.774** |
| Óbitos (SIM) | **147.259** |
| Combinações avaliadas / modelos estimáveis | **128 / 120** |
| Modelos com FDR < 0,05 | **14** |
| Achados robustos / com cautela / exploratórios | **2 / 10 / 51** |
| Modelos estratificados por sexo e idade | **144** |
| Estratificados com FDR < 0,05 | **39** |

A análise principal exclui o fallback hospitalar de 2025, mantido apenas como
sensibilidade. Saídas antigas de 2010–2025 permanecem em `outputs/` para
histórico.

### Frente 02 — Cardiovascular e comparação (2010–2025)

| Indicador | Valor |
|---|---|
| Internações cardiovasculares | **919.121** |
| Óbitos cardiovasculares | **403.242** |
| Modelos DLNM ajustados | **250** |
| Modelos com FDR < 0,05 | **35** |
| Achados robustos / com cautela | **8 / 7** |
| Internações cerebrovasculares (refit) | **288.395** |
| Óbitos cerebrovasculares (refit) | **151.017** |
| Testes de interação significativos (FDR < 0,05) | **41 de 90** |
| Diferenças de magnitude >20% com suporte formal | **33 de 126** |
| Validação do refit cerebrovascular (recentrado) | **r = 0,9915** |

Na Metropolitana I, os achados robustos indicam risco aumentado nos dois
extremos de temperatura para mortalidade total, hipertensivas, isquemia cardíaca
e arritmias; para insuficiência cardíaca, o padrão é heterogêneo. No grupo
cerebrovascular, os achados robustos são dominados pelo frio (Norte e
Metropolitana I). As superfícies exposição–defasagem diferem em 41/90
combinações, mas as diferenças de magnitude são moderadas e heterogêneas por
região e subtipo.

### Frente 03 — Vulnerabilidade e RAS (2014–2024)

| Indicador | Valor |
|---|---|
| Internações por DCV (SIH-RD; I60–I69 + G45/G46) | **222.832** |
| Óbitos intra-hospitalares | **42.426 (19,04%)** |
| Estabelecimentos (CNES) / regiões de saúde | **222 / 9** |
| VPC / ICC hospitalar | **14,50%** |
| MOR | **2,039** |
| AUC condicional | **0,736** |
| AUC do modelo de óbito (teste temporal) | **0,678** |
| Brier do modelo de óbito | **0,140** |
| MAE / R² da demanda | **2,36 / 0,673** |
| Inclinação de calibração bayesiana por hospital | **0,807** |

Aproximadamente 14,5% da variação da letalidade cerebrovascular ocorre entre
hospitais; o modelo multinível é necessário (ΔAIC ≈ 7.851 vs. modelo agrupado).
O modelo de demanda superou o naive sazonal e os modelos ETS/ARIMA/ensemble. A
validação de transportabilidade exigiu recalibração local.

---

## Fontes de dados

| Dado | Fonte | Período | Frentes |
|---|---|---|---|
| Internações por doenças do aparelho circulatório | SIH-RD/SUS (`microdatasus`) | 2010–2025 (01, 02); 2014–2024 (03) | 01, 02, 03 |
| Óbitos por doenças do aparelho circulatório | SIM-DO (`microdatasus`) | 2010–2024 (01, 02); 2014–2024 (03) | 01, 02, 03 |
| População residente | IBGE/SIDRA (tab. 6579 + Censo 2022) | 2010–2025 | 01, 02, 03 |
| Clima (temperatura, umidade) | INMET (`BrazilMet`) | 2010–2025 | 01, 02 |
| PM2,5 | MonitorAr/VIGIAR | 2010–2025 | 01 |
| Malha e centróides municipais | `geobr`/IBGE | — | 01, 02, 03 |
| Estabelecimentos de saúde | CNES/DATASUS | 2014–2024 | 03 |
| Custos hospitalares | SIH-RD + IPCA/IBGE (tab. 1737) | 2014–2024 | 03 |

Dados brutos volumosos (`.rds`, `.zip`, `.parquet`) não são versionados. As
fontes são públicas e anonimizadas; chaves de API não são comitadas.

**Ética:** dados secundários, agregados/anonimizados e de domínio público
(Resolução CNS 510/2016 — dispensa de CEP), em conformidade com a LGPD.

**Figuras:** todos os estudos usam a paleta viridis, conforme
[`PADRAO_FIGURAS_VIRIDIS.md`](PADRAO_FIGURAS_VIRIDIS.md).

---

## Estrutura do repositório

```
DLNM/
├── 01_DLNMs_RJ_cerebrovascular/      # DLNM cerebrovascular
│   ├── 02_MP25_RJ_exposicao/         # extração/agregação de PM2,5
│   ├── 03_AUDITORIA/                 # auditorias INMET/SIH/SIM/DLNM
│   └── 04_REANALISE_2010_2024/       # scripts, tabelas e figuras da reanálise
├── 02_DLNMs_RJ_cardiovascular/       # DLNM cardiovascular + comparação
│   ├── 01_dados/  02_scripts/  03_resultados/
│   ├── 04_auditoria/                 # auditoria, benchmark, manifesto SHA-256
│   └── 05_documentacao/              # notas metodológicas e dicionário de dados
├── 03_estudo_IA_RAS_RJ/              # estudo ecológico + GLMM + IA
│   ├── 01_dados/  02_scripts/  03_analises/  04_resultados/
│   ├── 08_manuscrito/
│   ├── 09_machine_learning/          # LightGBM, SHAP, model cards
│   └── 10_auditoria/  11_reprodutibilidade/
├── IV_KIC_Saude_Brasil_2027/         # paper, parecer, auditoria e figuras
├── Revista Brasileira de Epidemiologia/  # paper, parecer, auditoria e figuras
├── CITATION.cff
├── datapackage.json
├── codemeta.json
├── FAIR.md
├── LICENSE
├── PADRAO_FIGURAS_VIRIDIS.md
└── README.md
```

### Dados e arquivos não versionados

Os arquivos abaixo ficam fora do Git **apenas por limite de tamanho**, não por
sigilo. Todos são públicos ou regeneráveis pelos scripts indicados.

| Arquivo/padrão | Tamanho aprox. | Regeneração |
|---|---|---|
| `01_DLNMs_RJ_cerebrovascular/data_processed/modelos_dlnm_*.rds` | ~4,5 GB | `04_REANALISE_2010_2024/scripts/run_all.R` |
| `01_DLNMs_RJ_cerebrovascular/data_processed/*.rds` | ~10 MB | scripts de preparação da Frente 01 |
| `02_DLNMs_RJ_cardiovascular/01_dados/processados/*.rds` e `estratificado_*.csv` | ~160 MB | `02_scripts/03_construir_base_analitica.R` |
| `03_estudo_IA_RAS_RJ/01_dados/processados/*.csv` (coortes SIH/SIM) | ~480 MB | `02_scripts/01_baixar_microdatasus.R` + `02_montar_coorte.R` |
| `03_estudo_IA_RAS_RJ/01_dados/cnes/*.rds` e `cnes_features_ano.csv` | ~30 MB | rotinas de download CNES |
| `03_estudo_IA_RAS_RJ/01_dados/processados/modelo_glmm_*.rds` | ~21 MB | `02_scripts/05_glmm_principal.R` / `08_glmm_robustez.R` |
| `03_estudo_IA_RAS_RJ/09_machine_learning/03_resultados/previsoes_*.csv` | ~14 MB | scripts de treino em `02_scripts/` |
| `03_estudo_IA_RAS_RJ/09_machine_learning/01_dados/ml_mortalidade_cnes.csv.gz` | ~5,7 MB | reprocessamento de ML |
| `Revista Brasileira de Epidemiologia/documentos_revista/` | ~10 MB | PDFs e formulários oficiais da revista (terceiros) |

---

## Reprodutibilidade

Cada frente detalha sua cadeia de execução no README próprio.

**Ambiente:** R ≥ 4.4 (executado em R 4.6.1) e Python ≥ 3.10.

- **R:** `dlnm`, `MASS`, `sandwich`, `mgcv`, `glmmTMB`, `lme4`, `tidyverse`,
  `microdatasus`, `vigiar` (GitHub), `here`.
- **Python:** `pandas`, `numpy`, `scipy`, `rdata`, `pymannkendall`,
  `matplotlib`, `requests`.

```bash
# Frente 01 — reanálise 2010–2024
cd 01_DLNMs_RJ_cerebrovascular/04_REANALISE_2010_2024
Rscript scripts/run_all.R

# Frente 02 — pipeline DLNM
cd 02_DLNMs_RJ_cardiovascular
Rscript 02_scripts/02_auditar_dados.R
Rscript 02_scripts/03_construir_base_analitica.R
Rscript 02_scripts/04_ajustar_dlnm.R cardio
Rscript 02_scripts/04_ajustar_dlnm.R cerebro
Rscript 02_scripts/05_sensibilidade.R
Rscript 02_scripts/05b_sensibilidade_fdr.R
Rscript 02_scripts/06_priorizacao.R
Rscript 02_scripts/07_comparar_cerebrovascular.R
Rscript 02_scripts/08_comparacao_interacao.R
Rscript 02_scripts/08b_sintese_comparacao.R
Rscript 02_scripts/09_gerar_figuras.R
Rscript 02_scripts/10_relatorio_tecnico.R

# Frente 03 — GLMM
cd ../03_estudo_IA_RAS_RJ
Rscript 02_scripts/01_baixar_microdatasus.R   # aquisição
Rscript 02_scripts/02_montar_coorte.R
Rscript 02_scripts/05_glmm_principal.R
Rscript 02_scripts/08_glmm_robustez.R

# Frente 03 — IA explicável
cd 09_machine_learning
python 02_scripts/01_preparar_dados_ml.py
python 02_scripts/02_treinar_mortalidade.py
python 02_scripts/03_treinar_internacoes.py
python 02_scripts/17_analise_cnes_sidra_espacial.py
python 02_scripts/19_modelo_30d.py
Rscript 02_scripts/40_bayes_calibracao_inla.R
Rscript 02_scripts/41_bayes_espacial_inla.R
```

> `glmmTMB` e `lme4` não devem ser carregados na mesma sessão R; a conferência
> entre motores roda em processo isolado.

---

## Artigos e auditorias

Os manuscritos, pareceres e arquivos de auditoria são versionados nas pastas:

- [`IV_KIC_Saude_Brasil_2027/`](IV_KIC_Saude_Brasil_2027/) — paper, página de
  autores, parecer, auditoria forense e figuras.
- [`Revista Brasileira de Epidemiologia/`](Revista%20Brasileira%20de%20Epidemiologia/)
  — paper, parecer, script de edição, figuras e a auditoria
  [`AUDITORIA_RBEPID_2026/`](Revista%20Brasileira%20de%20Epidemiologia/AUDITORIA_RBEPID_2026/).

Os PDFs e formulários oficiais da revista (`documentos_revista/`) não são
versionados.

---

## FAIR e auditabilidade

O repositório adota os princípios FAIR para dados, metadados, códigos e
resultados, com lacunas declaradas:

- Documentação: [`FAIR.md`](FAIR.md), [`datapackage.json`](datapackage.json) e
  [`codemeta.json`](codemeta.json).
- Cadeia de proveniência:
  [`PROVENIENCIA_E_AUDITABILIDADE.md`](02_DLNMs_RJ_cardiovascular/05_documentacao/PROVENIENCIA_E_AUDITABILIDADE.md).
- Integridade verificada por manifesto SHA-256 e validação computacional
  (40/40 verificações).

**Lacunas:** não há DOI persistente nesta versão; o identificador versionado é
a tag `v1.1.0`. Não há contêiner reprodutível nem revisão independente de
código. Os dados brutos não são redistribuídos e podem ser atualizados pelas
fontes.

---

## Como citar

> Santos RP, Nunes CH, Sales DS, Medina-Acosta E. **Gatilhos ambientais e
> doenças cardiovasculares e cerebrovasculares no Rio de Janeiro e suas
> implicações para a organização da Rede de Atenção à Saúde.** Repositório de
> pesquisa, versão 1.1.0, 2026. Tag `v1.1.0`, commit `2a28abf`.
> <https://github.com/santosry/gatilhos_ambientais_e_vasculares>

Ao reutilizar os dados derivados, cite também as fontes originais (DATASUS,
IBGE, INMET e INEA/VIGIAR). O repositório ainda não possui DOI persistente.

---

## Financiamento e licença

Apoio do Conselho Nacional de Desenvolvimento Científico e Tecnológico (CNPq),
processo 170192/2026-1.

Código, documentação e resultados sob **Licença MIT** — ver
[`LICENSE`](LICENSE). Os dados subjacentes são públicos e não estão cobertos
pela licença; cite as fontes originais ao reutilizá-los.

---

## Limitações

- Material de pesquisa **em andamento e não revisado por pares**.
- Delineamentos ecológico/observacionais: sem inferência causal individual.
- Predomínio de **I64** (AVC não especificado) e de códigos cardiovasculares
  inespecíficos, limitando a validade por subtipo.
- O **MMT empírico** pode ocorrer na borda da distribuição; a referência
  primária é o P50, e a comparação cardio × cerebro usa contrastes invariantes à
  centragem.
- **PM2,5** com granularidade mensal/anual foi usado em sensibilidade; não há
  estimativa de efeito agudo diário e confundimento residual por poluentes é
  possível.
- **SIM 2025 indisponível**: óbitos de 2025 usam SIH hospitalar (MORTE=1),
  subestimando óbitos fora do hospital.
- Taxas não padronizadas por idade; escolaridade e raça/cor têm preenchimento
  limitado no SIH.
- Na Frente 02, o teste de interação tem alta potência; significância
  estatística não equivale a relevância clínica.

---

## Contato

**Ryan de Paulo Santos** — <ryan.paulo@gsuite.iff.edu.br>

Dúvidas, sugestões ou colaboração: abra uma *issue* no repositório ou envie
e-mail.
