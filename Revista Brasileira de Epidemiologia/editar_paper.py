#!/usr/bin/env python3
"""Edita paper_rbepid.docx de forma idempotente:
1) Substitui a Tabela 1 (10 colunas x 15 linhas).
2) Atualiza Resumo/Abstract, Resultados, Discussão e legendas (3 robustos + IC HAC).
3) Substitui a Figura 1 pelo forest plot corrigido e insere a Figura 2 (curvas).
4) Renumera as figuras seguintes (mapa -> 3, grupos CID -> 4) e referências.
"""
import docx
from docx.oxml.ns import qn
from docx.shared import Cm

DOCX = "paper_rbepid.docx"
FOREST = "../AUDITORIA_RBEPID_2026/figuras/figura_forest_fdr005.png"
CURVAS = "../AUDITORIA_RBEPID_2026/figuras/figura_curvas_robustos.png"

d = docx.Document(DOCX)

# ---------------------------------------------------------------------------
# 1. Texto
# ---------------------------------------------------------------------------
TEXTO = {
36: ("Foram incluídas 267.774 internações e 147.259 óbitos. Dos 128 modelos "
     "avaliados, 120 foram estimáveis e 14 apresentaram FDR < 0,05, dos quais "
     "três foram classificados como robustos, sete requereram cautela "
     "interpretativa e quatro foram inconclusivos. Na Metropolitana I, "
     "temperaturas elevadas (~30,8 °C; P99,9 da série) associaram-se a maior "
     "risco relativo (RR) cumulativo para óbitos totais (RR = 1,47; IC95%: "
     "1,22–1,76; IC95% HAC: 1,24–1,73) e para óbitos por AVC agudo I60–I64 "
     "(RR = 1,30; IC95%: 1,04–1,63; IC95% HAC: 1,04–1,62), enquanto "
     "temperaturas baixas (~15,8 °C) associaram-se a maior risco de internações "
     "por AVC agudo I60–I64 (RR = 1,40; IC95%: 1,14–1,72; IC95% HAC: "
     "1,16–1,69). Associações com o frio foram observadas nas regiões Norte, "
     "Serrana, Noroeste e Médio Paraíba, porém atenuaram-se após a restrição do "
     "MMT ao intervalo P10–P90 (por exemplo, Norte: RR = 1,60 para temperatura e "
     "1,37 para umidade; Médio Paraíba: RR = 1,31 para temperatura), e dois "
     "desses modelos passaram a ter IC95% incluindo 1. Modelos específicos para "
     "infarto cerebral (I63) e hemorragia intracraniana (I60–I62) mostraram-se "
     "instáveis devido à elevada proporção de registros inespecíficos (I64). A "
     "inclusão de MP2,5 mensal ou de dados hospitalares de 2025 não alterou os "
     "achados robustos. A estratificação por sexo e idade produziu 39 modelos "
     "significativos entre 144."),
47: ("The study included 267,774 admissions and 147,259 deaths. Of 128 "
     "evaluated models, 120 were estimable and 14 had FDR < 0.05, comprising "
     "three robust findings, seven requiring cautious interpretation and four "
     "inconclusive. In Metropolitana I, high temperatures (~30.8 °C; P99.9 of "
     "the series) were associated with a higher cumulative relative risk (RR) "
     "for total deaths (RR = 1.47; 95% CI: 1.22–1.76; 95% HAC CI: 1.24–1.73) "
     "and for acute stroke I60–I64 deaths (RR = 1.30; 95% CI: 1.04–1.63; 95% "
     "HAC CI: 1.04–1.62), whereas low temperatures (~15.8 °C) were associated "
     "with a higher risk of acute stroke I60–I64 admissions (RR = 1.40; 95% CI: "
     "1.14–1.72; 95% HAC CI: 1.16–1.69). Cold associations were observed in "
     "Norte, Serrana, Noroeste and Médio Paraíba, but attenuated after "
     "restricting the MMT to the P10–P90 interval (e.g., Norte: RR = 1.60 for "
     "temperature and 1.37 for humidity; Médio Paraíba: RR = 1.31 for "
     "temperature), and two of these models had 95% CI including 1. Models for "
     "ischaemic stroke (I63) and intracranial haemorrhage (I60–I62) were "
     "unstable because of the high proportion of unspecified records (I64). "
     "Including monthly PM2.5 or 2025 hospital data did not change the robust "
     "findings. Sex and age stratification produced 39 significant models out "
     "of 144."),
38: ("As associações climático-ambientais com desfechos cerebrovasculares "
     "variam substancialmente segundo exposição, subtipo diagnóstico e região "
     "de saúde, destacando-se o efeito consistente da temperatura na "
     "Metropolitana I (calor na mortalidade e frio nas internações por AVC "
     "agudo). Por se tratar de estudo ecológico baseado em dados secundários, "
     "os achados subsidiam a vigilância em saúde ambiental, mas não permitem "
     "inferência causal individual."),
49: ("Climate-environmental associations with cerebrovascular outcomes vary "
     "substantially by exposure, diagnostic subtype and health region, with a "
     "consistent temperature effect in Metropolitana I (heat on mortality and "
     "cold on acute stroke admissions). Because this is an ecological study "
     "based on secondary data, the findings support environmental health "
     "surveillance but do not allow individual causal inference."),
88: ("Foram analisadas 267.774 internações e 147.259 óbitos por DCV, de 2010 a "
     "2024. A Figura 4 apresenta a distribuição dos eventos por subtipo "
     "diagnóstico: entre as internações, 35.094 (13,1%) foram por hemorragia "
     "intracraniana (I60–I62), 16.832 (6,3%) por AVC isquêmico (I63), 167.474 "
     "(62,5%) por AVC não especificado (I64) e 48.374 (18,1%) por outras "
     "doenças cerebrovasculares e sequelas (I65–I69); entre os óbitos, 36.936 "
     "(25,1%), 1.233 (0,8%), 55.424 (37,6%) e 53.666 (36,4%) corresponderam "
     "aos mesmos grupos, respectivamente. O total concentrou o maior volume, e "
     "o subtipo I64 foi o mais frequente, seguido por I60–I62 e I65–I69; o "
     "isquêmico I63 teve menor volume, sobretudo entre óbitos. No total, a base "
     "teve 49.311 linhas (nove regiões de saúde × 5.479 dias), sem valores "
     "ausentes em temperatura, umidade, população ou offset. Por fim, os "
     "modelos GAM geraram 120 curvas estimáveis, resumidas por RR cumulativo, "
     "IC95% e FDR."),
89: ("Foram avaliadas 128 combinações de modelos. Dessas, 120 foram "
     "estimáveis. Oito não foram estimáveis: seis por poucos eventos em óbitos "
     "por I63 e duas por falha de convergência em internações por I63 no "
     "Noroeste. Entre os 120 modelos estimáveis, 14 apresentaram associação "
     "após o controle da FDR. A priorização classificou os 14 em três "
     "robustos, sete com cautela e quatro inconclusivos. Quarenta e três "
     "modelos foram exploratórios por magnitude e não interpretados "
     "individualmente. A Tabela 1 apresenta os resultados priorizados, com "
     "referência no MMT restrito ao intervalo P10–P90 e IC95% do modelo e HAC."),
90: ("Os três resultados robustos ocorreram na Metropolitana I e envolveram "
     "temperatura. Para óbitos totais, o RR máximo foi 1,47 (IC95% 1,22–1,76; "
     "IC95% HAC 1,24–1,73) em torno de 30,8 °C — valor correspondente ao P99,9 "
     "da temperatura média diária da região —, tendo como referência o MMT de "
     "25,3 °C (P69,8). No caso das internações por I60–I64, o RR máximo foi "
     "1,40 (IC95% 1,14–1,72; IC95% HAC 1,16–1,69) em torno de 15,8 °C, com MMT "
     "de 27,3 °C (P89,3). Nos óbitos por I60–I64, o RR máximo foi 1,30 (IC95% "
     "1,04–1,63; IC95% HAC 1,04–1,62) em torno de 30,8 °C, com MMT de 25,1 °C "
     "(P67,6). Os três tiveram FDR < 0,001 e não foram sinalizados nas "
     "sensibilidades de defasagem, pandemia, especificações alternativas, "
     "leave-one-year-out ou leave-one-station-out."),
91: ("Na Serrana, a umidade esteve associada a internações, com RR máximo de "
     "2,79 (IC95% 1,23–6,34) em torno de 51,6% de umidade, tendo como "
     "referência o MMT de 91,1% (P83,6). O resultado teve FDR < 0,001, mas foi "
     "classificado com cautela porque a estimativa variou com a defasagem. Os "
     "demais resultados com cautela incluíram o Norte, a Serrana, o Noroeste, "
     "o Médio Paraíba e a Metropolitana II. Com a restrição do MMT ao intervalo "
     "P10–P90, os RR máximos dos sete achados com cautela variaram de 1,28 a "
     "7,16 e a maioria apresentou redução em relação à análise com MMT "
     "irrestrito. Na Serrana, a temperatura foi associada a internações, com RR "
     "máximo de 1,94 (IC95% 1,49–2,53) em torno de 12,8 °C. No Norte, a "
     "umidade teve RR máximo de 1,37 (IC95% 1,03–1,83). No Médio Paraíba, a "
     "temperatura teve RR máximo de 1,28 (IC95% 1,04–1,58) e, para óbitos "
     "I60–I64, RR máximo de 7,16 (IC95% 3,02–16,97) em torno de 30,4 °C, valor "
     "que deve ser lido como instabilidade de modelo com poucos eventos. Quatro "
     "outros modelos com FDR < 0,05 tiveram IC95% do modelo incluindo 1 e foram "
     "classificados como inconclusivos (Tabela 1)."),
96: ("A auditoria territorial mostrou que 94,9% das internações por I60–I69 "
     "ocorreram na mesma região de saúde de residência e 5,1% em outra região "
     "de saúde do Rio de Janeiro. A Figura 3, construída com geobr, apresenta a "
     "distribuição do RR máximo por região de saúde. A comparação agregada "
     "entre fontes mostrou que os óbitos hospitalares do SIH corresponderam a "
     "35,6% dos óbitos do SIM, sem vinculação individual possível."),
97: ("A Figura 1 apresenta o forest plot dos modelos com FDR < 0,05, com "
     "IC95% do modelo e IC95% HAC de Newey–West. A Figura 2 apresenta as curvas "
     "de exposição-resposta cumulativas dos três achados robustos. A Figura 3 "
     "apresenta o mapa do RR máximo por região de saúde."),
105: ("Do ponto de vista metodológico, quatro escolhas fortalecem a análise: a "
     "mesma especificação para todos os desfechos, a referência no MMT restrito "
     "ao intervalo interdecílico, a priorização multidimensional que combina "
     "FDR, intervalo de confiança, magnitude, número de eventos e estabilidade, "
     "e a verificação da colinearidade entre temperatura e umidade. Essas "
     "escolhas reduzem comparações seletivas e inflação de cauda, mas não "
     "eliminam a dependência do modelo, da janela de defasagem e da qualidade "
     "dos registros. A reprodutibilidade e a documentação dos 128 modelos, "
     "inclusive dos não significativos, permitem auditoria independente. Nos 14 "
     "modelos com FDR < 0,05, a matriz HAC de Newey–West (21 lags) foi estimada "
     "com gradiente delta validado; a razão mediana entre os erros-padrão HAC e "
     "os do modelo foi 1,23 (amplitude 0,89–2,84), e os três achados robustos "
     "mantiveram IC95% excluindo 1 (óbitos totais: 1,24–1,73; internações "
     "I60–I64: 1,16–1,69; óbitos I60–I64: 1,04–1,62)."),
151: ("Fonte: modelos DLNM do estudo, 2010–2024, referência no MMT restrito ao "
     "intervalo entre os percentis 10 e 90 da distribuição de exposição. O RR "
     "máximo é relativo ao MMT e não deve ser comparado diretamente entre "
     "modelos com MMT diferente. Categoria robusta indica FDR < 0,05, IC95% do "
     "modelo e IC95% HAC excluindo 1, MMT não extrema e estabilidade nas "
     "sensibilidades de defasagem, pandemia, especificações alternativas e "
     "leave-one-out. Categoria cautela indica fragilidade de IC HAC, defasagem, "
     "eventos ou estimativa extrema. Categoria inconclusiva indica FDR < 0,05 "
     "com IC95% do modelo incluindo 1."),
154: ("Figura 1. Forest plot dos modelos com FDR < 0,05, 2010–2024. Pontos e "
     "barras representam o RR máximo e o IC95% do modelo; quadrados representam "
     "o IC95% HAC de Newey–West (21 lags). Referência no MMT restrito ao "
     "intervalo P10–P90."),
156: ("Figura 3. RR máximo por região de saúde, desfecho e exposição, 2010–2024."),
160: ("Figura 4. Distribuição dos grupos cerebrovasculares, 2010–2024, com "
      "números absolutos e percentuais."),
}

