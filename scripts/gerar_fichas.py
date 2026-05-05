#!/usr/bin/env python3
"""
Gera as fichas individuais e os índices do Repositório de Prompts a partir do
catálogo institucional consolidado.

Entrada
-------
frente4-institucionalizacao/repositorio-prompts/catalogo-inicial-20-prompts-v1.md

Saída
-----
mkdocs-skeleton/docs/prompts/PR-2026-NNN.md     (uma ficha por prompt)
mkdocs-skeleton/docs/por-materia/<slug>.md       (uma página por matéria)
mkdocs-skeleton/docs/por-funcao/<slug>.md        (uma página por função)
mkdocs-skeleton/docs/por-materia/index.md
mkdocs-skeleton/docs/por-funcao/index.md
mkdocs-skeleton/docs/acervo/index.md

Uso
---
    python3 scripts/gerar_fichas.py

O script é idempotente — pode rodar quantas vezes quiser. Sobrescreve.
"""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
# O catalogo vive ao lado do script — assim o repo no GitHub e auto-suficiente
# (a copia institucional, fonte da verdade, fica no workspace-mae do Eixo III).
CATALOGO = ROOT / "scripts" / "catalogo-inicial.md"
if not CATALOGO.exists():
    # Fallback para execucao a partir do workspace-mae (uso local do coordenador)
    CATALOGO = ROOT.parent / "catalogo-inicial-20-prompts-v1.md"

MATERIAS = {
    "MAT.PREV": ("previdenciario", "Previdenciário"),
    "MAT.TRIB": ("tributario", "Tributário"),
    "MAT.ADM": ("administrativo", "Administrativo"),
    "MAT.CIVEL": ("civel", "Cível federal"),
    "MAT.CRIM": ("criminal", "Criminal federal"),
    "MAT.AMBIENTAL": ("ambiental", "Ambiental"),
    "MAT.SAUDE": ("saude", "Saúde"),
    "MAT.GESTAO": ("gestao", "Gestão e administração interna"),
    "MAT.GERAL": ("geral", "Geral / transversal"),
}

FUNCOES = {
    "FN.RESUMO": ("resumo", "Resumo / síntese"),
    "FN.EXTRACAO": ("extracao", "Extração de dados"),
    "FN.CLASSIFICACAO": ("classificacao", "Classificação / triagem"),
    "FN.MINUTA": ("minuta", "Minuta de texto judicial"),
    "FN.OFICIO": ("oficio", "Comunicação administrativa"),
    "FN.PESQUISA": ("pesquisa", "Pesquisa / análise"),
    "FN.REVISAO": ("revisao", "Revisão / verificação"),
    "FN.CONVERSAO": ("conversao", "Conversão de formato"),
    "FN.DIDATICA": ("didatica", "Apoio didático"),
}

DESCRICAO_MATERIAS = {
    "MAT.PREV": (
        "Aposentadorias, BPC, auxílios e perícias previdenciárias. "
        "Inclui subcategorias como MAT.PREV.RURAL, MAT.PREV.BPC e MAT.PREV.PERICIA, "
        "que aparecem aqui no índice da matéria."
    ),
    "MAT.TRIB": "Execução fiscal, ações tributárias, contribuições.",
    "MAT.ADM": "Servidor público federal, concursos, atos administrativos.",
    "MAT.CIVEL": "Indenizações, contratos e competência cível federal residual.",
    "MAT.CRIM": "Ações penais e medidas cautelares de competência federal.",
    "MAT.AMBIENTAL": "Ações civis públicas ambientais, ICMBio, IBAMA.",
    "MAT.SAUDE": "Medicamentos, procedimentos, BPC saúde.",
    "MAT.GESTAO": "Comunicação institucional, indicadores, RH e contratos da própria unidade.",
    "MAT.GERAL": "Prompts úteis em qualquer matéria — pesquisa, redação, revisão, conversão.",
}

