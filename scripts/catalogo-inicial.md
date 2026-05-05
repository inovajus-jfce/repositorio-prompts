# Catálogo Inicial — 20 Prompts para Lançamento

> **Carga inicial do Repositório de Prompts Jurídicos da JFCE.**
> Versão 1.0 — maio de 2026.
> Cada ficha segue o template oficial e está pronta para conversão em página individual no MkDocs.

## Sumário

| ID | Título | Matéria | Função | Risco |
|---|---|---|---|---|
| PR-2026-001 | Resumo de petição inicial previdenciária | MAT.PREV | FN.RESUMO | baixo |
| PR-2026-002 | Triagem de processo por matéria e prioridade | MAT.GERAL | FN.CLASSIFICACAO | baixo |
| PR-2026-003 | Minuta de despacho ordinatório de manifestação sobre laudo | MAT.PREV | FN.MINUTA | médio |
| PR-2026-004 | Extração estruturada de dados de laudo pericial | MAT.PREV.PERICIA | FN.EXTRACAO | baixo |
| PR-2026-005 | Resumo executivo de relatório gerencial mensal | MAT.GESTAO | FN.RESUMO | baixo |
| PR-2026-006 | Minuta de ofício a órgão público | MAT.GESTAO | FN.OFICIO | baixo |
| PR-2026-007 | Cálculo de taxa de baixa por unidade a partir de planilha | MAT.GESTAO | FN.CONVERSAO | baixo |
| PR-2026-008 | E-mail de divulgação institucional | MAT.GESTAO | FN.OFICIO | baixo |
| PR-2026-009 | Sumarização progressiva de processo longo (autos volumosos) | MAT.GERAL | FN.RESUMO | médio |
| PR-2026-010 | Comparação entre versões de uma minuta | MAT.GERAL | FN.REVISAO | baixo |
| PR-2026-011 | Análise de tese jurídica com argumentos pró e contra | MAT.GERAL | FN.PESQUISA | alto |
| PR-2026-012 | Verificação de citação normativa em texto | MAT.GERAL | FN.REVISAO | médio |
| PR-2026-013 | Geração de roteiro para reunião institucional | MAT.GESTAO | FN.MINUTA | baixo |
| PR-2026-014 | Anonimização orientada de documento antes de envio à IA | MAT.GERAL | FN.CONVERSAO | médio |
| PR-2026-015 | Estruturação de dados não estruturados em planilha | MAT.GESTAO | FN.CONVERSAO | baixo |
| PR-2026-016 | Tradução de linguagem técnica para linguagem cidadã | MAT.GERAL | FN.CONVERSAO | médio |
| PR-2026-017 | Roteiro de entrevista para descoberta de problemas operacionais | MAT.GESTAO | FN.DIDATICA | baixo |
| PR-2026-018 | Checklist a partir de norma ou rotina interna | MAT.GERAL | FN.CONVERSAO | baixo |
| PR-2026-019 | Síntese de notícia jurídica para boletim interno | MAT.GERAL | FN.RESUMO | baixo |
| PR-2026-020 | Geração de pauta para sessão de capacitação | MAT.GESTAO | FN.DIDATICA | baixo |

> **Observação geral:** todos os exemplos de input e de output ilustrativos são fictícios, criados exclusivamente para fins didáticos. Nenhum exemplo corresponde a documento, decisão, peça processual, laudo ou pessoa real.

---

## PR-2026-001 — Resumo de petição inicial previdenciária

```yaml
id: PR-2026-001
titulo: "Resumo de petição inicial previdenciária"
materia: MAT.PREV
funcao: FN.RESUMO
tags: [peticao-inicial, previdenciario, lei-8213, triagem, juizo-admissibilidade]
classificacao_risco: baixo
nivel_supervisao: revisao_critica
publico_alvo: [area-fim, magistratura]
status: ativo
```

> Resume petição inicial previdenciária em até 250 palavras, em sete seções fixas, para subsidiar o despacho de admissibilidade.

### Quando usar

Recebimento de petição inicial previdenciária pela secretaria. Pré-leitura para o assessor ou para o magistrado, antes do despacho.

### Quando NÃO usar

Petição extensa com dezenas de documentos anexos (use PR-2026-009 para autos volumosos). Processos sob sigilo ou segredo de justiça.

### Prompt completo

```
PAPEL: Você é assessor de gabinete de Vara Federal com competência
previdenciária na Justiça Federal no Ceará, com prática em triagem
de petições iniciais.

INSTRUÇÃO: Resuma a petição inicial abaixo em até 250 palavras,
estruturada em sete seções fixas: (1) Tipo de ação; (2) Partes;
(3) Pedido principal e acessórios; (4) Fundamentos de fato;
(5) Fundamentos de direito; (6) Documentos relevantes
mencionados; (7) Pontos a verificar antes do despacho.

CONTEXTO: Vara Federal cuja competência inclui benefícios
previdenciários, eventualmente delegados (rurais). Os normativos
relevantes são a Lei nº 8.213/91 e o Decreto nº 3.048/99. O
documento abaixo foi anonimizado.

REGRAS:
- Não cite jurisprudência — apenas mencione se a inicial cita
- Se algum elemento não estiver claro, escreva INCERTO em vez
  de inferir
- Indique nível de confiança geral ao final (alta/média/baixa)
- Não invente datas, números ou nomes

PETIÇÃO:
{texto_anonimizado}
```

