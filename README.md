# Repositório de Prompts Jurídicos da JFCE

[![Publicar](https://github.com/inovajus-jfce/repositorio-prompts/actions/workflows/publish.yml/badge.svg)](https://github.com/inovajus-jfce/repositorio-prompts/actions/workflows/publish.yml)

**Site:** <https://inovajus-jfce.github.io/repositorio-prompts/>

Plataforma colaborativa de prompts validados para uso de inteligência artificial generativa no trabalho judicial e administrativo da Justiça Federal no Ceará.

Produto institucional do **Eixo III — Tecnologia e Inteligência Artificial** do INOVAJUS — Laboratório de Inovação da Justiça Federal no Ceará. Em conformidade com a Resolução CNJ nº 615/2025 e com a LGPD.

## O que está aqui

```
mkdocs-skeleton/
├── mkdocs.yml                    # Configuração do site
├── requirements.txt              # Dependências Python (mkdocs-material)
├── docs/
│   ├── index.md                  # Página inicial
│   ├── assets/                   # CSS institucional + recursos visuais
│   ├── sobre/                    # Apresentação, política, taxonomia, conformidade
│   ├── por-materia/              # Listagens por matéria (gerado pelo script)
│   ├── por-funcao/               # Listagens por função (gerado pelo script)
│   ├── prompts/                  # Fichas individuais (gerado pelo script)
│   ├── acervo/                   # Acervo geral (gerado pelo script)
│   └── metricas.md               # Indicadores mensais
├── scripts/
│   └── gerar_fichas.py           # Gera fichas e índices a partir do catálogo
└── .github/workflows/publish.yml # CI: regera fichas e publica no GitHub Pages
```

## Setup local

Pré-requisito: Python 3.10 ou superior.

```bash
# 1. Clonar o repositório (após criação no GitHub)
git clone https://github.com/inovajus-jfce/repositorio-prompts.git
cd repositorio-prompts

# 2. Criar ambiente virtual
python3 -m venv .venv
source .venv/bin/activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Regenerar fichas a partir do catálogo institucional
python scripts/gerar_fichas.py

# 5. Servir localmente em http://localhost:8000
mkdocs serve

# 6. (Opcional) Construir o site estático em ./site para inspeção
mkdocs build
```

## Publicação

Toda *push* para a branch `main` aciona o workflow `.github/workflows/publish.yml`, que:

1. Instala dependências
2. Roda `python scripts/gerar_fichas.py` para regenerar as fichas a partir do catálogo
3. Roda `mkdocs gh-deploy --force` para publicar em GitHub Pages

O site fica em <https://inovajus-jfce.github.io/repositorio-prompts/>.

## Como adicionar um prompt novo

A fonte canônica do acervo é o catálogo institucional consolidado em `frente4-institucionalizacao/repositorio-prompts/catalogo-inicial-20-prompts-v1.md` do repositório-mãe do Eixo III. Para adicionar uma ficha:

1. Edite o catálogo institucional, adicionando a nova entrada conforme o template oficial (item 6 da [Taxonomia](docs/sobre/taxonomia.md))
2. Atribua identificador `PR-AAAA-NNN` único, não reaproveitado
3. Faça commit no repositório-mãe e copie a versão atualizada do catálogo para este repo
4. O CI roda `gerar_fichas.py` automaticamente e publica

Submissões externas (servidores e parceiros) chegam pelo formulário institucional descrito em [Como submeter](docs/sobre/como-submeter.md).

## Decisão arquitetural

Plataforma escolhida conforme **ADR-0001** do Eixo III — `inovajus-eixo3/docs/decisoes/0001-plataforma-do-repositorio-de-prompts.md`. Resumo: MkDocs Material em GitHub Pages, com submissão externa via formulário institucional, custo zero, versionamento Git nativo, conformidade LGPD/Res. CNJ 615/2025 por design.

## Licença e atribuição

Conteúdo aberto para uso, adaptação e redistribuição **dentro do Poder Judiciário brasileiro**, com citação de origem (JFCE — INOVAJUS — Eixo III) e referência ao identificador da ficha.

Para uso por terceiros fora do Poder Judiciário, comunique a Coordenação do Eixo III pelos canais institucionais da JFCE.

---

*Coordenação do Eixo III — INOVAJUS — Justiça Federal no Ceará — maio de 2026.*