DESCRICAO_FUNCOES = {
    "FN.RESUMO": "Reduz documento longo a síntese estruturada.",
    "FN.EXTRACAO": "Extrai campos específicos para JSON ou tabela.",
    "FN.CLASSIFICACAO": "Atribui categoria a um item conforme regras.",
    "FN.MINUTA": "Redige minuta de despacho, decisão ou outra peça, com supervisão humana obrigatória.",
    "FN.OFICIO": "Redige ofício, e-mail ou comunicado institucional.",
    "FN.PESQUISA": "Estrutura raciocínio jurídico ou levantamento de tese.",
    "FN.REVISAO": "Revisa documento existente sob critérios.",
    "FN.CONVERSAO": "Transforma texto livre em estrutura (planilha, JSON, tabela).",
    "FN.DIDATICA": "Explica conceito ou gera exemplo para capacitação.",
}

LABEL_RISCO = {
    "baixo": ("Risco baixo", "badge-risco-baixo"),
    "medio": ("Risco médio", "badge-risco-medio"),
    "médio": ("Risco médio", "badge-risco-medio"),
    "alto": ("Risco alto", "badge-risco-alto"),
}

LABEL_SUPERVISAO = {
    "leitura": "Supervisão: leitura",
    "revisao_critica": "Supervisão: revisão crítica",
    "revisao_dupla": "Supervisão: revisão dupla",
}


@dataclass
class Prompt:
    pid: str
    titulo: str
    materia_full: str
    funcao_full: str
    tags: list[str]
    classificacao_risco: str
    nivel_supervisao: str
    publico_alvo: list[str]
    status: str
    sintese: str
    secoes: dict[str, str] = field(default_factory=dict)

    @property
    def materia_root(self) -> str:
        # MAT.PREV.PERICIA -> MAT.PREV
        partes = self.materia_full.split(".")
        return ".".join(partes[:2])

    @property
    def funcao(self) -> str:
        return self.funcao_full

    @property
    def materia_label(self) -> str:
        return MATERIAS[self.materia_root][1]

    @property
    def funcao_label(self) -> str:
        return FUNCOES[self.funcao_full][1]

    @property
    def materia_slug(self) -> str:
        return MATERIAS[self.materia_root][0]

    @property
    def funcao_slug(self) -> str:
        return FUNCOES[self.funcao_full][0]


# ---------------------------------------------------------------------------
# Parsing do catálogo
# ---------------------------------------------------------------------------


def parse_catalogo(texto: str) -> list[Prompt]:
    """Faz o parse de cada bloco `## PR-2026-NNN — Título` em um Prompt."""
    blocos = re.split(r"^## (PR-\d{4}-\d{3}) — (.+?)$", texto, flags=re.MULTILINE)
    prompts: list[Prompt] = []
    # blocos = [pre, pid1, titulo1, conteudo1, pid2, titulo2, conteudo2, ...]
    for i in range(1, len(blocos), 3):
        pid = blocos[i].strip()
        titulo = blocos[i + 1].strip()
        conteudo = blocos[i + 2]
        prompt = parse_prompt(pid, titulo, conteudo)
        prompts.append(prompt)
    return prompts