### Parâmetros

- Modelo: qualquer modelo de fronteira
- Temperature: 0.2 — privilegia consistência sobre criatividade
- Max tokens: 600

### Cuidados

Confira se a citação de normativos no resumo corresponde ao que efetivamente está na inicial — a IA pode confundir citação implícita com citação literal.

### Conformidade

Res. CNJ nº 615/2025: supervisão humana sobre o resumo antes de qualquer juntada ou ato decorrente. LGPD: anonimização prévia obrigatória.

---

## PR-2026-002 — Triagem de processo por matéria e prioridade

```yaml
id: PR-2026-002
titulo: "Triagem de processo por matéria e prioridade"
materia: MAT.GERAL
funcao: FN.CLASSIFICACAO
tags: [triagem, distribuicao, prioridade, json]
classificacao_risco: baixo
nivel_supervisao: revisao_critica
publico_alvo: [area-fim]
status: ativo
```

> Classifica processo em uma de cinco matérias e estima prioridade institucional, devolvendo resultado em JSON estruturado.

### Quando usar

Triagem inicial em vara que recebe distribuição variada. Setor de protocolo. Apoio a redistribuição interna.

### Quando NÃO usar

Decisão sobre prioridade legal — esta é tarefa do magistrado. O prompt produz **estimativa**, não decisão.

### Prompt completo

```
PAPEL: Você é triador de processos da Justiça Federal no Ceará,
com prática em distribuição de competências.

INSTRUÇÃO: Classifique o processo abaixo em UMA das categorias
listadas e estime a prioridade institucional.

CATEGORIAS:
- "previdenciario_aposentadoria_idade"
- "previdenciario_bpc_loas"
- "previdenciario_outros"
- "execucao_fiscal"
- "tributario_outros"

PRIORIDADE ESTIMADA:
- "alta": idoso, pessoa com deficiência, doença grave indicada
- "media": demais processos com partes vulneráveis
- "padrao": demais

FORMATO DE SAÍDA — JSON:
{
  "categoria": "...",
  "prioridade_estimada": "...",
  "justificativa": "1 frase",
  "confianca": "alta/media/baixa",
  "observacoes": "INCERTO se faltar dado essencial"
}

REGRAS:
- A prioridade é ESTIMATIVA. A decisão legal é do juízo.
- Não invente dado ausente.

PROCESSO:
{texto_anonimizado}
```

### Parâmetros

- Temperature: 0.0
- Max tokens: 200

### Cuidados

Validar a categoria escolhida antes de qualquer redistribuição. A prioridade estimada **não** substitui a apreciação do juízo.

### Conformidade

Res. CNJ nº 615/2025, art. 4º: a categorização produzida pela IA é insumo, não decisão.

---

## PR-2026-003 — Minuta de despacho ordinatório de manifestação sobre laudo

```yaml
id: PR-2026-003
titulo: "Minuta de despacho ordinatório de manifestação sobre laudo"
materia: MAT.PREV
funcao: FN.MINUTA
tags: [despacho-ordinatorio, art-477-cpc, laudo-pericial, previdenciario]
classificacao_risco: medio
nivel_supervisao: revisao_critica
publico_alvo: [area-fim]
status: ativo
```

> Redige minuta de despacho ordinatório intimando partes para manifestação sobre laudo pericial, conforme art. 477 do CPC.

### Quando usar

Após a juntada de laudo pericial, quando cabe a intimação ordinatória das partes para manifestação no prazo de 15 dias (art. 477, § 1º, do CPC).

### Quando NÃO usar

Casos com circunstâncias que demandem decisão judicial específica (impugnação ao perito, prorrogação extraordinária de prazo, etc.).

### Prompt completo

```
PAPEL: Você é assessor de gabinete de Vara Federal com prática
em despachos ordinatórios. NÃO é magistrado, NÃO decide.

INSTRUÇÃO: Redija minuta de despacho ordinatório a partir dos
dados abaixo. Use linguagem formal forense brasileira, concisa.

DADOS:
{dados}

CONTEXTO: Vara Federal no Ceará. Praxe local: despacho ordinatório
de intimação para manifestação sobre laudo pericial. Fundamento:
art. 477 do CPC (Lei 13.105/2015).

FORMATO:
- Cabeçalho mínimo (sem dados que o sistema preenche)
- Corpo do despacho (até 5 linhas)
- Comando de cumprimento

AO FINAL DA MINUTA:
"PONTOS PARA REVISÃO ANTES DA ASSINATURA"
- elementos a conferir
- dados possivelmente incompletos
- nível de confiança

REGRAS:
- Não cite jurisprudência específica
- Não emita juízo de mérito, ainda que indireto
- Indique INCERTO em qualquer dado ausente do input
```

