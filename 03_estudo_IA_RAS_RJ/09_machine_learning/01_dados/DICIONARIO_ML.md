# Dicionário das bases de ML

**Versão:** 2.0 (14/12/2026)  
**Semente:** `20261203`

## Mortalidade (I60–I64)

Arquivo: `ml_mortalidade.csv.gz`  
Linhas: 174.227 (38.130 óbitos).  
Desfecho: `obito_hospitalar` (0/1).

Features de admissão (conjunto `PATIENT`): `idade_anos`, `sexo`, `raca_cor`, `cid4`, `car_int`, `fluxo_inter`, `pandemia`.

Features de hospital/território (conjunto `FULL`): `regiao_saude`, `nat_jur_lab`, `complex_lab`, `log_hospital_volume`.

Features de determinantes sociais (conjunto `FULL_SDH`): `alfabetizacao_2022`, `log_renda_media`, `log_renda_mediana`, `log_densidade`.

Excluídas por serem posteriores ao desfecho ou por vazamento: `DIAS_PERM`, `VAL_TOT`, `uti` (UTI usada apenas em sensibilidade), `n_diag_sec` (também apenas em sensibilidade), `N_AIH`, `CNES` e `ano`. O modelo principal não usa CNES como preditor; usa volume e características do hospital.

`raca_cor` ausente foi codificada como `Sem informacao`, com indicador `raca_ausente`; a categoria não representa um grupo populacional.

## Internações mensais

Arquivo: `ml_internacoes_mensais.csv`  
Linhas: 1.080 (9 regiões × 120 meses, 2015-01 a 2024-12).  
Unidade: região de saúde × mês.  
Desfecho: `taxa_internacao` por 100 mil habitantes; modelo treinado em `log_taxa = log1p(taxa_internacao)`.  
Features: `regiao_saude`, `mes_sin`, `mes_cos`, `log_populacao`, `hospitais_lag1`, `taxa_lag1`, `taxa_ma3`, `taxa_lag12`, `taxa_ma12`, `pandemia`.

Todas as defasagens usam apenas meses anteriores.

## Configurações de referência

- `06_relatorios/ml_mortalidade_config.json`
- `06_relatorios/ml_internacoes_config.json`
- `06_relatorios/ml_internacoes_smearing.json`

## Proveniência

- Coorte: `../01_dados/processados/coorte_glmm_2014_2024.csv`, restrita a I60–I64 para mortalidade e completa (I60–I69 + G45/G46) para demanda.
- População: `01_dados/populacao_sidra_municipio_rj_2010_2025.csv` (IBGE/SIDRA).
- Manifesto: `03_resultados/manifest_ml_sha256.csv`.
