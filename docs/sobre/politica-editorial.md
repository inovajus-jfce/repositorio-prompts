# Política Editorial do Repositório de Prompts Jurídicos da JFCE

> **Documento institucional que rege a aceitação, validação, publicação e remoção de prompts no Repositório do Eixo III do INOVAJUS.**
> Versão 1.0 — maio de 2026.
> Ação 4.1 do Plano de Trabalho 2026 — Eixo III.

## 1. Objeto

Esta Política estabelece os princípios, critérios, fluxos e responsabilidades que regem a operação do Repositório de Prompts Jurídicos da Justiça Federal no Ceará — produto institucional do Eixo III do INOVAJUS, em atenção ao KR 2.5.4 dos OKRs da seccional, à ação 6.2 do Plano Nacional de Inovação da Justiça Federal e à Resolução CNJ nº 615/2025.

## 2. Princípios

A operação do Repositório observa os seguintes princípios:

I — **Utilidade pública.** O Repositório existe para que servidores e magistrados, da JFCE e de outras unidades da Justiça Federal, encontrem prompts confiáveis e diretamente aplicáveis ao trabalho judicial e administrativo;

II — **Integridade institucional.** Toda submissão é validada antes da publicação. Não há publicação automática;

III — **Conformidade normativa.** Todo prompt e todo exemplo associado observa a Resolução CNJ nº 615/2025, a LGPD e as demais normas aplicáveis ao Poder Judiciário;

IV — **Supervisão humana.** O Repositório recomenda explicitamente, em cada ficha, o nível de supervisão exigido pelo prompt — não há prompt no Repositório que se proponha a substituir decisão humana;

V — **Transparência.** Cada decisão de publicação, alteração ou remoção fica registrada em histórico público, auditável por servidor, magistrado, parceiro ou órgão de controle;

VI — **Cooperação.** O Repositório é alimentado pela comunidade de servidores e magistrados da seccional; submissões externas qualificadas, oriundas da Rede de Inovação ou de instituições parceiras, são bem-vindas mediante avaliação;

VII — **Sobriedade institucional.** A linguagem das fichas é técnica, sóbria, sem promessas exageradas sobre o que a IA é capaz de fazer.

## 3. Estrutura de governança

| Papel | Responsabilidade |
|---|---|
| **Coordenação do Eixo III** | Curadoria geral, decisão sobre publicação, alteração e remoção; comunicação institucional do Repositório |
| **Multiplicadores** (após formação — Ação 1.3) | Co-curadoria de prompts da matéria de sua unidade, mediante delegação formal |
| **Submissores** | Servidores, magistrados, multiplicadores, parceiros — apresentam prompts à curadoria via formulário oficial |
| **Coordenação Geral do INOVAJUS** | Homologação de mudanças estruturais (taxonomia, política editorial, ADRs) |
| **Direção do Foro** | Homologação institucional do Repositório como produto da JFCE |

## 4. Critérios de aceitação

Para ser publicado no Repositório, o prompt deve atender, cumulativamente:

I — Aplicação direta a tarefa do trabalho judicial ou administrativo da Justiça Federal;

II — Estrutura conforme o framework RICE (Papel, Instrução, Contexto, Exemplo);

III — Indicador de confiança e instrução *fail-safe* presentes no corpo do prompt;

IV — Pelo menos um exemplo de uso, claramente marcado como ilustrativo e fictício;

V — Aderência ao template oficial de ficha (Documento de Taxonomia e Template);

VI — Classificação de risco e nível de supervisão recomendado declarados pelo submissor e ratificados pela curadoria;

VII — Vocabulário institucional adequado, livre de jargão local não explicado;

VIII — Verificação de autoria — o submissor é magistrado, servidor, estagiário ou parceiro institucional formal.

## 5. Vedações

É vedada a publicação de prompt que:

I — Contenha dados pessoais reais ou identificáveis em qualquer parte da ficha;

II — Reproduza, ainda que parcialmente, peça processual real, decisão real, laudo real ou outro documento institucional sob qualquer regime de reserva;

III — Induza a IA a produzir jurisprudência, doutrina ou legislação inexistentes;

IV — Sugira ou implique tomada de decisão pela ferramenta sem revisão humana, em violação ao princípio da supervisão (Res. CNJ nº 615/2025, art. 4º);

V — Vise a tarefa proibida ao servidor pela legislação ou pelo regimento interno;