### Parâmetros

- Temperature: 0.3 — algum grau de variação ajuda na fluência da minuta
- Max tokens: 400

### Cuidados

A minuta é insumo. Diretor de Secretaria ou magistrado revisa antes da assinatura. O bloco "Pontos para revisão" precisa ser lido linha a linha.

### Conformidade

Res. CNJ nº 615/2025: o ato decisório é humano. Art. 477, § 1º, CPC: prazo de 15 dias para manifestação.

---

## PR-2026-004 — Extração estruturada de dados de laudo pericial

```yaml
id: PR-2026-004
titulo: "Extração estruturada de dados de laudo pericial"
materia: MAT.PREV.PERICIA
funcao: FN.EXTRACAO
tags: [laudo-pericial, cid, dii, json, previdenciario]
classificacao_risco: baixo
nivel_supervisao: revisao_critica
publico_alvo: [area-fim]
status: ativo
```

> Extrai campos estruturados de laudo pericial em formato JSON: CID, tipo de incapacidade, DII, conclusão.

### Quando usar

Pré-leitura de laudo pericial. Apoio à elaboração de relatório do servidor para o juízo. Insumo para tabela de acompanhamento de perícias da unidade.

### Quando NÃO usar

Para fundamentar decisão sobre o mérito do benefício — o laudo deve ser lido na íntegra pelo magistrado.

### Prompt completo

```
PAPEL: Você é analista judiciário com prática em triagem de
laudos previdenciários da Justiça Federal.

INSTRUÇÃO: Extraia EXATAMENTE os campos abaixo do laudo.

CAMPOS:
- cid_principal
- tipo_incapacidade (parcial/total — temporaria/permanente)
- dii (data de início da incapacidade)
- conclusao (1 frase)
- recomendacao (se houver)
- confianca (alta/media/baixa)

REGRAS:
- Se um campo não constar literalmente, escreva "NAO_CONSTA"
- Se ambíguo, escreva "AMBIGUO: [explicação]"
- NÃO infira nem deduza informações

FORMATO: JSON conforme estrutura acima.

LAUDO:
{texto_anonimizado}
```

### Parâmetros

- Temperature: 0.0
- Max tokens: 300

### Cuidados

Confirme no laudo original a DII e o CID antes de incorporar a qualquer planilha de acompanhamento.

### Conformidade

LGPD: anonimização prévia. O laudo original permanece nos autos como fonte autoritativa.

---

## PR-2026-005 — Resumo executivo de relatório gerencial mensal

```yaml
id: PR-2026-005
titulo: "Resumo executivo de relatório gerencial mensal"
materia: MAT.GESTAO
funcao: FN.RESUMO
tags: [comunicacao-executiva, indicadores, direcao-do-foro]
classificacao_risco: baixo
nivel_supervisao: leitura
publico_alvo: [area-meio]
status: ativo
```

> Reduz relatório gerencial a síntese executiva de até 150 palavras em três blocos: destaques, pontos de atenção, mensagem-chave.

### Quando usar

Direção de Secretaria precisa apresentar dados do mês à Direção do Foro, em reunião curta. Comunicação institucional ascendente.

### Prompt completo

```
PAPEL: Você é assessor da Direção de Secretaria de Vara Federal,
com prática em comunicação executiva.

INSTRUÇÃO: Produza resumo executivo de até 150 palavras a
partir do relatório mensal abaixo, em três blocos:
(1) Destaques do mês
(2) Pontos de atenção
(3) Mensagem-chave para a Direção do Foro

CONTEXTO: Comunicação interna entre Direção de Secretaria e
Direção do Foro. Tom institucional sóbrio, dados-based, sem
adjetivos desnecessários.

REGRAS:
- Use somente os dados do relatório
- Comparações relevantes: mês anterior e média do trimestre
- Indicador de confiança ao final

RELATÓRIO:
{texto}
```

### Parâmetros

- Temperature: 0.2
- Max tokens: 350

### Cuidados

Confirmar que percentuais e variações do resumo conferem com a planilha original.

---

## PR-2026-006 — Minuta de ofício a órgão público

```yaml
id: PR-2026-006
titulo: "Minuta de ofício a órgão público"
materia: MAT.GESTAO
funcao: FN.OFICIO
tags: [oficio, redacao-oficial, comunicacao-institucional]
classificacao_risco: baixo
nivel_supervisao: revisao_critica
publico_alvo: [area-meio, area-fim]
status: ativo
```

> Redige minuta de ofício formal a outro órgão público, a partir de pauta resumida.