def parse_prompt(pid: str, titulo: str, conteudo: str) -> Prompt:
    """Extrai metadados YAML, síntese e seções ### de um bloco de prompt."""
    # 1. YAML metadata
    m = re.search(r"```yaml\n(.*?)\n```", conteudo, re.DOTALL)
    meta = {}
    if m:
        for linha in m.group(1).splitlines():
            if ":" not in linha:
                continue
            chave, _, valor = linha.partition(":")
            chave = chave.strip()
            valor = valor.strip().strip('"')
            if valor.startswith("[") and valor.endswith("]"):
                itens = [x.strip().strip('"') for x in valor[1:-1].split(",") if x.strip()]
                meta[chave] = itens
            else:
                meta[chave] = valor

    # 2. Síntese (primeiro bloco `> ...` após o YAML)
    sintese = ""
    for linha in conteudo[m.end():].splitlines() if m else conteudo.splitlines():
        s = linha.strip()
        if s.startswith(">"):
            sintese = s.lstrip("> ").strip()
            break

    # 3. Seções
    secoes_re = re.findall(
        r"### (.+?)\n(.*?)(?=\n### |\n---|\Z)",
        conteudo,
        re.DOTALL,
    )
    secoes = {nome.strip(): corpo.strip() for nome, corpo in secoes_re}

    return Prompt(
        pid=pid,
        titulo=titulo,
        materia_full=meta.get("materia", "MAT.GERAL"),
        funcao_full=meta.get("funcao", "FN.RESUMO"),
        tags=meta.get("tags", []) if isinstance(meta.get("tags"), list) else [],
        classificacao_risco=meta.get("classificacao_risco", "baixo"),
        nivel_supervisao=meta.get("nivel_supervisao", "leitura"),
        publico_alvo=meta.get("publico_alvo", []) if isinstance(meta.get("publico_alvo"), list) else [],
        status=meta.get("status", "ativo"),
        sintese=sintese,
        secoes=secoes,
    )


# ---------------------------------------------------------------------------
# Renderização das fichas individuais
# ---------------------------------------------------------------------------


def badges(prompt: Prompt) -> str:
    risco_label, risco_class = LABEL_RISCO.get(
        prompt.classificacao_risco.lower(), ("Risco —", "")
    )
    sup_label = LABEL_SUPERVISAO.get(prompt.nivel_supervisao.lower(), "Supervisão —")
    return (
        f'<span class="badge-risco {risco_class}">{risco_label}</span>'
        f'<span class="badge-supervisao">{sup_label}</span>'
    )


