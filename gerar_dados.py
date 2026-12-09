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

# Coordenadas aproximadas (lat, lon) de cada trecho de praia, obtidas no OpenStreetMap (Nominatim) e conferidas no mapa.
# O boletim da SUDEMA não traz coordenadas: o mapa do site mostra a posição APROXIMADA do trecho, não o ponto exato de coleta.
COORDS = {
    ("Mataraca", "Barra do Guajú"): (-6.4900, -34.9770),   # estimada: divisa RN/PB
    ("Mataraca", "Pavuna"): (-6.5522, -34.9664),
    ("Mataraca", "Baleia e Barra de Camaratuba"): (-6.5938, -34.9662),
    ("Baía da Traição", "Tambá e Praia do Forte"): (-6.6782, -34.9486),
    ("Baía da Traição", "Baía da Traição, Trincheiras e Acajutibiró"): (-6.6280, -34.9630),
    ("Rio Tinto", "Barra de Mamanguape e Praia de Campina"): (-6.7790, -34.9177),
    ("Rio Tinto", "Praia de Oiteiro"): (-6.8470, -34.9061),
    ("Lucena", "Bonsucesso e Lucena"): (-6.8739, -34.8950),
    ("Lucena", "Ponta de Lucena"): (-6.9095, -34.8580),
    ("Lucena", "Gameleira e Fagundes"): (-6.9243, -34.8647),
    ("Lucena", "Costinha"): (-6.9645, -34.8552),
    ("Cabedelo", "Miramar, Ponta de Mato e Formosa"): (-6.9653, -34.8336),
    ("Cabedelo", "Areia Dourada e Camboinha"): (-6.9914, -34.8271),
    ("Cabedelo", "Poço e Ponta de Campina"): (-7.0202, -34.8294),
    ("Cabedelo", "Intermares"): (-7.0466, -34.8413),
    ("João Pessoa", "Bessa I e Bessa"): (-7.0767, -34.8297),
    ("João Pessoa", "Bessa II"): (-7.0632, -34.8405),
    ("João Pessoa", "Manaíra e Tambaú"): (-7.1098, -34.8258),
    ("João Pessoa", "Cabo Branco"): (-7.1329, -34.8207),
    ("João Pessoa", "Seixas"): (-7.1540, -34.7935),
    ("João Pessoa", "Penha"): (-7.1690, -34.7959),
    ("João Pessoa", "Jacarapé e Sol"): (-7.1913, -34.7948),
    ("João Pessoa", "Barra do Gramame"): (-7.2188, -34.8118),
    ("Conde", "Amor e Jacumã"): (-7.2674, -34.8039),
    ("Conde", "Carapibús e Tabatinga"): (-7.2994, -34.7991),
    ("Conde", "Coqueirinho"): (-7.3298, -34.7954),
    ("Conde", "Tambaba"): (-7.3651, -34.7982),
    ("Conde", "Barra do Graú"): (-7.3840, -34.8026),
    ("Pitimbú", "Bela"): (-7.4027, -34.8050),
    ("Pitimbú", "Barra do Abiaí"): (-7.4427, -34.8104),
    ("Pitimbú", "Pitimbú, Maceió e Guarita"): (-7.4743, -34.8065),
    ("Pitimbú", "Azul/Santa Rita e Coqueiros"): (-7.5221, -34.8157),
    ("Pitimbú", "Ponta dos Coqueiros e Acaú/Pontinha"): (-7.5428, -34.8233),
}
# Ruas dos pontos impróprios localizadas no OpenStreetMap a menos de 1,5 km do trecho (posição por rua, ainda aproximada)
COORDS_RUA = {
    ("João Pessoa", "Avenida Senador Ruy Carneiro"): (-7.1137, -34.8313),
    ("Pitimbú", "Avenida Beira Mar (trecho norte)"): (-7.4828, -34.8128),
}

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
        rua = COORDS_RUA.get((mun, local))
        lat, lon = rua or COORDS[(mun, praia)]
        pontos[-1].update({"lat": lat, "lon": lon, "posicao": "rua" if rua else "praia"})

dados = {"boletim": BOLETIM, "ordem_municipios": ORDEM_MUNICIPIOS, "pontos": pontos}
destino = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site", "data")
os.makedirs(destino, exist_ok=True)
with open(os.path.join(destino, "boletim.json"), "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=1)

imp = sum(p["status"] == "impropria" for p in pontos)
print(f"{len(pontos)} pontos ({len(pontos) - imp} próprios, {imp} impróprios); anunciados: {BOLETIM['pontos_anunciados']}")