VI — Contenha juízo depreciativo, discriminatório, ofensivo a grupo ou pessoa, ou que viole a dignidade humana;

VII — Tenha conteúdo de natureza partidária, religiosa ou ideológica não compatível com a impessoalidade do serviço público;

VIII — Vise a destinatário externo identificável (pessoa, empresa, autoridade, magistrado nominalmente referidos), salvo quando o destinatário for órgão público em sua função institucional, e ainda assim com cuidados específicos;

IX — Tenha como insumo documento sob sigilo ou segredo de justiça, mesmo que anonimizado.

## 6. Fluxo de submissão

```
                   [Servidor / magistrado / multiplicador / parceiro]
                                        │
                                        ▼
                       [Formulário oficial de submissão]
                       (Microsoft Forms ou equivalente)
                                        │
                                        ▼
                      [Triagem inicial — Coordenação]
                  (24 a 72h úteis: aceita / devolve / rejeita)
                                        │
                  ┌─────────────────────┼─────────────────────┐
                  │                     │                     │
                  ▼                     ▼                     ▼
          [Aceita p/ análise]   [Devolvida ao autor]    [Rejeitada]
          (curadoria detalhada)  (com observações)     (com fundamento)
                  │
                  ▼
        [Validação técnica e normativa]
        (até 10 dias úteis após aceite)
                  │
        ┌─────────┴─────────┐
        ▼                   ▼
  [Publicação no       [Devolução com
   Repositório]         ajustes pedidos]
        │                   │
        ▼                   └── retorna ao fluxo
  [Comunicação ao
   autor + tag de
   coautoria na ficha]
```

### 6.1 Conteúdo do formulário de submissão

O formulário coleta, no mínimo:

- Nome completo e e-mail institucional do submissor
- Unidade de lotação
- Título proposto do prompt
- Síntese (1 a 2 frases)
- Cenário de uso pretendido
- Matéria e função (lista pré-definida, com possibilidade de marcar "outra")
- Tags sugeridas (até 5)
- Texto integral do prompt
- Variáveis utilizadas
- Exemplo de input fictício
- Exemplo de output esperado
- Parâmetros recomendados (modelo, temperature, etc.)
- Riscos conhecidos / situações em que o prompt falha
- Classificação de risco proposta pelo submissor
- Nível de supervisão recomendada
- Declaração de que o conteúdo é original ou está livre de restrições autorais
- Declaração de que nenhum dado pessoal real consta no exemplo

### 6.2 Triagem inicial

A triagem ocorre em até 72 horas úteis após a submissão. Resultados possíveis:

- **Aceito para análise** — segue para curadoria detalhada
- **Devolvido ao autor** — observação curta indicando o que ajustar (campos faltantes, exemplo identificável, etc.)
- **Rejeitado** — fundamento normativo da rejeição (Vedações, item 5)

### 6.3 Curadoria detalhada

A curadoria detalhada ocorre em até 10 dias úteis a partir do aceite e abrange:

- Conferência das oito condições de aceitação (item 4);
- Conferência das nove vedações (item 5);
- Verificação normativa (Res. CNJ nº 615/2025, LGPD, normativos da matéria);
- Verificação técnica do prompt — execução com pelo menos três entradas distintas para confirmar consistência;
- Validação da classificação de risco e do nível de supervisão;
- Padronização da redação da síntese;
- Atribuição do identificador `PR-AAAA-NNN`;
- Composição da ficha conforme template;
- Publicação como commit no repositório, com mensagem descritiva.

### 6.4 Comunicação ao submissor

Em todas as decisões — aceite, devolução, rejeição, publicação, alteração, remoção — o submissor recebe comunicação por e-mail institucional, com fundamento e, quando aplicável, link para a ficha publicada.

A coautoria é registrada em metadado da ficha sempre que o submissor consinta.

## 7. Manutenção do acervo

### 7.1 Revisão periódica

Toda ficha é revisada **a cada 12 meses**, ou antes se houver:

- Alteração normativa relevante (nova resolução, lei, ato CNJ, ato da seccional);
- Relato consistente de falha do prompt por mais de um servidor;
- Submissão de versão melhorada por servidor ou multiplicador.

A revisão pode resultar em mudança de versão, de status ou de classificação.

### 7.2 Mudança de status

| De | Para | Quando |
|---|---|---|
| `ativo` | `revisao` | Suspeita de falha; aguarda análise |
| `ativo` | `aposentado` | Substituído por versão melhor; ou prompt deixou de ser recomendado |
| `revisao` | `ativo` | Revisão concluída sem alterações estruturais |
| `revisao` | `aposentado` | Revisão concluiu pela inadequação do prompt |