def render_ficha(prompt: Prompt) -> str:
    tags_yaml = "\n  - ".join(prompt.tags) if prompt.tags else ""
    tags_block = f"  - {tags_yaml}\n" if tags_yaml else ""
    publico = ", ".join(prompt.publico_alvo) if prompt.publico_alvo else "—"

    secs = prompt.secoes

    quando_usar = secs.get("Quando usar", "")
    quando_nao_usar = secs.get("Quando NÃO usar", "")
    prompt_completo = secs.get("Prompt completo", "")
    parametros = secs.get("Parâmetros", "")
    cuidados = ""
    for k, v in secs.items():
        if k.lower().startswith("cuidados"):
            cuidados = v
            break
    conformidade = secs.get("Conformidade", "")

    # Etapas (PR-2026-009 tem etapas 1 e 2)
    etapas = []
    for k, v in secs.items():
        if k.lower().startswith("prompt — etapa") or k.lower().startswith("prompt - etapa"):
            etapas.append((k, v))

    partes: list[str] = []

    # Frontmatter
    partes.append("---")
    partes.append(f"title: {prompt.pid} — {prompt.titulo}")
    partes.append(f"description: {prompt.sintese}")
    partes.append("tags:")
    partes.append(f"  - {prompt.materia_full}")
    partes.append(f"  - {prompt.funcao_full}")
    partes.append(f"  - risco-{prompt.classificacao_risco}")
    for tag in prompt.tags:
        partes.append(f"  - {tag}")
    partes.append("---")
    partes.append("")

    # Cabeçalho
    partes.append(f"# {prompt.pid} — {prompt.titulo}")
    partes.append("")
    partes.append(badges(prompt))
    partes.append("")
    partes.append(f"> {prompt.sintese}")
    partes.append("")

    # Tabela de metadados
    partes.append("## Identificação")
    partes.append("")
    partes.append("| Campo | Valor |")
    partes.append("|---|---|")
    partes.append(f"| ID | `{prompt.pid}` |")
    partes.append(
        f"| Matéria | [{prompt.materia_label}](../por-materia/{prompt.materia_slug}.md) "
        f"(`{prompt.materia_full}`) |"
    )
    partes.append(
        f"| Função | [{prompt.funcao_label}](../por-funcao/{prompt.funcao_slug}.md) "
        f"(`{prompt.funcao_full}`) |"
    )
    partes.append(f"| Classificação de risco | **{prompt.classificacao_risco}** |")
    partes.append(f"| Nível de supervisão | **{prompt.nivel_supervisao}** |")
    partes.append(f"| Público-alvo | {publico} |")
    partes.append(f"| Status | `{prompt.status}` |")
    if prompt.tags:
        tags_str = ", ".join(f"`{t}`" for t in prompt.tags)
        partes.append(f"| Tags | {tags_str} |")
    partes.append("")

    # Quando usar
    if quando_usar:
        partes.append("## Quando usar")
        partes.append("")
        partes.append(quando_usar)
        partes.append("")

    # Quando NÃO usar
    if quando_nao_usar:
        partes.append("## Quando NÃO usar")
        partes.append("")
        partes.append(quando_nao_usar)
        partes.append("")
    else:
        partes.append("## Quando NÃO usar")
        partes.append("")
        partes.append(
            "_Sem ressalva específica registrada nesta versão da ficha. "
            "As [Regras de Ouro](../sobre/conformidade.md) sempre se aplicam._"
        )
        partes.append("")

    # Prompt completo (ou etapas)
    if etapas:
        partes.append("## Prompt completo (em etapas)")
        partes.append("")
        for nome, corpo in etapas:
            partes.append(f"### {nome}")
            partes.append("")
            partes.append(corpo)
            partes.append("")
    elif prompt_completo:
        partes.append("## Prompt completo")
        partes.append("")
        partes.append(prompt_completo)
        partes.append("")

    # Parâmetros
    if parametros:
        partes.append("## Parâmetros recomendados")
        partes.append("")
        partes.append(parametros)
        partes.append("")

    # Cuidados
    if cuidados:
        partes.append("## Cuidados e supervisão")
        partes.append("")
        partes.append(cuidados)
        partes.append("")

    # Conformidade
    partes.append("## Conformidade normativa")
    partes.append("")
    if conformidade:
        partes.append(conformidade)
    else:
        partes.append(
            "Aplicação geral da [Resolução CNJ nº 615/2025](../sobre/conformidade.md) "
            "e da LGPD. Anonimize antes de enviar dado pessoal a IA externa."
        )
    partes.append("")

    # Aviso institucional
    partes.append(
        '<div class="aviso-ficticio">'
        "Todos os exemplos de input e de output que possam vir a ser citados "
        "nas seções acima são <strong>ilustrativos e fictícios</strong>, criados para fins "
        "didáticos. Nenhum exemplo corresponde a documento, decisão, peça processual, "
        "laudo ou pessoa real."
        "</div>"
    )
    partes.append("")

    # Histórico
    partes.append("## Histórico")
    partes.append("")
    partes.append("| Versão | Data | Mudança | Autor |")
    partes.append("|---|---|---|---|")
    partes.append("| 1 | 2026-05-04 | Publicação inicial | Coordenação do Eixo III |")
    partes.append("")

    # Rodapé
    partes.append("---")
    partes.append("")
    partes.append(
        "**Curadoria:** Coordenação do Eixo III — INOVAJUS — Justiça Federal no Ceará."
    )
    partes.append("")
    partes.append(
        "**Submissão original:** carga inicial do Repositório (maio/2026)."
    )
    partes.append("")

    return "\n".join(partes) + "\n"


# ---------------------------------------------------------------------------
# Índices por matéria, por função e geral
# ---------------------------------------------------------------------------