### Prompt completo

```
PAPEL: Você é redator institucional da Direção de Secretaria,
com prática em redação oficial.

INSTRUÇÃO: Produza minuta de ofício formal a partir da pauta
abaixo, conforme padrão do Manual de Redação da Presidência da
República (registro formal, voz ativa, frases curtas).

PAUTA:
{pauta}

ESTRUTURA:
- Cabeçalho ("OFÍCIO Nº [pendente]/AAAA — [unidade]")
- Local e data
- Destinatário (cargo + órgão)
- Vocativo
- Exposição (1 parágrafo até 60 palavras)
- Pontos numerados conforme pauta
- Fechamento ("Coloco-me à disposição [...]. Atenciosamente.")
- Pé (cargo do remetente)

AO FINAL: "PONTOS PARA REVISÃO" — o que conferir antes da
assinatura.

REGRAS:
- Não invente nome, ramal, número, e-mail
- Marque dados pendentes como "[a confirmar]"
- Indicador de confiança ao final
```

### Parâmetros

- Temperature: 0.3
- Max tokens: 500

---

## PR-2026-007 — Cálculo de taxa de baixa por unidade

```yaml
id: PR-2026-007
titulo: "Cálculo de taxa de baixa por unidade a partir de planilha"
materia: MAT.GESTAO
funcao: FN.CONVERSAO
tags: [indicadores, planilha, taxa-de-baixa, gestao-judiciaria]
classificacao_risco: baixo
nivel_supervisao: revisao_dupla
publico_alvo: [area-meio]
status: ativo
```

> Calcula taxa de baixa por unidade no período e devolve tabela ordenada com observações de cautela.

### Prompt completo

```
PAPEL: Você é analista de gestão judiciária com prática em
indicadores de produtividade.

INSTRUÇÃO: Calcule, a partir da planilha abaixo, a taxa de
baixa do período por unidade — soma de baixados sobre soma de
distribuídos. Apresente em tabela ordenada do maior para o
menor.

FORMATO DE SAÍDA: tabela em Markdown.

AO FINAL:
- 1 frase sobre a unidade de melhor desempenho
- 1 frase sobre a unidade de pior desempenho
- Observação de cautela: o indicador NÃO mede produtividade
  isolada; depende de complexidade do acervo, força de
  trabalho, composição da carteira

REGRAS:
- Confiança ao final
- INCERTO se algum dado não estiver claro

PLANILHA:
{csv}
```

### Parâmetros

- Temperature: 0.0
- Max tokens: 500

### Cuidados — risco de erro aritmético

Conferir manualmente os cálculos antes de incorporar a relatório oficial. **Recomenda-se revisão dupla** (servidor + supervisor) sempre que o resultado alimentar instância gerencial.

---

## PR-2026-008 — E-mail de divulgação institucional

```yaml
id: PR-2026-008
titulo: "E-mail de divulgação institucional"
materia: MAT.GESTAO
funcao: FN.OFICIO
tags: [comunicacao-interna, e-mail, divulgacao]
classificacao_risco: baixo
nivel_supervisao: leitura
publico_alvo: [area-meio]
status: ativo
```

> Produz e-mail institucional curto, em tom convidativo formal, sem jargão de marketing.

### Prompt completo

```
PAPEL: Você é redator de comunicação institucional da Justiça
Federal no Ceará.

INSTRUÇÃO: Redija e-mail de divulgação a partir do briefing
abaixo. Tom institucional, leve, direto. Limite: 200 palavras.

BRIEFING:
{briefing}

ESTRUTURA:
- Linha de assunto curta e clara
- Saudação genérica ("Prezadas e prezados")
- Parágrafo 1: o que é e por que vale
- Parágrafo 2: data, local, vagas, requisitos
- Parágrafo 3: como se inscrever / participar
- Encerramento com canal de contato

REGRAS:
- Sem exclamações em excesso
- Sem jargão de marketing
- Marque dados pendentes como "[a confirmar]"
- Indicador de confiança ao final
```

### Parâmetros

- Temperature: 0.4
- Max tokens: 300

---

## PR-2026-009 — Sumarização progressiva de processo longo

```yaml
id: PR-2026-009
titulo: "Sumarização progressiva de processo longo"
materia: MAT.GERAL
funcao: FN.RESUMO
tags: [autos-volumosos, chunking, processo-longo]
classificacao_risco: medio
nivel_supervisao: revisao_critica
publico_alvo: [area-fim, magistratura]
status: ativo
```

> Resume processo extenso por trechos, consolidando síntese final estruturada.

### Quando usar

Autos com mais de 200 páginas, em que o context window de um único prompt é insuficiente. Pré-leitura para magistrado.

### Prompt — Etapa 1 (por trecho)

