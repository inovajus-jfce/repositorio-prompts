# Como submeter um prompt

Servidoras, servidores, magistradas, magistrados, multiplicadores e parceiros institucionais podem submeter prompts ao Repositório.

A submissão é feita por **formulário oficial**. A curadoria é centralizada na **Coordenação do Eixo III**.

## Antes de submeter

Cinco verificações que economizam tempo:

1. **Você testou em pelo menos cinco casos reais?** Submeta apenas prompts que você usou e refinou. Submissão "no papel" tende a esconder problemas que só aparecem na prática.
2. **O prompt cumpre o framework RICE?** Papel, Instrução, Contexto, Exemplo. Sem os quatro elementos, a curadoria devolve para reformulação.
3. **Há indicador de confiança e instrução *fail-safe*?** Toda saída deve permitir ao usuário avaliar o quanto a IA confiou no resultado, e o que fazer quando o input estiver incompleto.
4. **Os exemplos são fictícios?** Nenhum dado pessoal real, nenhuma peça processual real, nenhum laudo real. Crie um exemplo plausível e marque como ilustrativo.
5. **Você sabe qual é o risco e a supervisão recomendada?** Releia a [Taxonomia](taxonomia.md), seções 7 e 8, antes de submeter.

## O que o formulário pergunta

Conforme item 6.1 da [Política Editorial](politica-editorial.md), o formulário coleta:

- Nome completo e e-mail institucional do submissor
- Unidade de lotação
- Título proposto do prompt
- Síntese (1 a 2 frases)
- Cenário de uso pretendido — *quando usar* e *quando NÃO usar*
- Matéria e função (lista pré-definida; pode marcar "outra")
- Tags sugeridas (até 5)
- Texto integral do prompt
- Variáveis utilizadas
- Exemplo de input **fictício**
- Exemplo de output esperado
- Parâmetros recomendados (modelo, temperatura, max tokens)
- Riscos conhecidos / situações em que o prompt falha
- Classificação de risco proposta pelo submissor
- Nível de supervisão recomendada
- Declaração de que o conteúdo é original
- Declaração de que nenhum dado pessoal real consta no exemplo

## Link do formulário

!!! note "Formulário em ativação"
    O endereço definitivo do formulário institucional será publicado aqui no momento do lançamento oficial do Repositório, junto à primeira edição da publicação periódica do Eixo III.

    Até lá, sugestões e dúvidas podem ser encaminhadas à Coordenação do Eixo III por meio dos canais institucionais da JFCE.

## Fluxo após a submissão

```
Submissão  ──►  Triagem inicial         ──► Curadoria detalhada     ──► Publicação
              (24 a 72h úteis)             (até 10 dias úteis)
```

| Etapa | Resultado possível | Comunicação ao submissor |
|---|---|---|
| **Triagem inicial** | Aceito / Devolvido / Rejeitado | E-mail institucional, com fundamento |
| **Curadoria** | Publicado / Devolvido com ajustes | E-mail institucional + link da ficha |
| **Publicação** | Atribuição do `PR-AAAA-NNN` e *commit* assinado | Convite para co-autoria visível |

A submissora ou o submissor que **consinta com a co-autoria** tem nome e unidade registrados no campo `autores` da ficha, com link para o perfil institucional quando houver.

## Critérios de aceitação

Resumo do item 4 da [Política Editorial](politica-editorial.md):

1. Aplicação direta a tarefa do trabalho na Justiça Federal
2. Estrutura RICE
3. Indicador de confiança e instrução *fail-safe*
4. Pelo menos um exemplo de uso ilustrativo
5. Aderência ao [Template de ficha](taxonomia.md#6-template-de-ficha-publica)
6. Risco e supervisão declarados
7. Vocabulário institucional adequado
8. Verificação de autoria (servidor, magistrado, estagiário, parceiro institucional formal)

## Vedações

Resumo do item 5 da [Política Editorial](politica-editorial.md):

- Dados pessoais reais
- Peça processual, decisão ou laudo reais
- Indução de alucinação ("crie uma jurisprudência que sustente...")
- Tomada de decisão pela ferramenta sem revisão humana
- Tarefa proibida ao servidor
- Conteúdo discriminatório, ofensivo ou que viole a dignidade humana
- Conteúdo partidário, religioso ou ideológico
- Destinatário externo identificável (salvo órgão público em sua função institucional)
- Documento sob sigilo ou segredo de justiça, mesmo anonimizado

## E se eu quiser sugerir um prompt mas não quiser ser autor?

A co-autoria é opcional. Você pode submeter um prompt e pedir, no formulário, para que a publicação não cite seu nome. Nesse caso, a ficha ficará registrada apenas como "Submissão recebida pela Coordenação".

## E se eu quiser corrigir um prompt já publicado?

Submeta a versão melhorada pelo mesmo formulário, indicando o `PR-AAAA-NNN` correspondente. A curadoria avalia conforme a [seção 7.1 da Política Editorial](politica-editorial.md) e, se confirmar a melhoria, publica nova versão da ficha — com seu crédito.

---

*Coordenação do Eixo III — INOVAJUS — JFCE.*
