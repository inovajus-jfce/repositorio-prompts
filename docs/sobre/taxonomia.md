# Taxonomia e Template de Ficha — Repositório de Prompts Jurídicos da JFCE

> **Documento de referência para classificação e padronização das fichas públicas do Repositório.**
> Versão 1.0 — maio de 2026.
> Ação 4.1 do Plano de Trabalho 2026 — Eixo III.

## 1. Princípios da taxonomia

1. **Duas dimensões sempre.** Cada prompt é classificado por **matéria** (do que ele trata) e por **função** (que tarefa executa). Isso permite que o servidor encontre por dois caminhos: "o que eu trabalho" e "o que eu preciso fazer agora".

2. **Categorias enxutas.** Excesso de granularidade gera categorias órfãs. Começamos com categorias amplas e abrimos subcategorias apenas quando houver acervo de pelo menos cinco prompts.

3. **Convivência com tags livres.** Além das duas dimensões fixas, cada prompt pode receber até cinco *tags* livres (palavras-chave) para refinamento de busca. Tags são agregadas e racionalizadas em revisões semestrais.

4. **Vocabulário institucional.** Categorias e nomes seguem vocabulário da JFCE e do TRF5. Termos não normativos (gírias internas, siglas locais) viram tag, não categoria.

## 2. Dimensão 1 — Matéria

A matéria reflete o ramo do direito ou a área temática do trabalho. Categorias iniciais:

| Código | Matéria | Escopo |
|---|---|---|
| `MAT.PREV` | Previdenciário | Aposentadorias, BPC, auxílios, perícias previdenciárias |
| `MAT.TRIB` | Tributário | Execução fiscal, ações tributárias, contribuições |
| `MAT.ADM` | Administrativo | Servidor público federal, concursos, atos administrativos |
| `MAT.CIVEL` | Cível federal | Indenizações, contratos, competência cível federal residual |
| `MAT.CRIM` | Criminal federal | Ações penais e medidas cautelares de competência federal |
| `MAT.AMBIENTAL` | Ambiental | Ações civis públicas ambientais, ICMBio, IBAMA |
| `MAT.SAUDE` | Saúde | Medicamentos, procedimentos, BPC saúde |
| `MAT.GESTAO` | Gestão e administração interna | Comunicação institucional, indicadores, RH, contratos |
| `MAT.GERAL` | Geral / transversal | Prompts úteis em qualquer matéria — pesquisa, redação, revisão |

Subcategorias podem ser abertas conforme o acervo. Exemplo no previdenciário:

- `MAT.PREV.RURAL` — aposentadoria rural
- `MAT.PREV.BPC` — Benefício de Prestação Continuada
- `MAT.PREV.PERICIA` — análise de laudo pericial

A abertura de subcategorias é decisão da Coordenação do Eixo, registrada em commit no repositório.

## 3. Dimensão 2 — Função

A função reflete o tipo de tarefa que o prompt executa. Categorias iniciais:

| Código | Função | O que o prompt faz |
|---|---|---|
| `FN.RESUMO` | Resumo / síntese | Reduz documento longo a síntese estruturada |
| `FN.EXTRACAO` | Extração de dados | Extrai campos específicos para JSON ou tabela |
| `FN.CLASSIFICACAO` | Classificação / triagem | Atribui categoria a um item conforme regras |
| `FN.MINUTA` | Minuta de texto judicial | Redige minuta de despacho, decisão ou outra peça, com supervisão |
| `FN.OFICIO` | Comunicação administrativa | Redige ofício, e-mail, comunicado |
| `FN.PESQUISA` | Pesquisa / análise | Estrutura raciocínio jurídico ou levantamento de tese |
| `FN.REVISAO` | Revisão / verificação | Revisa documento existente sob critérios |
| `FN.CONVERSAO` | Conversão de formato | Transforma texto livre em estrutura (planilha, JSON, tabela) |
| `FN.DIDATICA` | Apoio didático | Explica conceito, gera exemplo para capacitação |

## 4. Tags livres

Cada prompt recebe até cinco tags. Exemplos: `cdm-lei-8213`, `art-477-cpc`, `incapacidade-laboral`, `cnj-615`, `lgpd`, `criança-adolescente`, `saude-medicamento`. As tags servem para busca refinada e para ligar prompts de matérias diferentes que compartilham um mesmo elemento (p.ex.: tudo que envolve LGPD).

## 5. Identificação do prompt

Cada prompt aprovado recebe identificador único no formato:

```
PR-AAAA-NNN
```

Onde:
- `PR` — sigla fixa do repositório (Prompt)
- `AAAA` — ano da publicação
- `NNN` — número sequencial daquele ano, com três dígitos

Exemplo: `PR-2026-001`.

O identificador é gerado pela Coordenação ao publicar e nunca é reaproveitado, mesmo se o prompt for posteriormente removido.

## 6. Template de ficha pública

Toda ficha publicada no Repositório segue este template. Campos com asterisco (*) são obrigatórios.