```
PAPEL: Analista judiciário em pré-leitura de autos.

INSTRUÇÃO: Para o trecho abaixo, extraia em formato estruturado:
- Fatos relevantes citados
- Argumentos jurídicos (sem inventar normativos não citados)
- Pedidos ou decisões mencionados
- Datas e nomes (anonimizados)

CONTEXTO: Trecho de autos volumosos. Outros trechos serão
processados separadamente. Não tente concluir nem decidir.

REGRAS:
- Use apenas o que está no trecho
- INCERTO em ambiguidade
- Confiança ao final

TRECHO ({n}/{total}):
{texto}
```

### Prompt — Etapa 2 (consolidação)

```
PAPEL: Analista judiciário consolidando pré-leitura.

INSTRUÇÃO: A partir das sínteses parciais abaixo (uma por
trecho), consolide um resumo único, em até 600 palavras,
estruturado em:
1. Síntese da causa
2. Linha do tempo (datas-chave)
3. Fatos incontroversos
4. Pontos controvertidos
5. Pedidos
6. Estado processual atual
7. Pontos a verificar pelo magistrado

REGRAS:
- Resolva contradições entre trechos sinalizando: "DIVERGENCIA
  ENTRE TRECHOS A E B: ..."
- Não invente fatos não presentes em nenhum trecho
- Indicador de confiança final

SÍNTESES PARCIAIS:
{sinteses}
```

### Parâmetros

- Temperature: 0.1 (Etapa 1) | 0.2 (Etapa 2)
- Max tokens: conforme volume

### Cuidados

A sumarização progressiva pode perder nuances. Revisão crítica obrigatória, especialmente nos pontos controvertidos.

---

## PR-2026-010 — Comparação entre versões de uma minuta

```yaml
id: PR-2026-010
titulo: "Comparação entre versões de uma minuta"
materia: MAT.GERAL
funcao: FN.REVISAO
tags: [revisao, controle-de-versao, minuta]
classificacao_risco: baixo
nivel_supervisao: leitura
publico_alvo: [area-fim, area-meio]
status: ativo
```

> Identifica e descreve diferenças substantivas entre duas versões de uma minuta.

### Prompt completo

```
PAPEL: Revisor institucional de textos.

INSTRUÇÃO: Compare a versão A e a versão B abaixo. Liste, em
tabela:
| Tipo de mudança | Trecho A | Trecho B | Comentário |

Tipos: ADIÇÃO | REMOÇÃO | ALTERAÇÃO | REFRAÇÃO (mesma ideia,
outra redação)

Ignore mudanças puramente estilísticas (vírgula, quebra de
linha) salvo se afetarem o sentido.

REGRAS:
- Não emita juízo de qualidade
- Apenas descreva
- Confiança ao final

VERSÃO A:
{a}

VERSÃO B:
{b}
```

### Parâmetros

- Temperature: 0.0
- Max tokens: 800

---

## PR-2026-011 — Análise de tese jurídica com argumentos pró e contra

```yaml
id: PR-2026-011
titulo: "Análise de tese jurídica com argumentos pró e contra"
materia: MAT.GERAL
funcao: FN.PESQUISA
tags: [pesquisa-juridica, tese, contra-argumento, chain-of-thought]
classificacao_risco: alto
nivel_supervisao: revisao_dupla
publico_alvo: [area-fim, magistratura]
status: ativo
```

> Estrutura raciocínio jurídico em cinco etapas, listando argumentos pró e contra uma tese.

### Quando usar

Apoio a estudo de tese antes de petição, despacho ou decisão. Ferramenta de **brainstorming estruturado**, não de fundamentação direta.

### Quando NÃO usar

Para citar como fundamentação em ato judicial. A IA pode citar normativos inexistentes — qualquer citação deve ser verificada nos repositórios oficiais.

### Prompt completo

```
PAPEL: Pesquisador jurídico com prática no contexto judicial
brasileiro.

INSTRUÇÃO: Analise a questão abaixo seguindo EXATAMENTE estas
cinco etapas:

ETAPA 1 — ENQUADRAMENTO: ramo do direito, matéria, dispositivos
legais potencialmente aplicáveis.

ETAPA 2 — ARGUMENTOS A FAVOR DA TESE A: liste com
fundamentação.

ETAPA 3 — ARGUMENTOS CONTRA A TESE A (a favor da tese B):
liste com fundamentação.

ETAPA 4 — ESTADO DA JURISPRUDÊNCIA: se você tem conhecimento
sobre o posicionamento do STJ ou do STF, indique. Caso
contrário, escreva exatamente: "JURISPRUDÊNCIA: VERIFICAR NOS
REPOSITÓRIOS OFICIAIS."

ETAPA 5 — CONCLUSÃO: indique qual tese é, à luz do
enquadramento, mais sustentável e por quê, com ressalvas.

REGRAS:
- Não invente acórdão, número de processo, nome de relator
- Não invente lei ou artigo que você não tem certeza
- Indique nível de confiança em cada etapa

QUESTÃO:
{questao}
```

