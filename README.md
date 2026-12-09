# Balneabilidade PB

Site informativo (não oficial) que mostra se cada ponto de coleta do litoral da Paraíba está **próprio** ou **impróprio** para banho, com base nos relatórios semanais da SUDEMA. Projeto da Atividade Extensionista II (UNINTER) – ODS 6, 11 e 14.

## Estrutura

- `site/` – site estático (HTML, CSS e JavaScript puros, sem dependências). É a pasta que deve ser publicada.
- `site/data/boletim.json` – dados do boletim, gerado por `gerar_dados.py`.
- `gerar_dados.py` – transcrição dos pontos do Relatório 48/2026. Para atualizar, edite `BOLETIM` e `PAGINAS` com o boletim mais recente e rode `python gerar_dados.py`.
- `gerar_relatorio.py` – preenche o template do relatório de evidências (`5346078_Gabriel_evidencias.docx`).
- `fonte/` – PDF oficial usado como fonte (não precisa ir para o GitHub).

## Rodar localmente

```powershell
python -m http.server 8000 --directory site
```

Abra http://localhost:8000.

## Publicar no GitHub Pages

1. Crie um repositório (ex.: `balneabilidade-pb`) e envie o conteúdo da pasta `site/` na raiz, ou a pasta inteira.
2. Em **Settings → Pages**, escolha a branch `main` e a pasta `/ (root)` (ou `/site` se enviou tudo).
3. O link ficará como `https://SEU-USUARIO.github.io/balneabilidade-pb/`.

## Observações sobre os dados

- Os 61 pontos do boletim 48/2026 foram transcritos dos mapas do PDF e conferidos um a um (59 próprios, 2 impróprios).
- Os dados são de 30/03 a 01/04/2026. O site exibe um aviso quando passam de 14 dias da data prevista para o próximo relatório.
- Fonte oficial: https://sudema.pb.gov.br/qualidade-do-ambiente/relatorios-de-balneabilidade

## Mapa

O site mostra um mapa (Leaflet + OpenStreetMap) com um marcador por trecho de praia. O boletim da SUDEMA não traz coordenadas,
então as posições em `gerar_dados.py` (`COORDS`) são **aproximadas**: foram obtidas no OpenStreetMap (Nominatim) e conferidas no mapa.
Para os pontos impróprios, quando a rua foi localizada a menos de 1,5 km do trecho, o marcador usa a posição da rua (`COORDS_RUA`).
Sem internet, o mapa não carrega e a lista continua funcionando. © colaboradores do OpenStreetMap.
