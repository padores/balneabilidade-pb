"""Preenche o template RETIFICADO_Atividade_Extensionista_II_Evidencias.docx com os dados do projeto.
Campos que dependem de evidências reais (links, prints, fotos) ficam marcados como [PENDENTE ...] em amarelo."""
import copy, os, sys
import docx
from docx.enum.text import WD_COLOR_INDEX
from docx.shared import Pt

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = r"C:\Users\pedro\Downloads\RETIFICADO_Atividade_Extensionista_II_Evidencias.docx"
SAIDA = os.path.join(HERE, "5346078_Gabriel_evidencias.docx")

d = docx.Document(TEMPLATE)
P = d.paragraphs  # lista congelada com os índices originais
T0, T1, T2, T3 = d.tables


def remover(par):
    par._element.getparent().remove(par._element)


def set_text(par, texto):
    """Troca o texto mantendo a formatação do primeiro run."""
    runs = par.runs
    if not runs:
        par.add_run(texto)
        return
    runs[0].text = texto
    for r in runs[1:]:
        r._element.getparent().remove(r._element)
    runs[0].italic = False
    runs[0].font.color.rgb = None


def add_after(ref, texto, modelo=None, bold=False):
    """Insere um parágrafo após 'ref' copiando a formatação de 'modelo'."""
    base = modelo if modelo is not None else ref
    novo = copy.deepcopy(base._element)
    ref._element.addnext(novo)
    par = docx.text.paragraph.Paragraph(novo, ref._parent)
    set_text(par, texto)
    for r in par.runs:
        r.bold = bold
    return par


def pendente(par, texto):
    """Acrescenta ao parágrafo um trecho amarelo que o aluno precisa completar."""
    r = par.add_run(texto)
    r.font.highlight_color = WD_COLOR_INDEX.YELLOW
    r.bold = True
    return r


def celula(cell, texto):
    p = cell.paragraphs[0]
    if p.runs:
        set_text(p, texto)
    else:
        p.add_run(texto)


# ---- Identificação ----------------------------------------------------------
celula(T0.rows[1].cells[0], "Tecnologia em Análise e Desenvolvimento de Sistemas (CST)")
celula(T1.rows[1].cells[0], "Gabriel Pedrosa Melo")
celula(T1.rows[1].cells[1], "5346078")
set_text(P[15], "Profa. Dra. Mariane Gavioli Bergamini Fernandes")

# ---- Metodologia / cronograma ----------------------------------------------
tarefas = [
    ("Definição do problema, do escopo e dos ODS (6, 11 e 14)", "2 dias"),
    ("Levantamento das fontes de dados da SUDEMA e análise do formato dos boletins", "3 dias"),
    ("Extração e conferência dos pontos de coleta do Relatório de Balneabilidade 13/2026", "3 dias"),
    ("Levantamento de requisitos funcionais e não funcionais (incluindo acessibilidade)", "2 dias"),
    ("Projeto da interface (wireframe, UX e aplicação do Desenho Universal)", "3 dias"),
    ("Estruturação dos dados em JSON e criação do script de geração", "2 dias"),
    ("Desenvolvimento do site (busca, filtros, resumo e aviso de dados desatualizados)", "5 dias"),
    ("Implementação de recursos de acessibilidade (tamanho do texto, alto contraste, teclado)", "2 dias"),
    ("Testes funcionais, de usabilidade e de acessibilidade", "3 dias"),
    ("Publicação do site e do código-fonte (GitHub)", "1 dia"),
    ("Aplicação junto à comunidade e coleta de feedback por formulário", "7 dias"),
    ("Análise do feedback e ajustes finais", "3 dias"),
    ("Gravação do vídeo, documentação e redação do relatório final", "4 dias"),
]
# usa as linhas 1..N existentes como molde e remove as que sobrarem
linhas = T3.rows
for i, (desc, dur) in enumerate(tarefas, start=1):
    if i < len(linhas):
        c = linhas[i].cells
    else:
        nova = copy.deepcopy(linhas[1]._tr)
        T3._tbl.append(nova)
        c = T3.rows[i].cells
    celula(c[0], str(i)); celula(c[1], desc); celula(c[2], dur)
for r in list(T3.rows)[len(tarefas) + 1:]:
    T3._tbl.remove(r._tr)

set_text(P[18], "Cronograma sequencial do projeto \"Balneabilidade PB\" (site informativo sobre as condições de banho nas praias da Paraíba), "
                "com duração total de " + str(sum(int(t[1].split()[0]) for t in tarefas)) + " dias.")
set_text(P[22], "Cronograma sequencial:")

# ---- Resultados esperados ---------------------------------------------------
corpo = P[25]
set_text(corpo, "Projeto: Balneabilidade PB, site informativo, acessível e responsivo que permite ao banhista consultar se cada ponto de coleta do "
                "litoral paraibano está próprio ou impróprio para banho, com base nos relatórios oficiais da SUDEMA. O relatório 13/2026 "
                "(coletas de 30/03 a 01/04/2026) traz 61 pontos nas praias de oito municípios, dos quais 58 próprios e 3 impróprios. "
                "O site reúne busca por praia, filtro por município e por situação, resumo geral, explicação da regra dos 100 metros, canais de denúncia "
                "da Ouvidoria da SUDEMA e um aviso automático quando os dados ficam desatualizados. Também oferece aumento do texto, alto contraste e "
                "navegação por teclado, em linha com os princípios do Desenho Universal.")