def render_indice_materia(materia_code: str, prompts: list[Prompt]) -> str:
    slug, label = MATERIAS[materia_code]
    descricao = DESCRICAO_MATERIAS[materia_code]

    if not prompts:
        return _pagina_categoria_vazia(
            label, descricao, base_volta="../por-materia/index.md"
        )

    linhas = [
        f"# {label}",
        "",
        f"> {descricao}",
        "",
        f"**Código da matéria:** `{materia_code}`. "
        f"**Total de prompts ativos:** {len(prompts)}.",
        "",
        "| ID | Título | Função | Risco | Supervisão |",
        "|---|---|---|---|---|",
    ]
    for p in sorted(prompts, key=lambda x: x.pid):
        linhas.append(
            f"| [{p.pid}](../prompts/{p.pid}.md) "
            f"| {p.titulo} "
            f"| [{p.funcao_label}](../por-funcao/{p.funcao_slug}.md) "
            f"| {p.classificacao_risco} "
            f"| {p.nivel_supervisao} |"
        )
    linhas.append("")
    linhas.append("---")
    linhas.append("")
    linhas.append("[← Voltar para *Por matéria*](index.md)")
    linhas.append("")
    return "\n".join(linhas)


def render_indice_funcao(funcao_code: str, prompts: list[Prompt]) -> str:
    slug, label = FUNCOES[funcao_code]
    descricao = DESCRICAO_FUNCOES[funcao_code]

    if not prompts:
        return _pagina_categoria_vazia(
            label, descricao, base_volta="../por-funcao/index.md"
        )

    linhas = [
        f"# {label}",
        "",
        f"> {descricao}",
        "",
        f"**Código da função:** `{funcao_code}`. "
        f"**Total de prompts ativos:** {len(prompts)}.",
        "",
        "| ID | Título | Matéria | Risco | Supervisão |",
        "|---|---|---|---|---|",
    ]
    for p in sorted(prompts, key=lambda x: x.pid):
        linhas.append(
            f"| [{p.pid}](../prompts/{p.pid}.md) "
            f"| {p.titulo} "
            f"| [{p.materia_label}](../por-materia/{p.materia_slug}.md) "
            f"| {p.classificacao_risco} "
            f"| {p.nivel_supervisao} |"
        )
    linhas.append("")
    linhas.append("---")
    linhas.append("")
    linhas.append("[← Voltar para *Por função*](index.md)")
    linhas.append("")
    return "\n".join(linhas)


def _pagina_categoria_vazia(label: str, descricao: str, base_volta: str) -> str:
    return (
        f"# {label}\n\n"
        f"> {descricao}\n\n"
        "Nenhum prompt publicado nesta categoria até o momento. "
        "Submissões são bem-vindas — leia [Como submeter](../sobre/como-submeter.md).\n\n"
        "---\n\n"
        f"[← Voltar]({base_volta})\n"
    )


def render_visao_materia(prompts: list[Prompt]) -> str:
    contagem = defaultdict(int)
    for p in prompts:
        contagem[p.materia_root] += 1

    linhas = [
        "# Por matéria",
        "",
        "Encontre prompts pela área de trabalho em que você atua. "
        "A matéria reflete o ramo do direito ou área temática do prompt.",
        "",
        "| Código | Matéria | Prompts ativos |",
        "|---|---|---|",
    ]
    for codigo, (slug, label) in MATERIAS.items():
        n = contagem.get(codigo, 0)
        if n:
            linhas.append(f"| `{codigo}` | [{label}]({slug}.md) | {n} |")
        else:
            linhas.append(f"| `{codigo}` | [{label}]({slug}.md) | — |")
    linhas.append("")
    linhas.append(
        "Subcategorias específicas (como `MAT.PREV.PERICIA`) aparecem dentro do "
        "índice da matéria-mãe."
    )
    linhas.append("")
    return "\n".join(linhas)


def render_visao_funcao(prompts: list[Prompt]) -> str:
    contagem = defaultdict(int)
    for p in prompts:
        contagem[p.funcao_full] += 1

    linhas = [
        "# Por função",
        "",
        "Encontre prompts pela tarefa que você precisa executar. "
        "A função descreve o que o prompt faz, independentemente da matéria.",
        "",
        "| Código | Função | O que faz | Prompts ativos |",
        "|---|---|---|---|",
    ]
    for codigo, (slug, label) in FUNCOES.items():
        n = contagem.get(codigo, 0)
        descricao = DESCRICAO_FUNCOES[codigo]
        n_disp = str(n) if n else "—"
        linhas.append(
            f"| `{codigo}` | [{label}]({slug}.md) | {descricao} | {n_disp} |"
        )
    linhas.append("")
    return "\n".join(linhas)


