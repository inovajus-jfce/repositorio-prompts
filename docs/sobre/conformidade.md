# Conformidade normativa

Esta página reúne, em um só lugar, **as regras essenciais** que disciplinam o uso de inteligência artificial generativa por servidores e magistrados da Justiça Federal no Ceará — e como o Repositório se apoia nelas.

## Regras de Ouro — handout de uma página

Cinco cuidados que valem para qualquer prompt do acervo:

!!! danger "1. Anonimize antes de enviar"
    Nenhum dado pessoal real (nome, CPF, RG, endereço, número de processo identificável) entra em ferramenta de IA externa. Use o prompt [PR-2026-014](../prompts/PR-2026-014.md) como apoio à triagem.

!!! danger "2. Sigilo não vai para API externa"
    Documentos sob **sigilo, segredo de justiça ou reserva legal** não vão para Claude, ChatGPT ou equivalente — **mesmo anonimizados**. Esses casos exigem ferramenta interna ou tratamento manual.

!!! warning "3. IA é apoio, não decisão"
    Nenhuma saída de IA constitui ato jurisdicional ou administrativo. **Toda decisão é humana.** O prompt produz insumo; servidor revisa; superior hierárquico ratifica quando aplicável.

!!! warning "4. Verifique citação normativa"
    Nunca aproveite citação de lei, decreto, súmula, acórdão ou ato CNJ produzida pela IA sem **conferir nos repositórios oficiais** (Planalto, STF, STJ, TRF5, CNJ). Use o prompt [PR-2026-012](../prompts/PR-2026-012.md) como ponto de partida.

!!! warning "5. Releia procurando sinais de baixa confiança"
    Procure no output as marcas: `INCERTO`, `VERIFICAR`, `NAO_CONSTA`, `AMBIGUO`, e o **indicador de confiança** ao final. Saída sem esses elementos é red flag — o prompt não está bem formulado, ou a IA forçou conclusão sobre dado ausente.

## Resolução CNJ nº 615/2025

A [Resolução nº 615, de 11 de março de 2025](https://atos.cnj.jus.br/atos/detalhar/6010){target=_blank}, do Conselho Nacional de Justiça, regulamentou o uso de inteligência artificial no Poder Judiciário brasileiro.

| Dispositivo | Conteúdo essencial | Como o Repositório atende |
|---|---|---|
| **Art. 4º** | Princípio da supervisão humana | Toda ficha declara `nivel_supervisao` recomendado |
| **Art. 7º** | Tratamento de dados pessoais e LGPD | Vedação a dado pessoal real; orientação de anonimização |
| **Art. 19** | Avaliação de risco antes do uso | Toda ficha declara `classificacao_risco` (baixo/médio/alto) |
| **Art. 21** | Transparência sobre uso de IA | Histórico completo em commit auditável |
| **Art. 23** | Governança e responsabilização | Curadoria identificada; co-autoria registrada |

A taxonomia de risco do Repositório (item 7 da [Taxonomia](taxonomia.md)) traduz a avaliação prevista no art. 19 da Resolução em três níveis aplicáveis pelo servidor.

## LGPD — Lei nº 13.709/2018

A [Lei Geral de Proteção de Dados Pessoais](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm){target=_blank} disciplina o tratamento de dados pessoais por entes públicos e privados.

Pontos críticos para o uso de IA generativa no Poder Judiciário:

| Dispositivo | Conteúdo |
|---|---|
| **Art. 5º, III** | Anonimização — uso de meios técnicos razoáveis para que dado não possa ser associado a indivíduo |
| **Art. 7º, II e III** | Bases legais de tratamento pela administração pública |
| **Art. 11** | Tratamento de dados pessoais sensíveis |
| **Art. 23** | Tratamento de dados pessoais por pessoa jurídica de direito público |
| **Art. 46** | Adoção de medidas de segurança técnicas e administrativas |

Para o uso individual, a regra prática é: **anonimize antes de enviar a qualquer ferramenta de IA externa**. Sigilo, segredo de justiça e dados sensíveis (saúde, religião, ideologia) não vão para API externa, mesmo anonimizados.

## OKRs JFCE — KR 2.5

O Plano Estratégico da Justiça Federal no Ceará prevê, no Resultado-Chave 2.5, ações específicas de governança e operacionalização de IA, incluindo:

- **KR 2.5.4** — Repositório institucional de prompts validados (este produto)

## Plano Nacional de Inovação da JF 2026

O Repositório responde, em particular, a:

- **Ação 2.4** — Capacitação em IA aplicada
- **Ação 4.3** — Diretrizes de uso de IA generativa
- **Ação 6.2** — Compartilhamento de boas práticas entre seccionais
- **Ação 6.3** — Repositórios temáticos da Rede

## Auditabilidade

Toda alteração no Repositório (publicação de ficha, mudança de status, atualização de versão) é registrada como **commit Git assinado e datado**. O histórico completo é público e permanece como log de auditoria de longo prazo.

Para conferência por servidor, parceiro ou órgão de controle:

1. Acesse o [repositório no GitHub](https://github.com/inovajus-jfce/repositorio-prompts)
2. Use a aba *Commits* para ver todas as alterações cronologicamente
3. Cada ficha tem um histórico próprio em sua seção *Histórico*
4. ADRs (Architectural Decision Records) ficam em [`docs/decisoes/`](https://github.com/inovajus-jfce/repositorio-prompts/tree/main/docs/decisoes) do repositório-mãe do Eixo III

## Em caso de incidente

Se você identificou:

- **Dado pessoal real** publicado por engano em alguma ficha
- **Citação normativa fabricada** que escapou da curadoria
- **Vazamento ou suspeita de vazamento** decorrente de uso de prompt do acervo

→ Comunique imediatamente à Coordenação do Eixo III pelos canais institucionais da JFCE. A remoção excepcional segue o item 7.3 da [Política Editorial](politica-editorial.md).

---

*Coordenação do Eixo III — INOVAJUS — JFCE.*