a = add_after(corpo, "1) Comprovação do desenvolvimento do projeto", modelo=corpo, bold=True)
b = add_after(a, "Vídeo de apresentação (até 5 minutos): ", modelo=corpo)
pendente(b, "[PENDENTE: gravar o vídeo, se apresentar e colar aqui o link]")
c = add_after(b, "Código-fonte (GitHub): ", modelo=corpo)
pendente(c, "[PENDENTE: publicar a pasta Balneabilidade/site em um repositório e colar aqui o link]")
e = add_after(c, "Site em funcionamento: ", modelo=corpo)
pendente(e, "[PENDENTE: colar aqui o link do site publicado, ex.: GitHub Pages]")
f = add_after(e, "Fonte dos dados: SUDEMA, Relatório de Balneabilidade 13/2026 (arquivo PDF oficial), cujos pontos foram transcritos dos mapas e "
                 "conferidos um a um. O script gerar_dados.py regenera o arquivo de dados a cada novo boletim.", modelo=corpo)
g = add_after(f, "2) Comprovação da aplicação na comunidade local (alternativa III – feedback e fluxo de acessos)", modelo=corpo, bold=True)
h = add_after(g, "Público: banhistas, moradores e turistas dos municípios litorâneos da Paraíba. Forma de aplicação: remota, por link do site compartilhado "
                 "em grupos de mensagens e redes sociais, seguido de formulário de feedback.", modelo=corpo)
i = add_after(h, "Prints do feedback recebido (mensagens ou Google Forms): ", modelo=corpo)
pendente(i, "[PENDENTE: inserir prints dos depoimentos/respostas do formulário]")
j = add_after(i, "Prints do fluxo de acessos (nome dos usuários, data e horário): ", modelo=corpo)
pendente(j, "[PENDENTE: inserir prints dos acessos/respondentes]")

# remove instruções do template (Resultados)
for idx in (26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36):
    remover(P[idx])

# ---- Considerações finais ---------------------------------------------------
set_text(P[41], "1) Os dados públicos nem sempre são abertos. A SUDEMA divulga a balneabilidade apenas em PDF semanal, em formato de mapas, sem API nem planilha. "
         "Foi preciso extrair e conferir manualmente cada ponto de coleta, o que mostrou a importância de dados abertos e de um processo simples para atualizar a base.")
q2 = add_after(P[41], "2) Informação de saúde exige cuidado com a validade. Como o resultado muda a cada semana e vale só para 100 metros ao redor do ponto, o site "
          "mostra a data da coleta e avisa quando os dados estão antigos, em vez de passar uma falsa sensação de segurança.")
q3 = add_after(q2, "3) Acessibilidade deve entrar desde o projeto. A situação nunca é indicada só por cor (há texto e símbolo), o texto pode ser ampliado, "
          "há modo de alto contraste e o uso por teclado e leitor de tela foi considerado, aplicando o Desenho Universal.", modelo=P[41])
p4 = add_after(q3, "Dificuldade principal: a leitura automática do boletim falhou porque o arquivo é grande e as informações estão em imagens. "
          "A solução foi renderizar as páginas e conferir visualmente cada ponto.", modelo=P[41])
for idx in (42, 43, 44):
    remover(P[idx])

# ---- Referências (ABNT) -----------------------------------------------------
ref_t = add_after(p4, "Referências", modelo=P[39], bold=True)
refs = [
    "BRASIL. Ministério da Educação. Conselho Nacional de Educação. Câmara de Educação Superior. Resolução CNE/CES nº 7, de 18 de dezembro de 2018. "
    "Estabelece as Diretrizes para a Extensão na Educação Superior Brasileira. Brasília, DF, 2018.",
    "ORGANIZAÇÃO DAS NAÇÕES UNIDAS. Objetivos de Desenvolvimento Sustentável. Nova York: ONU, 2015.",
    "PARAÍBA. Superintendência de Administração do Meio Ambiente (SUDEMA). Relatório de Balneabilidade 13/2026: período de amostragem 30/03/2026 a 01/04/2026. "
    "João Pessoa: SUDEMA, 2026. Disponível em: https://sudema.pb.gov.br/qualidade-do-ambiente/relatorios-de-balneabilidade/2026. Acesso em: 9 dez. 2026.",
    "",
]
refs[3] = ("CENTRO UNIVERSITÁRIO INTERNACIONAL UNINTER. Escola Superior Politécnica. Roteiro da Atividade Extensionista II. Curitiba: UNINTER, [s.d.].")
ult = ref_t
for r in refs:
    ult = add_after(ult, r, modelo=P[41])

# remove parágrafos de instrução restantes
for idx in (4, 5, 6, 9, 10, 11, 12, 19, 20):
    pass  # os índices 4, 9 e 15 são os campos de preenchimento; tratados abaixo
for idx in (4, 5, 6, 9, 10, 11, 12, 19, 20):
    remover(P[idx])

d.save(SAIDA)
print("Salvo em", SAIDA)
