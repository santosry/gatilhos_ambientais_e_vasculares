# Gatilhos Ambientais e Doenças Cardiovasculares e Cerebrovasculares no Rio de Janeiro

[![Licença](https://img.shields.io/badge/licen%C3%A7a-MIT-blue.svg)](LICENSE)
[![Versão](https://img.shields.io/badge/vers%C3%A3o-v1.2.0-blue.svg)](https://github.com/santosry/gatilhos_ambientais_e_vasculares/releases)
[![R](https://img.shields.io/badge/R-%E2%89%A54.4-276DC3.svg)](#reprodutibilidade)
[![Python](https://img.shields.io/badge/Python-%E2%89%A53.10-3776AB.svg)](#reprodutibilidade)
[![FAIR](https://img.shields.io/badge/FAIR-com%20lacunas-orange.svg)](FAIR.md)
[![CNPq](https://img.shields.io/badge/CNPq-170192%2F2026--1-blue.svg)](#financiamento-licença-e-contato)
[![Status](https://img.shields.io/badge/status-em%20andamento-yellow.svg)]

Repositório de pesquisa sobre a associação entre exposições ambientais
(temperatura, umidade, índice de calor e PM2,5) e morbimortalidade por doenças
cardiovasculares e cerebrovasculares no estado do Rio de Janeiro, Brasil.

**Pergunta central:** como exposições ambientais modificáveis se associam a
esses desfechos e o que isso implica para a organização da Rede de Atenção à
Saúde (RAS) do SUS no estado?

**Acompanhamento:** [GitHub Project — Roadmap](https://github.com/users/santosry/projects/1).

---

## Frentes de pesquisa

| Frente | Objeto | Desenho | Período |
|---|---|---|---|
| [**01 — Cerebrovascular**](01_DLNMs_RJ_cerebrovascular/README.md) | Internações e óbitos por I60–I69 e G45–G46 | DLNM clima × desfecho | 2010–2024 |
| [**02 — Cardiovascular**](02_DLNMs_RJ_cardiovascular/README.md) | Doenças cardiovasculares não cerebrovasculares (I00–I99, exceto I60–I69) | DLNM + comparação formal com a Frente 01 | 2010–2025 |
| [**03 — Vulnerabilidade e RAS**](03_estudo_IA_RAS_RJ/README.md) | Mortalidade intra-hospitalar cerebrovascular e rede assistencial | Estudo observacional + GLMM + IA explicável | 2014–2024 |

### 01 — DLNM cerebrovascular

Reanálise com **128 combinações de modelos** (120 estimáveis), defasagens de
exposição e priorização por FDR, magnitude de RR, AUC de excesso de RR, IC95%,
MMT e robustez. Inclui extração de PM2,5 (MonitorAr/VIGIAR), auditorias de
qualidade (INMET, SIH e SIM) e superfícies 3D de RR. Scripts da reanálise em
[`04_REANALISE_2010_2024/`](01_DLNMs_RJ_cerebrovascular/04_REANALISE_2010_2024/).

### 02 — DLNM cardiovascular e comparação

Aplica a mesma estrutura DLNM a **7 grupos cardiovasculares** (total, isquemia
cardíaca, insuficiência cardíaca, hipertensivas, arritmias, arteriais e
venosas/linfáticas), totalizando **250 modelos**. A comparação com o grupo
cerebrovascular usa refit harmonizado, contrastes invariantes à centragem,
teste formal de interação e vcov clusterizada por data.

### 03 — Vulnerabilidade climática e RAS

Coorte de **222.832 internações** em **222 hospitais** e **9 regiões de saúde**.
Combina GLMM logístico de 3 níveis (`glmmTMB`, conferido em `lme4`), IA
explicável (LightGBM + SHAP), validação temporal, calibração, auditoria de
equidade e análises espaciais/bayesianas. Detalhes em
[`09_machine_learning/`](03_estudo_IA_RAS_RJ/09_machine_learning/README.md).

---

## Resultados em destaque

- **Frente 01:** 267.774 internações e 147.259 óbitos; 14 modelos com FDR < 0,05.
  Achados robustos dominados pelo frio no Norte e na Metropolitana I.
- **Frente 02:** 919.121 internações e 403.242 óbitos cardiovasculares; 250
  modelos e 35 com FDR < 0,05. Na Metropolitana I, risco aumentado nos dois
  extremos de temperatura para mortalidade total, hipertensivas, isquemia
  cardíaca e arritmias.
- **Frente 03:** 42.426 óbitos intra-hospitalares (19,04%); 14,5% da variação da
  letalidade ocorre entre hospitais (ICC = 0,145; MOR = 2,039), justificando o
  modelo multinível. AUC condicional = 0,736; AUC temporal do modelo de óbito I60–I64 =
  0,631 (IC95% 0,626–0,637), com validação de transportabilidade entre 0,588 e 0,622.

As superfícies exposição–defasagem diferem entre grupos cardiovasculares e
cerebrovasculares em 41/90 combinações, mas as diferenças de magnitude são
moderadas e heterogêneas por região e subtipo.

---

## Fontes de dados

| Dado | Fonte | Período |
|---|---|---|
| Internações | SIH-RD/SUS (`microdatasus`) | 2010–2025 (Frentes 01/02); 2014–2024 (Frente 03) |
| Óbitos | SIM-DO (`microdatasus`) | 2010–2024 |
| População | IBGE/SIDRA (tab. 6579 + Censo 2022) | 2010–2025 |
| Clima | INMET (`BrazilMet`) | 2010–2025 |
| PM2,5 | MonitorAr/VIGIAR | 2010–2025 |
| Estabelecimentos e custos | CNES/DATASUS; SIH + IPCA/IBGE | 2014–2024 |

Dados brutos volumosos (`.rds`, `.zip`, `.parquet`) não são versionados por
limite de tamanho, não por sigilo. As fontes são públicas e anonimizadas; a
regeneração está documentada em cada frente. Uso compatível com a Resolução CNS
510/2016 (dispensa de CEP) e com a LGPD.

---

## Estrutura do repositório

```
DLNM/
├── 01_DLNMs_RJ_cerebrovascular/   # DLNM cerebrovascular, PM2,5 e auditorias
├── 02_DLNMs_RJ_cardiovascular/    # DLNM cardiovascular e comparação
├── 03_estudo_IA_RAS_RJ/           # GLMM, IA explicável e auditorias
├── FAIR.md  CITATION.cff  datapackage.json  codemeta.json
├── PADRAO_FIGURAS_VIRIDIS.md  LICENSE
└── README.md
```

---

## Reprodutibilidade

Requer **R ≥ 4.4** e **Python ≥ 3.10**. Cada frente descreve sua cadeia completa
no README próprio.

```bash
# Frente 01 — reanálise 2010–2024
cd 01_DLNMs_RJ_cerebrovascular/04_REANALISE_2010_2024
Rscript scripts/run_all.R

# Frente 02 — pipeline DLNM
cd 02_DLNMs_RJ_cardiovascular
Rscript 02_scripts/03_construir_base_analitica.R
Rscript 02_scripts/04_ajustar_dlnm.R cardio
Rscript 02_scripts/04_ajustar_dlnm.R cerebro

# Frente 03 — GLMM e IA
cd ../03_estudo_IA_RAS_RJ
Rscript 02_scripts/05_glmm_principal.R
# IA explicável: ver 09_machine_learning/README.md
```

> `glmmTMB` e `lme4` não devem ser carregados na mesma sessão R; a conferência
> entre motores roda em processo isolado.

---

## FAIR e proveniência

- **Documentação FAIR:** [`FAIR.md`](FAIR.md), [`datapackage.json`](datapackage.json)
  e [`codemeta.json`](codemeta.json).
- **Proveniência:** [PROVENIENCIA_E_AUDITABILIDADE.md](02_DLNMs_RJ_cardiovascular/05_documentacao/PROVENIENCIA_E_AUDITABILIDADE.md).

**Lacunas declaradas:** sem DOI persistente nesta versão, sem contêiner
reprodutível e sem revisão independente de código. A integridade é verificada
por manifesto SHA-256 e 40/40 validações computacionais.

---

## Como citar

> Santos RP, Nunes CH, Sales DS, Medina-Acosta E. **Gatilhos ambientais e
> doenças cardiovasculares e cerebrovasculares no Rio de Janeiro e suas
> implicações para a organização da Rede de Atenção à Saúde.** Repositório de
> pesquisa, 2026. <https://github.com/santosry/gatilhos_ambientais_e_vasculares>

Versão e metadados de citação em [`CITATION.cff`](CITATION.cff). Ao reutilizar
dados derivados, cite também DATASUS, IBGE, INMET e INEA/VIGIAR.

---

## Limitações

- Pesquisa **em andamento e não revisada por pares**.
- Delineamentos ecológico/observacionais: **sem inferência causal individual**.
- Predomínio de **I64** (AVC não especificado) e de códigos cardiovasculares
  inespecíficos, limitando a validade por subtipo.
- **MMT empírico** pode ocorrer na borda da distribuição; a referência primária
  é o P50.
- **PM2,5** mensal/anual usado apenas em sensibilidade; não há efeito agudo
  diário e confundimento residual por poluentes é possível.
- **SIM 2025 indisponível:** óbitos de 2025 usam SIH hospitalar (MORTE=1),
  subestimando óbitos fora do hospital.
- Taxas não padronizadas por idade; escolaridade e raça/cor têm preenchimento
  limitado no SIH.
- Na Frente 02, o teste de interação tem alta potência; significância
  estatística não equivale a relevância clínica.

---

## Financiamento, licença e contato

Apoio do **CNPq** (processo 170192/2026-1). Código, documentação e resultados
sob **Licença MIT** — ver [`LICENSE`](LICENSE); os dados subjacentes são
públicos e não são cobertos pela licença.

**Contato:** Ryan de Paulo Santos — <ryan.paulo@gsuite.iff.edu.br>  
Dúvidas, sugestões ou colaboração: abra uma *issue* ou envie e-mail.