Prompts aposentados permanecem acessíveis por URL direta para fins de auditoria, mas não aparecem em listagens nem em busca padrão.

### 7.3 Remoção excepcional

Em caráter excepcional, a Coordenação pode remover ficha integralmente, sem manter histórico público, em casos de:

- Vazamento inadvertido de dado pessoal real apesar da curadoria;
- Determinação de autoridade superior;
- Determinação judicial.

A remoção excepcional é registrada em ADR específica, com fundamentação reservada quando necessário.

## 8. Atribuição e direito autoral

- Os prompts são publicados sob **licença institucional aberta**, permitindo uso, adaptação e redistribuição **dentro do Poder Judiciário brasileiro**, com citação de origem (JFCE — INOVAJUS — Eixo III) e referência ao identificador da ficha;
- Servidores, magistrados, estagiários e parceiros que submetem prompts mantêm o crédito de autoria; a JFCE detém os direitos institucionais sobre o acervo;
- Uso por terceiros fora do Poder Judiciário deve ser comunicado à Coordenação do Eixo, e pode ser autorizado mediante manifestação de interesse, observada a finalidade compatível com a missão institucional;
- O Repositório, como obra agregadora, é creditado à Justiça Federal no Ceará — INOVAJUS — Eixo III.

## 9. Tratamento de dados pessoais

O Repositório trata, como dados pessoais relacionados ao seu funcionamento:

- Nome e e-mail institucional do submissor (finalidade: comunicação sobre a submissão e crédito de autoria);
- Histórico de versões e curadoria de cada ficha (finalidade: auditoria e accountability).

A finalidade é institucional. O fundamento legal é o art. 7º, II e III, da LGPD (cumprimento de obrigação legal e execução de políticas públicas pela administração pública). A retenção observa a tabela de temporalidade da seccional para documentos institucionais. O encarregado pelo tratamento é o Encarregado de Dados da JFCE, conforme designação institucional.

Não são tratados, em hipótese alguma:

- Dados pessoais do jurisdicionado, nem aqueles de terceiros não institucionais;
- Dados sensíveis (saúde, religião, ideologia, etc.);
- Dados de pessoas a partir de exemplos didáticos — todos os exemplos são fictícios e marcados como tal.

## 10. Conformidade com a Resolução CNJ nº 615/2025

O Repositório é instrumento de promoção da supervisão humana sobre o uso de IA na Justiça Federal no Ceará, conforme o art. 4º da Resolução CNJ nº 615/2025. Para isso:

- Toda ficha declara classificação de risco do prompt e nível de supervisão recomendada;
- Toda ficha cita a obrigação de revisão humana antes da incorporação do output a ato administrativo ou processual;
- A taxonomia é revisada à luz das atualizações da Resolução e dos atos do CNJ que a complementam;
- Os relatórios trimestrais à Coordenação Geral do INOVAJUS reportam métricas do Repositório (acervo, uso, citações), permitindo auditoria contínua.

## 11. Métricas e relatório

A Coordenação do Eixo mantém indicadores mensais do Repositório, divulgados nas publicações periódicas (Ação 2.2) e nos relatórios trimestrais:

- Quantidade de prompts ativos por matéria e por função;
- Quantidade de submissões recebidas, aceitas e rejeitadas;
- Tempo médio entre submissão e publicação;
- Número de unidades distintas que submeteram prompts;
- Citações do Repositório em outras unidades da JFCE e em outras seccionais (autodeclaradas).

## 12. Disposições transitórias

I — A presente Política entra em vigor com o lançamento da plataforma, previsto para maio de 2026;

II — A primeira carga do Repositório, de 20 prompts, é composta por prompts originados das oficinas Prompt Lab, do banco didático da edição #1 e da prática consolidada do coordenador. Esses prompts são considerados publicados sob esta Política desde o lançamento;

III — Esta Política é revisada anualmente, em janeiro, em paralelo à elaboração do plano de trabalho do ano seguinte;

IV — Em caso de conflito entre esta Política e ato normativo superveniente da JFCE, do TRF5 ou do CNJ, prevalece o ato superveniente, com adequação imediata pela Coordenação.

---

*Política aprovada pela Coordenação do Eixo III em 2026-05-03, submetida à Coordenação Geral do INOVAJUS para homologação.*