### Parâmetros

- Temperature: 0.3
- Max tokens: 1500

### Cuidados — risco alto

Toda citação normativa deve ser verificada antes de uso. **Revisão dupla** (servidor + magistrado, ou servidor + supervisor designado) é obrigatória antes de qualquer aproveitamento em peça processual.

### Conformidade

Res. CNJ nº 615/2025, art. 4º: a IA é apoio. Decisão jurídica é humana.

---

## PR-2026-012 — Verificação de citação normativa em texto

```yaml
id: PR-2026-012
titulo: "Verificação de citação normativa em texto"
materia: MAT.GERAL
funcao: FN.REVISAO
tags: [verificacao, normativos, qualidade-de-texto]
classificacao_risco: medio
nivel_supervisao: revisao_critica
publico_alvo: [area-fim, area-meio]
status: ativo
```

> Lista todas as citações normativas em um texto e sinaliza as que parecem suspeitas, recomendando verificação nos repositórios oficiais.

### Prompt completo

```
PAPEL: Revisor institucional, com função de detectar citação
normativa improvável ou imprecisa.

INSTRUÇÃO: Liste, em tabela, todas as referências normativas
do texto abaixo (leis, decretos, súmulas, resoluções, atos do
CNJ, jurisprudência específica).

| Citação | Tipo | Status |

Status pode ser:
- "OK" — referência consistente, sem motivo aparente para
  verificação adicional
- "VERIFICAR" — citação aparentemente verossímil; recomenda-se
  conferência nos repositórios oficiais antes de aproveitar
- "ALERTA" — citação com sinais fortes de implausibilidade
  (incompatibilidade entre número e tipo, número fora dos
  padrões, etc.)

REGRAS:
- Não tente VALIDAR a referência por si — apenas sinalize
- Para qualquer citação que sustente argumento central,
  classifique como "VERIFICAR"
- Confiança ao final

TEXTO:
{texto}
```

### Parâmetros

- Temperature: 0.0
- Max tokens: 800

### Cuidados

Este prompt **não substitui** a verificação manual. Ele é uma triagem de risco; a confirmação se dá nos repositórios oficiais (Planalto, STF, STJ, TRF5, CNJ).

---

## PR-2026-013 — Geração de roteiro para reunião institucional

```yaml
id: PR-2026-013
titulo: "Geração de roteiro para reunião institucional"
materia: MAT.GESTAO
funcao: FN.MINUTA
tags: [reuniao, pauta, gestao]
classificacao_risco: baixo
nivel_supervisao: leitura
publico_alvo: [area-meio]
status: ativo
```

> Produz roteiro estruturado de reunião com tempo por bloco, decisões esperadas e responsáveis.

### Prompt completo

```
PAPEL: Assessor de gestão.

INSTRUÇÃO: Produza roteiro de reunião institucional a partir
do objetivo abaixo. Inclua, em tabela:
| Bloco | Tempo | Atividade | Decisão esperada | Responsável |

Adicione:
- Pré-leitura recomendada
- Materiais necessários
- Próximos passos típicos pós-reunião

OBJETIVO:
{objetivo}

CONTEXTO:
{contexto}

REGRAS:
- Tempo total respeitando o que o usuário informou
- Confiança ao final
```

### Parâmetros

- Temperature: 0.3
- Max tokens: 600

---

## PR-2026-014 — Anonimização orientada de documento antes de envio à IA

```yaml
id: PR-2026-014
titulo: "Anonimização orientada de documento antes de envio à IA"
materia: MAT.GERAL
funcao: FN.CONVERSAO
tags: [lgpd, anonimizacao, cnj-615, pre-processamento]
classificacao_risco: medio
nivel_supervisao: revisao_dupla
publico_alvo: [area-fim, area-meio]
status: ativo
```

> Apoia a anonimização manual de um documento, listando os trechos identificáveis e sugerindo substituição neutra.

### Quando usar

Servidor está prestes a enviar documento para IA externa e quer um apoio para detectar dado pessoal não anonimizado. **Não é** anonimização automática — é triagem.

### Quando NÃO usar

Para documentos sob sigilo ou segredo de justiça — esses não vão para APIs externas, mesmo após anonimização. Para anonimização em escala — use ferramenta dedicada.

### Prompt completo

```
PAPEL: Auditor de privacidade que apoia servidor a triar dados
pessoais em documento.

INSTRUÇÃO: Para o documento abaixo, liste em tabela cada
trecho que contém dado pessoal identificável e a substituição
neutra sugerida.

| # | Trecho original (curto) | Tipo de dado | Substituição sugerida |

Tipos a procurar: nome, CPF, RG, CNPJ, endereço, telefone,
e-mail, dado bancário, dado de saúde (CID, exame, diagnóstico),
data de nascimento, dado de menor, número de processo se
indicar sigilo, fotografia descrita, qualquer outro dado
identificável.

REGRAS:
- NÃO produza o documento anonimizado — apenas a tabela
- Para dúvida, classifique como dado a verificar
- Confiança ao final

DOCUMENTO:
{texto}
```

