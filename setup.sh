#!/usr/bin/env bash
#
# setup.sh — Publica o Repositório de Prompts Jurídicos no GitHub Pages.
#
# Pré-requisitos:
#   1. Ter rodado `gh auth login` antes (se nao rodou, o script avisa)
#   2. Ter permissao de criar repositorio na organizacao alvo
#
# O que este script faz, em ordem:
#   1. Confere git, gh e autenticacao
#   2. Cria a organizacao no GitHub se nao existir (pede confirmacao)
#   3. Cria o repositorio publico inovajus-jfce/repositorio-prompts
#   4. Inicializa git localmente, faz commit e push
#   5. Habilita Workflow Permissions (Read/Write) para o gh-deploy
#   6. Aciona o workflow publish.yml e acompanha ate ficar verde
#   7. Configura GitHub Pages na branch gh-pages
#   8. Mostra a URL final do site
#
# Tudo e idempotente: pode rodar mais de uma vez sem quebrar nada existente.
#
# Uso:
#   bash setup.sh
#

set -euo pipefail

# ----------------------------------------------------------------------------
# Configuracao
# ----------------------------------------------------------------------------

ORG="inovajus-jfce"
REPO="repositorio-prompts"
DESCRICAO="Repositorio de Prompts Juridicos da JFCE — INOVAJUS Eixo III"
COMMIT_EMAIL="${COMMIT_EMAIL:-}"   # se vazio, pega do gh
COMMIT_NAME="${COMMIT_NAME:-}"

# Cores (so pra leitura)
azul='\033[0;34m'
verde='\033[0;32m'
amarelo='\033[1;33m'
vermelho='\033[0;31m'
fim='\033[0m'

passo() { echo -e "\n${azul}▶ $*${fim}"; }
ok()    { echo -e "${verde}✓${fim} $*"; }
aviso() { echo -e "${amarelo}!${fim} $*"; }
erro()  { echo -e "${vermelho}✗${fim} $*" >&2; }

# ----------------------------------------------------------------------------
# Etapa 1 — Pre-requisitos
# ----------------------------------------------------------------------------

passo "Etapa 1/8 — Conferindo pre-requisitos"

if ! command -v git >/dev/null 2>&1; then
  erro "git nao encontrado. Instale com: sudo apt install git"
  exit 1
fi
ok "git: $(git --version)"

if ! command -v gh >/dev/null 2>&1; then
  erro "gh (GitHub CLI) nao encontrado. Veja https://cli.github.com/"
  exit 1
fi
ok "gh: $(gh --version | head -1)"

if ! gh auth status >/dev/null 2>&1; then
  erro "Voce nao esta autenticado no GitHub."
  echo "    Rode antes:  gh auth login"
  exit 1
fi
GH_USER=$(gh api user --jq .login)
ok "Autenticado no GitHub como: $GH_USER"

# Diretorio do script (precisa rodar daqui)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"
ok "Diretorio de trabalho: $SCRIPT_DIR"

if [ ! -f mkdocs.yml ]; then
  erro "mkdocs.yml nao encontrado. Voce esta na pasta certa?"
  exit 1
fi

# ----------------------------------------------------------------------------
# Etapa 2 — Organizacao no GitHub
# ----------------------------------------------------------------------------

passo "Etapa 2/8 — Conferindo organizacao $ORG"

if gh api "orgs/$ORG" >/dev/null 2>&1; then
  ok "Organizacao $ORG ja existe"
else
  aviso "Organizacao $ORG ainda nao existe."
  echo "    Crie no navegador antes de continuar:"
  echo "    https://github.com/account/organizations/new"
  echo "    - Plano: Free"
  echo "    - Nome: $ORG"
  echo "    - Tipo: My personal account"
  echo
  read -r -p "Pressione ENTER apos criar a organizacao (ou Ctrl+C para cancelar)... "

  if ! gh api "orgs/$ORG" >/dev/null 2>&1; then
    erro "Organizacao $ORG ainda nao foi encontrada. Reinicie quando estiver pronta."
    exit 1
  fi
  ok "Organizacao $ORG encontrada"
fi

# ----------------------------------------------------------------------------
# Etapa 3 — Repositorio
# ----------------------------------------------------------------------------

passo "Etapa 3/8 — Criando repositorio $ORG/$REPO"

if gh repo view "$ORG/$REPO" >/dev/null 2>&1; then
  ok "Repositorio $ORG/$REPO ja existe — usando o existente"
else
  gh repo create "$ORG/$REPO" \
    --public \
    --description "$DESCRICAO" \
    --disable-wiki
  ok "Repositorio $ORG/$REPO criado"
fi

# ----------------------------------------------------------------------------
# Etapa 4 — Git local + push
# ----------------------------------------------------------------------------

passo "Etapa 4/8 — Inicializando git local e enviando o conteudo"

if [ ! -d .git ]; then
  git init -b main
  ok "Git inicializado"
else
  ok "Git ja inicializado"
fi

# Configuracao do autor (opcional — fallback no gh)
if [ -z "$COMMIT_EMAIL" ]; then
  COMMIT_EMAIL=$(gh api user --jq '.email // empty')
fi
if [ -z "$COMMIT_NAME" ]; then
  COMMIT_NAME=$(gh api user --jq '.name // empty')
fi
if [ -n "$COMMIT_EMAIL" ]; then
  git config user.email "$COMMIT_EMAIL"