for idx, novo in TEXTO.items():
    p = d.paragraphs[idx]
    if p.runs:
        p.runs[0].text = novo
        for r in p.runs[1:]:
            r.text = ""
    else:
        p.add_run(novo)

# ---------------------------------------------------------------------------
# 2. Tabela 1
# ---------------------------------------------------------------------------
HEADER = ["Desfecho", "Exposição", "Região de saúde", "RR máximo",
          "IC95% modelo", "IC95% HAC", "Exposição máx.", "MMT (percentil)",
          "FDR", "Categoria"]
ROWS = [
    ["Óbitos totais (I60–I69)", "Temperatura média", "Metropolitana I", "1,47",
     "1,22–1,76", "1,24–1,73", "30,8 °C", "25,3 °C (P69,8)", "<0,001", "Robusto"],
    ["Internações I60–I64", "Temperatura média", "Metropolitana I", "1,40",
     "1,14–1,72", "1,16–1,69", "15,8 °C", "27,3 °C (P89,3)", "<0,001", "Robusto"],
    ["Óbitos I60–I64", "Temperatura média", "Metropolitana I", "1,30",
     "1,04–1,62", "1,04–1,62", "30,8 °C", "25,1 °C (P67,6)", "<0,001", "Robusto"],
    ["Internações totais (I60–I69)", "Temperatura média", "Serrana", "1,94",
     "1,49–2,53", "1,13–3,33", "12,8 °C", "17,9 °C (P51,9)", "<0,001", "Cautela"],
    ["Internações totais (I60–I69)", "Umidade relativa", "Serrana", "2,79",
     "1,23–6,34", "0,87–8,97", "51,6%", "91,1% (P83,6)", "<0,001", "Cautela"],
    ["Internações totais (I60–I69)", "Temperatura média", "Médio Paraíba", "1,28",
     "1,04–1,58", "0,97–1,69", "18,0 °C", "22,1 °C (P51,8)", "<0,001", "Cautela"],
    ["Internações totais (I60–I69)", "Umidade relativa", "Norte", "1,37",
     "1,03–1,83", "0,93–2,04", "85,2%", "77,5% (P48,2)", "0,002", "Cautela"],
    ["Internações totais (I60–I69)", "Umidade relativa", "Metropolitana II", "2,57",
     "1,60–4,12", "1,36–4,85", "51,4%", "74,8% (P27,8)", "0,016", "Cautela"],
    ["Óbitos I60–I64", "Temperatura média", "Médio Paraíba", "7,16",
     "3,02–16,97", "3,32–15,46", "30,4 °C", "24,1 °C (P74,6)", "0,020", "Cautela"],
    ["Internações totais (I60–I69)", "Temperatura média", "Noroeste", "2,24",
     "1,55–3,24", "1,09–4,61", "19,4 °C", "27,7 °C (P87,5)", "0,020", "Cautela"],
    ["Internações totais (I60–I69)", "Temperatura média", "Norte", "1,60",
     "0,82–3,13", "0,86–2,96", "17,3 °C", "27,1 °C (P89,4)", "<0,001", "Inconclusivo"],
    ["Internações totais (I60–I69)", "Umidade relativa", "Médio Paraíba", "1,25",
     "0,69–2,27", "0,64–2,47", "93,8%", "65,9% (P10,8)", "<0,001", "Inconclusivo"],
    ["Internações I60–I64", "Umidade relativa", "Metropolitana I", "1,22",
     "1,00–1,49", "1,00–1,48", "94,6%", "66,5% (P10,4)", "<0,001", "Inconclusivo"],
    ["Internações totais (I60–I69)", "Temperatura média", "Metropolitana I", "1,68",
     "0,92–3,08", "0,30–9,34", "30,8 °C", "24,3 °C (P59,4)", "0,002", "Inconclusivo"],
]