```markdown
---
id: PR-2026-NNN
titulo: "Título descritivo curto"
materia: MAT.XXX
funcao: FN.XXX
tags: [tag1, tag2, tag3]
criado_em: AAAA-MM-DD
revisado_em: AAAA-MM-DD
versao: 1
classificacao_risco: baixo | medio | alto
nivel_supervisao: leitura | revisao_critica | revisao_dupla
publico_alvo: [area-fim, area-meio, magistratura]
autores: [nome1, nome2]
status: ativo | revisao | aposentado
---

# *Título do prompt*

> Síntese de 1 a 2 frases descrevendo o que o prompt faz. Aparece em listagem.

## Quando usar

Cenário concreto em que esse prompt é a ferramenta certa. Cite a tarefa, o tipo de documento, a unidade típica.

## Quando NÃO usar

Limitações explícitas. Documentos sob sigilo, tarefas que exigem decisão humana indelegável, situações em que o prompt comprovadamente falha.

## Pré-requisitos

- Acesso a ferramenta de IA generativa adequada
- Documento previamente anonimizado (se aplicável)
- Conhecimento mínimo do contexto da tarefa pelo usuário

## Prompt completo

`​`​`
[prompt em formato pronto para copiar]
`​`​`

## Variáveis a preencher

| Variável | Descrição | Obrigatória |
|---|---|---|
| `{texto}` | Documento ou trecho a processar | Sim |
| `{contexto_unidade}` | Particularidade da unidade que use o prompt | Não |

## Exemplo de uso

### Input ilustrativo (fictício)

[Trecho fictício, claramente marcado, do tipo de documento esperado]

### Output esperado

[Trecho ilustrativo do que a IA deve devolver]

## Parâmetros recomendados

- Modelo: [Claude / ChatGPT / equivalente] — qualquer modelo de fronteira
- Temperature: [valor] — justificativa em 1 linha
- Max tokens: [valor] — justificativa em 1 linha

## Cuidados e supervisão

- Pontos que devem ser conferidos pelo usuário antes de aproveitar o output
- Erros conhecidos do prompt
- Indicação se o resultado depende de validação por superior hierárquico

## Conformidade normativa

- Resolução CNJ nº 615/2025 — supervisão humana obrigatória sobre o resultado
- LGPD — anonimização prévia se houver dados pessoais
- Outros normativos específicos da matéria, se aplicável

## Histórico

| Versão | Data | Mudança | Autor |
|---|---|---|---|
| 1 | AAAA-MM-DD | Publicação inicial | [autor] |

---

**Curadoria:** [nome] — Coordenação do Eixo III
**Submissão original:** [forma — oficina XX, formulário, sugestão direta]
```

## 7. Critérios de classificação de risco

Todo prompt recebe classificação de risco antes da publicação, conforme a Resolução CNJ nº 615/2025. A classificação considera o impacto da eventual falha do prompt no trabalho da unidade.

| Risco | Critério | Exemplos |
|---|---|---|
| **Baixo** | Prompt produz insumo informativo, com revisão humana trivial | Resumo de documento; classificação para triagem; extração estruturada |
| **Médio** | Prompt produz texto que pode ser incorporado a ato administrativo, mas exige revisão crítica | Minuta de despacho ordinatório; ofício formal; comunicação institucional |
| **Alto** | Prompt produz conteúdo com potencial de afetar direito ou decisão substantiva, mesmo que indiretamente | Análise de tese; sugestão de fundamentação; análise de laudo com conclusão jurídica |

Prompts de risco alto exigem **dupla revisão** antes da publicação no Repositório (curador + revisor designado).

## 8. Níveis de supervisão recomendada ao usuário

| Nível | O que significa para o usuário |
|---|---|
| **Leitura** | Conferir o output uma vez, garantindo que está coerente |
| **Revisão crítica** | Comparar o output com o documento original; verificar dados específicos; conferir citação normativa |
| **Revisão dupla** | Revisão crítica do usuário + revisão por superior hierárquico antes da incorporação a qualquer ato |

O nível recomendado é declarado em metadado e visível no topo da ficha.

## 9. Status do prompt

| Status | Significado |
|---|---|
| **ativo** | Em uso recomendado pelo Eixo |
| **revisao** | Em revisão técnica, recomenda-se cautela; pode ser melhorado em breve |
| **aposentado** | Não recomendado; mantido apenas para histórico, não aparece em buscas padrão |

Mudança de status é decisão da Coordenação, registrada no histórico do prompt.

## 10. Boas práticas para autoria

Recomendações para servidores que vão submeter prompts:

- Submeta prompts que **você efetivamente testou** em pelo menos cinco casos reais
- Liste no campo "Quando NÃO usar" o que você descobriu que não funciona
- Anexe pelo menos um exemplo de uso, ainda que pequeno
- Indique parâmetros recomendados se você os ajustou
- Evite *jargon* da sua unidade que não seja compreensível para outros servidores; ou explique entre parênteses
- Se o prompt depende de contexto interno específico (p.ex., tabela de competência da sua vara), inclua esse contexto como variável

## 11. Boas práticas de curadoria

Diretrizes para a Coordenação do Eixo na curadoria:

- Validar conformidade à Resolução CNJ nº 615/2025 e à LGPD antes de publicar
- Recusar prompts que induzam alucinação (p.ex., "crie uma jurisprudência que sustente...") — devolver para reformulação
- Padronizar o título e a redação da síntese para legibilidade institucional
- Aplicar o template integralmente; campos vazios viram lacunas auditáveis
- Atribuir identificador único no momento da publicação
- Registrar histórico de mudanças

## 12. Revisão da taxonomia

Esta taxonomia é revisada **semestralmente**, em paralelo aos relatórios trimestrais à Coordenação Geral. Critérios de revisão:

- Categorias com menos de cinco prompts depois de seis meses devem ser fundidas a categoria afim
- Tags com mais de dez ocorrências devem ser candidatas a virar subcategoria oficial
- Termos novos da Resolução CNJ 615/2025 ou de atos supervenientes podem motivar abertura de novas categorias

A revisão é registrada em ADR específica.

---

*Coordenação do Eixo III — INOVAJUS — JFCE*