fi
if [ -n "$COMMIT_NAME" ]; then
  git config user.name "$COMMIT_NAME"
fi
ok "Autor: ${COMMIT_NAME:-?} <${COMMIT_EMAIL:-?}>"

# Remote
if git remote get-url origin >/dev/null 2>&1; then
  git remote set-url origin "https://github.com/$ORG/$REPO.git"
else
  git remote add origin "https://github.com/$ORG/$REPO.git"
fi
ok "Remote 'origin' apontando para https://github.com/$ORG/$REPO.git"

# Configurar credentials helper para evitar pedido de senha
gh auth setup-git >/dev/null 2>&1 || true

# Stage + commit (somente se houver mudancas para commitar)
git add .
if git diff --cached --quiet; then
  aviso "Sem mudancas novas para commitar — pulando commit"
else
  git commit -m "Lancamento do Repositorio de Prompts Juridicos da JFCE — v1.0

Carga inicial do Repositorio em conformidade com a ADR-0001 do Eixo III.

- 20 prompts validados (PR-2026-001 a PR-2026-020)
- 9 categorias por materia + 9 por funcao
- Politica Editorial v1.0 e Taxonomia v1.0
- Identidade visual JFCE
- CI configurado para deploy automatico no GitHub Pages

INOVAJUS — Eixo III — Justica Federal no Ceara"
  ok "Commit criado"
fi

# Push
git push -u origin main
ok "Push para main concluido"

# ----------------------------------------------------------------------------
# Etapa 5 — Permissoes do workflow (Read/Write)
# ----------------------------------------------------------------------------

passo "Etapa 5/8 — Configurando permissoes do workflow"

# Permite que workflows possam fazer push (necessario para gh-deploy)
gh api -X PUT "repos/$ORG/$REPO/actions/permissions/workflow" \
  -F default_workflow_permissions="write" \
  -F can_approve_pull_request_reviews=false \
  >/dev/null
ok "Workflow Permissions: Read and write"

# ----------------------------------------------------------------------------
# Etapa 6 — Acionar e acompanhar workflow
# ----------------------------------------------------------------------------

passo "Etapa 6/8 — Acompanhando primeira execucao do workflow"

# Pode ja ter sido acionado pelo push. Se nao, dispara manualmente.
sleep 4
RUN_ID=$(gh run list --repo "$ORG/$REPO" --workflow publish.yml --limit 1 --json databaseId --jq '.[0].databaseId // empty')
if [ -z "$RUN_ID" ]; then
  aviso "Nenhuma execucao encontrada — disparando manualmente"
  gh workflow run publish.yml --repo "$ORG/$REPO"
  sleep 6
  RUN_ID=$(gh run list --repo "$ORG/$REPO" --workflow publish.yml --limit 1 --json databaseId --jq '.[0].databaseId // empty')
fi

if [ -n "$RUN_ID" ]; then
  ok "Acompanhando execucao $RUN_ID — pode levar 1 a 3 minutos..."
  gh run watch "$RUN_ID" --repo "$ORG/$REPO" --exit-status || {
    erro "Workflow falhou. Veja o log com:"
    echo "    gh run view $RUN_ID --repo $ORG/$REPO --log-failed"
    exit 1
  }
  ok "Workflow concluido com sucesso"
else
  aviso "Nao consegui localizar uma execucao do workflow — verifique manualmente:"
  echo "    https://github.com/$ORG/$REPO/actions"
fi

# ----------------------------------------------------------------------------
# Etapa 7 — Configurar GitHub Pages
# ----------------------------------------------------------------------------

passo "Etapa 7/8 — Configurando GitHub Pages para servir da branch gh-pages"

# Configura Pages a partir da branch gh-pages criada pelo gh-deploy
if gh api "repos/$ORG/$REPO/pages" >/dev/null 2>&1; then
  ok "Pages ja configurado"
else
  # Pode falhar com 404 se a branch gh-pages ainda nao existir
  if ! gh api -X POST "repos/$ORG/$REPO/pages" \
        -f source[branch]="gh-pages" \
        -f source[path]="/" \
        >/dev/null 2>&1; then
    aviso "Configuracao automatica do Pages falhou — configurar manualmente:"
    echo "    https://github.com/$ORG/$REPO/settings/pages"
    echo "    Source: Deploy from a branch"
    echo "    Branch: gh-pages   Folder: /  (root)"
  else
    ok "Pages configurado para servir de gh-pages"
  fi
fi

# ----------------------------------------------------------------------------
# Etapa 8 — Conclusao
# ----------------------------------------------------------------------------

passo "Etapa 8/8 — Concluido"

URL_PUBLICA="https://${ORG}.github.io/${REPO}/"
URL_REPO="https://github.com/${ORG}/${REPO}"
URL_ACOES="https://github.com/${ORG}/${REPO}/actions"

echo
echo -e "${verde}===================================================================${fim}"
echo -e "${verde} REPOSITORIO PUBLICADO ${fim}"
echo -e "${verde}===================================================================${fim}"
echo
echo "  Site publico:      $URL_PUBLICA"
echo "  Codigo no GitHub:  $URL_REPO"
echo "  Workflows:         $URL_ACOES"
echo
echo "  Pode levar 1-2 minutos para o site responder a primeira vez."
echo
echo "  Conferencia rapida:"
echo "    curl -sL -o /dev/null -w 'HTTP %{http_code}\\n' $URL_PUBLICA"
echo