def render_acervo(prompts: list[Prompt]) -> str:
    linhas = [
        "# Acervo completo",
        "",
        f"Listagem geral de todos os {len(prompts)} prompts ativos no Repositório, "
        "ordenada pelo identificador. Use **Ctrl+F** ou a busca do site para localizar "
        "rapidamente um prompt pelo título ou tema.",
        "",
        "| ID | Título | Matéria | Função | Risco | Supervisão |",
        "|---|---|---|---|---|---|",
    ]
    for p in sorted(prompts, key=lambda x: x.pid):
        linhas.append(
            f"| [{p.pid}](../prompts/{p.pid}.md) "
            f"| {p.titulo} "
            f"| [{p.materia_label}](../por-materia/{p.materia_slug}.md) "
            f"| [{p.funcao_label}](../por-funcao/{p.funcao_slug}.md) "
            f"| {p.classificacao_risco} "
            f"| {p.nivel_supervisao} |"
        )
    linhas.append("")
    linhas.append(
        "Para buscar por **tema transversal** (LGPD, anonimização, CNJ 615/2025, etc.), "
        "use a busca do site (atalho `/`) ou pressione `Ctrl+F` para localizar dentro desta página."
    )
    linhas.append("")
    return "\n".join(linhas)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    texto = CATALOGO.read_text(encoding="utf-8")
    prompts = parse_catalogo(texto)
    print(f"[i] {len(prompts)} prompts encontrados no catálogo")

    # Pastas
    (DOCS / "prompts").mkdir(parents=True, exist_ok=True)
    (DOCS / "por-materia").mkdir(parents=True, exist_ok=True)
    (DOCS / "por-funcao").mkdir(parents=True, exist_ok=True)
    (DOCS / "acervo").mkdir(parents=True, exist_ok=True)
    (DOCS / "assets").mkdir(parents=True, exist_ok=True)

    # Fichas individuais
    for p in prompts:
        out = DOCS / "prompts" / f"{p.pid}.md"
        out.write_text(render_ficha(p), encoding="utf-8")
    print(f"[i] {len(prompts)} fichas individuais escritas em docs/prompts/")

    # Índices por matéria
    por_materia: dict[str, list[Prompt]] = defaultdict(list)
    for p in prompts:
        por_materia[p.materia_root].append(p)

    for codigo, (slug, _label) in MATERIAS.items():
        out = DOCS / "por-materia" / f"{slug}.md"
        out.write_text(render_indice_materia(codigo, por_materia.get(codigo, [])), encoding="utf-8")
    (DOCS / "por-materia" / "index.md").write_text(
        render_visao_materia(prompts), encoding="utf-8"
    )
    print(f"[i] Índices por matéria gerados ({len(MATERIAS)} categorias)")

    # Índices por função
    por_funcao: dict[str, list[Prompt]] = defaultdict(list)
    for p in prompts:
        por_funcao[p.funcao_full].append(p)

    for codigo, (slug, _label) in FUNCOES.items():
        out = DOCS / "por-funcao" / f"{slug}.md"
        out.write_text(render_indice_funcao(codigo, por_funcao.get(codigo, [])), encoding="utf-8")
    (DOCS / "por-funcao" / "index.md").write_text(
        render_visao_funcao(prompts), encoding="utf-8"
    )
    print(f"[i] Índices por função gerados ({len(FUNCOES)} categorias)")

    # Acervo geral
    (DOCS / "acervo" / "index.md").write_text(render_acervo(prompts), encoding="utf-8")
    print("[i] Acervo geral gerado em docs/acervo/index.md")

    print("[OK] Geração concluída.")


if __name__ == "__main__":
    main()