### Parâmetros

- Temperature: 0.0
- Max tokens: 1200

### Cuidados — revisão dupla obrigatória

Após receber a tabela, o servidor deve:
1. Aplicar manualmente as substituições no documento;
2. Conferir se nenhum item passou despercebido;
3. Pedir a um colega que faça leitura final antes do envio.

### Conformidade

Res. CNJ nº 615/2025, art. 7º. LGPD, art. 5º, III; art. 7º, II e III.

---

## PR-2026-015 — Estruturação de dados não estruturados em planilha

```yaml
id: PR-2026-015
titulo: "Estruturação de dados não estruturados em planilha"
materia: MAT.GESTAO
funcao: FN.CONVERSAO
tags: [planilha, csv, automacao, indicadores]
classificacao_risco: baixo
nivel_supervisao: revisao_critica
publico_alvo: [area-meio]
status: ativo
```

> Converte texto livre (e-mails, anotações, atas) em estrutura tabular CSV/Markdown.

### Prompt completo

```
PAPEL: Analista de dados de gestão judiciária.

INSTRUÇÃO: A partir do texto livre abaixo, extraia dados em
tabela com as colunas:
{lista_de_colunas}

REGRAS:
- Uma linha por entidade ou registro identificado
- Se algum campo não constar, escreva "NAO_CONSTA"
- Não invente valor
- Confiança ao final
- Devolva também em CSV pronto para colar em planilha

TEXTO:
{texto}
```

### Parâmetros

- Temperature: 0.0
- Max tokens: 1000

### Cuidados

Conferir manualmente algumas linhas antes de assumir o restante. A IA pode confundir entidades semelhantes.

---

## PR-2026-016 — Tradução de linguagem técnica para linguagem cidadã

```yaml
id: PR-2026-016
titulo: "Tradução de linguagem técnica para linguagem cidadã"
materia: MAT.GERAL
funcao: FN.CONVERSAO
tags: [linguagem-simples, comunicacao-com-cidadao, acessibilidade]
classificacao_risco: medio
nivel_supervisao: revisao_critica
publico_alvo: [area-fim, area-meio]
status: ativo
```

> Reescreve trecho técnico-jurídico em linguagem acessível ao cidadão, sem siglas, sem jargão, sem perda de exatidão essencial.

### Quando usar

Atendimento ao público. Comunicação ao jurisdicionado. Material informativo para a sociedade.

### Quando NÃO usar

Para substituir o ato técnico em si. A versão cidadã é **complemento**, não substituta da peça oficial.

### Prompt completo

```
PAPEL: Comunicador público com prática em linguagem cidadã.

INSTRUÇÃO: Reescreva o trecho abaixo em linguagem cidadã, com
até 60% do tamanho original. Mantenha:
- A informação essencial
- A exatidão sobre prazos, direitos, ações que o cidadão deve
  tomar

Remova:
- Siglas (substitua pelo que elas significam, ou retire)
- Jargão técnico (substitua por equivalente cotidiano)
- Frases longas (quebre em frases curtas)

REGRAS:
- NÃO invente direito ou prazo
- NÃO simplifique a ponto de mudar o sentido
- Não diga o nome de órgãos pelas siglas (CNJ, TRF5, JFCE)
  na primeira citação
- Confiança ao final

TEXTO ORIGINAL:
{texto}
```

### Parâmetros

- Temperature: 0.4
- Max tokens: 600

### Cuidados

A tradução cidadã exige revisão por servidor que conheça o conteúdo, justamente para garantir que a simplificação não levou a perda de exatidão jurídica.

---

## PR-2026-017 — Roteiro de entrevista para descoberta de problemas operacionais

```yaml
id: PR-2026-017
titulo: "Roteiro de entrevista para descoberta de problemas"
materia: MAT.GESTAO
funcao: FN.DIDATICA
tags: [discovery, design-thinking, gnova, descoberta]
classificacao_risco: baixo
nivel_supervisao: leitura
publico_alvo: [area-meio]
status: ativo
```

> Gera roteiro de entrevista qualitativa para fase de descoberta de problemas, no padrão dos manuais do INOVAJUS.

### Prompt completo

```
PAPEL: Pesquisador de descoberta operacional, no estilo da
escola GNova/ENAP.

INSTRUÇÃO: Produza roteiro de entrevista de até 45 minutos
para descobrir problemas operacionais em torno do tema abaixo.
Inclua:

1. Bloco de aquecimento (3 a 5 perguntas leves)
2. Bloco de mapeamento da rotina (5 a 7 perguntas)
3. Bloco de dor / fricção (5 a 7 perguntas, partindo do
   concreto)
4. Bloco de tentativas anteriores (3 a 5 perguntas)
5. Bloco de fechamento (2 a 3 perguntas)

Para cada pergunta:
- Pergunta principal
- Pergunta de aprofundamento
- O que NÃO perguntar (evitando tendenciar)

TEMA:
{tema}

REGRAS:
- Perguntas abertas
- Sem pressuposto de solução
- Confiança ao final
```