tbl = d.tables[0]
tbl_el = tbl._tbl
for tr in tbl_el.findall(qn("w:tr")):
    tbl_el.remove(tr)
grid = tbl_el.find(qn("w:tblGrid"))
if grid is not None:
    for gc in grid.findall(qn("w:gridCol")):
        grid.remove(gc)
    for _ in range(len(HEADER)):
        gc = grid.makeelement(qn("w:gridCol"), {})
        gc.set(qn("w:w"), "850")
        grid.append(gc)

def add_row(cells, header=False):
    tr = tbl_el.makeelement(qn("w:tr"), {})
    for txt in cells:
        tc = tr.makeelement(qn("w:tc"), {})
        p = tc.makeelement(qn("w:p"), {})
        r = p.makeelement(qn("w:r"), {})
        if header:
            rPr = r.makeelement(qn("w:rPr"), {})
            b = rPr.makeelement(qn("w:b"), {})
            rPr.append(b)
            r.append(rPr)
        t = r.makeelement(qn("w:t"), {})
        t.text = txt
        r.append(t)
        p.append(r)
        tc.append(p)
        tr.append(tc)
    tbl_el.append(tr)

add_row(HEADER, header=True)
for row in ROWS:
    add_row(row)

# ---------------------------------------------------------------------------
# 3. Figuras: substituir Figura 1 pelo forest e inserir Figura 2 (curvas)
# ---------------------------------------------------------------------------
def find_para_com_imagem():
    for p in d.paragraphs:
        if p._p.findall('.//' + qn('w:drawing')):
            return p
    return None

# substitui a primeira imagem (antiga Figura 1) pelo forest
p_img1 = find_para_com_imagem()
for r in list(p_img1._p.findall(qn('w:r'))):
    p_img1._p.remove(r)
run = p_img1.add_run()
run.add_picture(FOREST, width=Cm(14.98))

# insere a Figura 2 (curvas) logo após a legenda da Figura 1
p_legenda1 = d.paragraphs[154]
p_depois = None
# acha o parágrafo imediatamente posterior (índice 155) para inserir antes dele
p_antes = d.paragraphs[155]

img2 = p_antes.insert_paragraph_before()
r2 = img2.add_run()
r2.add_picture(CURVAS, width=Cm(11))
cap2 = p_antes.insert_paragraph_before(
    "Figura 2. Curvas de exposição-resposta cumulativas dos três achados "
    "robustos da Metropolitana I (temperatura média), com referência no MMT "
    "restrito ao intervalo P10–P90 e IC95% do modelo."
)

d.save(DOCX)
print("Manuscrito atualizado:", DOCX)
print("Tabela:", len(d.tables[0].rows), "x", len(d.tables[0].columns))
print("Imagens:", len(d.inline_shapes))
