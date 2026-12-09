"""Gera site/data/boletim.json a partir da transcrição do Relatório de Balneabilidade
SUDEMA nº 13/2026 (amostragem 30/03/2026 a 01/04/2026).

Os pontos foram transcritos manualmente das páginas-mapa do PDF oficial
(fonte/boletim13_2026.pdf). P = própria, I = imprópria.
Para atualizar: edite BOLETIM e PAGINAS abaixo com o boletim mais recente e rode:
    python gerar_dados.py
"""
import json, os

BOLETIM = {
    "numero": "13/2026",
    "amostragem_inicio": "2026-03-30",
    "amostragem_fim": "2026-04-01",
    "proximo_relatorio": "2026-04-10",
    "fonte_nome": "SUDEMA – Relatório de Balneabilidade 13/2026",
    "fonte_url": "https://sudema.pb.gov.br/qualidade-do-ambiente/relatorios-de-balneabilidade/2026",
    "pontos_anunciados": 62,
}

# (página do PDF, município, praia(s), [(local do ponto, P/I), ...])
PAGINAS = [
    (2, "Mataraca", "Barra do Guajú", [("Divisa RN/PB", "P")]),
    (3, "Mataraca", "Pavuna", [("Lagoa da Pavuna", "P")]),
    (4, "Mataraca", "Baleia e Barra de Camaratuba", [("Rua Valfredo Medeiro", "P"), ("Foz do Rio Camaratuba", "P")]),
    (5, "Baía da Traição", "Tambá e Praia do Forte", [("PB-008", "P"), ("Rua Matias Freire", "P")]),
    (6, "Baía da Traição", "Baía da Traição, Trincheiras e Acajutibiró",
        [("Final da Rua Osvaldo Trigueiro", "P"), ("Próximo à Barreira de Corais da Praia de Baía da Traição", "P"), ("Rua da Prainha", "P")]),
    (7, "Rio Tinto", "Barra de Mamanguape e Praia de Campina", [("Rua Pôr do Sol", "P"), ("PB 008", "P")]),
    (8, "Rio Tinto", "Praia de Oiteiro", [("PB 008", "P")]),
    (9, "Lucena", "Bonsucesso e Lucena", [("Rua Mariano de Souza Falcão", "P"), ("Rua Otávio M. Falcão", "P")]),
    (10, "Lucena", "Ponta de Lucena", [("Rua Eugênio de Souza Falcão", "P")]),
    (11, "Lucena", "Gameleira e Fagundes", [("Rua Porfírio Guedes Lucena", "P"), ("Rua Gilberto da São Patrício", "P")]),
    (12, "Lucena", "Costinha", [("Rua Santo Antônio", "P")]),
    (13, "Cabedelo", "Miramar, Ponta de Mato e Formosa",
        [("Rua da Onda", "P"), ("Avenida Oceano Atlântico", "P"), ("Rua Joarez Távora", "P")]),
    (14, "Cabedelo", "Areia Dourada e Camboinha", [("Rua Zilda Pessoa Barredo", "P"), ("Rua Maria Fernandes Viana", "P")]),
    (15, "Cabedelo", "Poço e Ponta de Campina", [("Rua Santa Cavalcante", "P"), ("Rua Henrique Siqueira", "P")]),
    (16, "Cabedelo", "Intermares", [("Avenida Mar Vermelho", "P")]),
    (17, "João Pessoa", "Bessa I e Bessa", [("Avenida Arthur Monteiro de Paiva", "P"), ("Rua Severino Nicolau de Melo", "P")]),
    (18, "João Pessoa", "Bessa II", [("Rua Antônio Batista de Araújo", "P")]),
    (19, "João Pessoa", "Manaíra e Tambaú",
        [("Avenida João Maurício", "P"), ("Avenida Manoel Moraes", "P"), ("Rua Geraldo Costa", "P"),
         ("Avenida Senador Ruy Carneiro", "I"), ("Rua José Augusto Trindade", "P")]),
    (20, "João Pessoa", "Cabo Branco",
        [("Avenida Monsenhor Odilon Coutinho", "P"), ("Avenida Cabo Branco (trecho norte)", "P"),
         ("Rua Áurea", "P"), ("Avenida Cabo Branco (trecho sul)", "P")]),
    (21, "João Pessoa", "Seixas", [("Rua do Pescadores", "P"), ("Rua das Jangadas", "P")]),
    (22, "João Pessoa", "Penha", [("Rua Ver. Mario Torres de Andrade", "P"), ("Avenida Praia dos Pescadores", "P")]),
    (23, "João Pessoa", "Jacarapé e Sol", [("Rua Manoel Cândido Soares", "P"), ("Rua Francisca Edite Fernandes Moreira", "I")]),
    (24, "João Pessoa", "Barra do Gramame", [("Rua Gutemberg de Souza", "P")]),
    (25, "Conde", "Amor e Jacumã", [("Acesso à Praia do Amor", "P"), ("Rua Dez de Janeiro Balneário", "P")]),
    (26, "Conde", "Carapibús e Tabatinga", [("Avenida Beira Mar", "P"), ("Avenida Tabatinga I", "P")]),
    (27, "Conde", "Coqueirinho", [("Estrada para Coqueirinho", "P")]),
    (28, "Conde", "Tambaba", [("Pedra do Coqueiro de Tambaba", "P")]),
    (29, "Conde", "Barra do Graú", [("Avenida Rio Paraíba", "P")]),
    (30, "Pitimbú", "Bela", [("Avenida Oceano Atlântico", "P")]),
    (31, "Pitimbú", "Barra do Abiaí", [("Rio Abiaí", "P")]),
    (32, "Pitimbú", "Pitimbú, Maceió e Guarita",
        [("Rua da Paz", "P"), ("Avenida Beira Mar (trecho norte)", "I"), ("Avenida Beira Mar (trecho sul)", "P")]),
    (33, "Pitimbú", "Azul/Santa Rita e Coqueiros", [("Avenida Antônio Tavares", "P"), ("Rua da Praia", "P")]),
    (34, "Pitimbú", "Ponta dos Coqueiros e Acaú/Pontinha", [("Rua Almirante Tamandaré", "P"), ("Rua Projetada 5", "P")]),
]

# Ordem geográfica aproximada, de norte a sul
ORDEM_MUNICIPIOS = ["Mataraca", "Baía da Traição", "Rio Tinto", "Lucena", "Cabedelo", "João Pessoa", "Conde", "Pitimbú"]

pontos = []
for pag, mun, praia, locais in PAGINAS:
    for local, st in locais:
        pontos.append({
            "municipio": mun,
            "praia": praia,
            "local": local,
            "status": "propria" if st == "P" else "impropria",
            "pagina_pdf": pag,
        })

dados = {"boletim": BOLETIM, "ordem_municipios": ORDEM_MUNICIPIOS, "pontos": pontos}
destino = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site", "data")
os.makedirs(destino, exist_ok=True)
with open(os.path.join(destino, "boletim.json"), "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=1)

imp = sum(p["status"] == "impropria" for p in pontos)
print(f"{len(pontos)} pontos ({len(pontos) - imp} próprios, {imp} impróprios); anunciados: {BOLETIM['pontos_anunciados']}")