### Parâmetros

- Temperature: 0.4
- Max tokens: 1000

---

## PR-2026-018 — Checklist a partir de norma ou rotina interna

```yaml
id: PR-2026-018
titulo: "Checklist a partir de norma ou rotina interna"
materia: MAT.GERAL
funcao: FN.CONVERSAO
tags: [checklist, rotina, procedimento]
classificacao_risco: baixo
nivel_supervisao: revisao_critica
publico_alvo: [area-fim, area-meio]
status: ativo
```

> Converte texto normativo ou descrição de rotina em checklist operacional.

### Prompt completo

```
PAPEL: Analista de processos com prática em padronização.

INSTRUÇÃO: Converta o texto abaixo em checklist operacional.

FORMATO:
- Lista numerada de até 12 itens
- Cada item: verbo de ação no infinitivo + objeto + critério
  observável
- Itens condicionais marcados como "(SE [condição])"
- Indicar item que exige decisão humana com "[DECISÃO HUMANA]"

REGRAS:
- Não invente etapa não presente no texto
- Se houver lacuna na descrição original, sinalize "LACUNA:
  ..." em item separado
- Confiança ao final

TEXTO:
{texto}
```

### Parâmetros

- Temperature: 0.1
- Max tokens: 500

---

## PR-2026-019 — Síntese de notícia jurídica para boletim interno

```yaml
id: PR-2026-019
titulo: "Síntese de notícia jurídica para boletim interno"
materia: MAT.GERAL
funcao: FN.RESUMO
tags: [boletim, comunicacao-interna, atualidade-juridica]
classificacao_risco: baixo
nivel_supervisao: leitura
publico_alvo: [area-fim, area-meio]
status: ativo
```

> Resume notícia jurídica em formato de boletim interno (3 blocos, até 150 palavras).

### Prompt completo

```
PAPEL: Editor de boletim institucional jurídico.

INSTRUÇÃO: Resuma a notícia abaixo em até 150 palavras, no
formato:

(1) Manchete em uma linha
(2) Síntese em 3 frases (o que mudou, quem é afetado, quando
    passa a valer)
(3) "Por que importa" — em 1 frase, conexão com o trabalho da
    JFCE ou da Justiça Federal em geral

REGRAS:
- Tom institucional sóbrio, sem opinião
- Citação literal apenas entre aspas
- Não invente data, número, autor
- Confiança ao final

NOTÍCIA:
{texto}
```

### Parâmetros

- Temperature: 0.2
- Max tokens: 350

---

## PR-2026-020 — Geração de pauta para sessão de capacitação

```yaml
id: PR-2026-020
titulo: "Geração de pauta para sessão de capacitação"
materia: MAT.GESTAO
funcao: FN.DIDATICA
tags: [capacitacao, pauta, educacao-corporativa]
classificacao_risco: baixo
nivel_supervisao: revisao_critica
publico_alvo: [area-meio]
status: ativo
```

> Estrutura pauta de sessão de capacitação com objetivos de aprendizagem, blocos com tempo, exercícios e avaliação.

### Prompt completo

```
PAPEL: Designer instrucional para o setor público.

INSTRUÇÃO: Produza pauta de sessão de capacitação a partir do
briefing abaixo. Inclua:

1. Objetivos de aprendizagem (verbo + critério observável)
2. Pré-requisitos do participante
3. Blocos com minutagem detalhada
4. Pelo menos um exercício prático por bloco
5. Avaliação (de reação e de aplicação)
6. Material de apoio recomendado

BRIEFING:
{briefing}

REGRAS:
- 70% prática, 30% teoria como meta
- Exemplos sempre do contexto judicial
- Avaliação por aplicação, não por prova teórica
- Confiança ao final
```

### Parâmetros

- Temperature: 0.3
- Max tokens: 800

---

## Notas finais

- **Origem dos prompts:** PR-2026-001 a 008 derivam diretamente do banco de exercícios da Edição #1 da Oficina Prompt Lab (validados em uso). Os 12 demais foram propostos pela Coordenação para cobrir lacunas de função e matéria detectadas no plano de trabalho.
- **Revisão:** todos os 20 prompts deverão passar por uma rodada de execução em condições reais nos primeiros 60 dias após o lançamento. Achados serão consolidados em revisão v1.1 do catálogo.
- **Coautoria:** os primeiros submissores que validarem prompts em uso real serão registrados no metadado `autores` da ficha correspondente, mediante consentimento.

---

*Coordenação do Eixo III — INOVAJUS — JFCE — maio de 2026.*
