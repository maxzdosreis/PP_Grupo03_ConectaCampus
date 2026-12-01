# Mapa de impacto por decisão (DEC)

> Gerado por `scripts/gerar_rastreabilidade.py`, não edite à mão; para mudar um vínculo, mude a ficha de origem.

| Identificação | Responsabilidade |
|---|---|
| **Parte da [RAS-01](README.md) • 0.1 • Rascunho** | Autor: Max Zimmermann dos Reis • Revisor: Matheus Cezar Santos • Aprovador: Eduardo Almeida da Cunha |

Para cada DEC, tudo o que muda se a resposta for diferente da opção adotada: RF (campo Decisões das fichas), RNF (Origem), UC e passos (dos RF), US e CA (os que dependem da DEC e os que verificam os RF afetados), TA, endpoints, telas e código. A regressão estimada é o número de TAs a rever. Pronto para virar a seção "Mapa de impacto" de um [CR](../mudancas/modelo-cr.md). Ordem: DEC-13, DEC-05 e DEC-07 primeiro (maior impacto), depois as demais adotadas provisoriamente e, no fim, as decididas.

| DEC | Estado | RF | RNF | US | CA | TA (manuais) | Tipo de mudança |
|---|---|---|---|---|---|---|---|
| [DEC-13](#dec-13) | Decidida | 7 | 0 | 10 | 31 | 31 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-05](#dec-05) | Decidida | 1 | 1 | 7 | 15 | 15 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-07](#dec-07) | Decidida | 6 | 0 | 4 | 22 | 22 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-28](#dec-28) | Adotada provisoriamente | 0 | 0 | 0 | 0 | 0 (0) | editorial |
| [DEC-29](#dec-29) | Adotada provisoriamente | 0 | 0 | 0 | 0 | 0 (0) | editorial |
| [DEC-01](#dec-01) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-02](#dec-02) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-03](#dec-03) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-04](#dec-04) | Decidida | 11 | 6 | 16 | 48 | 48 (2) | decidida: outra resposta só por CR (comportamental) |
| [DEC-05](#dec-05) | Decidida | 1 | 1 | 7 | 15 | 15 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-06](#dec-06) | Decidida | 5 | 1 | 5 | 15 | 15 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-07](#dec-07) | Decidida | 6 | 0 | 4 | 22 | 22 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-08](#dec-08) | Decidida | 0 | 1 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-09](#dec-09) | Decidida | 2 | 0 | 2 | 9 | 9 (1) | decidida: outra resposta só por CR (comportamental) |
| [DEC-10](#dec-10) | Decidida | 2 | 0 | 2 | 6 | 6 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-11](#dec-11) | Decidida | 1 | 1 | 1 | 5 | 5 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-12](#dec-12) | Decidida | 0 | 2 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-13](#dec-13) | Decidida | 7 | 0 | 10 | 31 | 31 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-14](#dec-14) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-15](#dec-15) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-16](#dec-16) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-17](#dec-17) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-18](#dec-18) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-19](#dec-19) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-20](#dec-20) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-21](#dec-21) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-22](#dec-22) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-23](#dec-23) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-24](#dec-24) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-25](#dec-25) | Decidida | 0 | 0 | 0 | 0 | 0 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-26](#dec-26) | Decidida | 3 | 0 | 1 | 7 | 7 (0) | decidida: outra resposta só por CR (comportamental) |
| [DEC-27](#dec-27) | Decidida | 4 | 0 | 1 | 8 | 8 (0) | decidida: outra resposta só por CR (comportamental) |

## <a id="dec-13"></a>DEC-13 · Mudança de situação em relação ao horário da reserva

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-13.md)) |
| **Pergunta** | A mudança de situação deve depender do horário da reserva? Em especial: (1) o Gestor pode [concluir](../glossario.md#concluida) uma reserva cujo término ainda não chegou? (2) pode [confirmar](../glossario.md#confirmada) ou [recusar](../glossario.md#recusada) uma reserva cujo início já passou? (3) o Solicitante ou o Gestor podem [cancelar](../glossario.md#cancelada) depois do início? (4) o que acontece com uma reserva [Solicitada](../glossario.md#solicitada) que ninguém decidiu até a data dela passar? |
| **Opção adotada** | O Gestor só conclui uma reserva a partir do término dela e só recusa ou cancela uma reserva antes do início dela; confirmar, o cancelamento pelo Solicitante e a ocupação do horário pela Solicitada não decidida não dependem do horário. |
| **Responsável** | Max Zimmermann dos Reis (grupo), com o professor como representante do cliente. |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 31 TAs a rever (0 manuais), de 31 CAs em 10 histórias: 15 CAs dependem diretamente da DEC e 16 verificam os RF afetados |

- **RF:** [RF-16](matriz.md#rf-16), [RF-17](matriz.md#rf-17), [RF-18](matriz.md#rf-18), [RF-19](matriz.md#rf-19), [RF-20](matriz.md#rf-20), [RF-21](matriz.md#rf-21), [RF-24.1](matriz.md#rf-24-1)
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):**
  - RF-16: [UC-07](../casos-de-uso/README.md#uc-07) · fluxo principal — [UC-07 passo 2](../casos-de-uso/fichas-resumidas.md#uc07-p2), [UC-08 passo 3](../casos-de-uso/fichas-resumidas.md#uc08-p3), [UC-10 passo 2](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#p2)
  - RF-17: [UC-17](../casos-de-uso/README.md#uc-17) · fluxo principal — [UC-10 passos 1 a 8, variação UC-17](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#v-uc-17)
  - RF-18: [UC-18](../casos-de-uso/README.md#uc-18) · fluxo principal — [UC-10 passos 1 a 8, variação UC-18](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#v-uc-18)
  - RF-19: [UC-19](../casos-de-uso/README.md#uc-19) · fluxo principal — [UC-10 passos 1 a 8, variação UC-19](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#v-uc-19)
  - RF-20: [UC-11](../casos-de-uso/README.md#uc-11) · fluxo principal (pelo Gestor) — [UC-10 passos 1 a 8, variação UC-11](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#v-uc-11)
  - RF-21: [UC-11](../casos-de-uso/README.md#uc-11) · fluxo principal (pelo Solicitante, na própria) — [UC-10 passos 1 a 8, variação UC-11](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#v-uc-11)
  - RF-24.1: [UC-10](../casos-de-uso/README.md#uc-10) · exceção (herdada pelos filhos) — [UC-10 E6.8](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#e6-8)
- **US:** [US-07](../historias/US-07-desativar-e-reativar-espaco.md), [US-08](../historias/US-08-solicitar-reserva.md), [US-10](../historias/US-10-acompanhar-minhas-reservas.md), [US-11](../historias/US-11-acompanhar-todas-as-reservas.md), [US-12](../historias/US-12-ver-detalhe-e-historico.md), [US-13](../historias/US-13-cancelar-uma-reserva.md), [US-14](../historias/US-14-confirmar-uma-reserva.md), [US-15](../historias/US-15-recusar-uma-reserva.md), [US-16](../historias/US-16-concluir-uma-reserva.md), [US-20](../historias/US-20-cancelar-qualquer-reserva.md)
- **CA que dependem da DEC:** US-08: [CA-23](../historias/US-08-solicitar-reserva.md#us-08-ca-23); US-13: [CA-01](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-01), [CA-02](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-02); US-14: [CA-01](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-01), [CA-03](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-03), [CA-04](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-04); US-15: [CA-01](../historias/US-15-recusar-uma-reserva.md#us-15-ca-01), [CA-03](../historias/US-15-recusar-uma-reserva.md#us-15-ca-03), [CA-07](../historias/US-15-recusar-uma-reserva.md#us-15-ca-07); US-16: [CA-01](../historias/US-16-concluir-uma-reserva.md#us-16-ca-01), [CA-02](../historias/US-16-concluir-uma-reserva.md#us-16-ca-02), [CA-04](../historias/US-16-concluir-uma-reserva.md#us-16-ca-04), [CA-07](../historias/US-16-concluir-uma-reserva.md#us-16-ca-07); US-20: [CA-02](../historias/US-20-cancelar-qualquer-reserva.md#us-20-ca-02), [CA-03](../historias/US-20-cancelar-qualquer-reserva.md#us-20-ca-03)
- **CA dos RF afetados (regressão):** US-07: [CA-04](../historias/US-07-desativar-e-reativar-espaco.md#us-07-ca-04); US-10: [CA-02](../historias/US-10-acompanhar-minhas-reservas.md#us-10-ca-02); US-11: [CA-03](../historias/US-11-acompanhar-todas-as-reservas.md#us-11-ca-03); US-12: [CA-01](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-01), [CA-04](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-04); US-13: [CA-03](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-03), [CA-04](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-04), [CA-07](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-07); US-14: [CA-02](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-02), [CA-05](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-05), [CA-09](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-09), [CA-10](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-10); US-15: [CA-02](../historias/US-15-recusar-uma-reserva.md#us-15-ca-02); US-16: [CA-03](../historias/US-16-concluir-uma-reserva.md#us-16-ca-03), [CA-05](../historias/US-16-concluir-uma-reserva.md#us-16-ca-05); US-20: [CA-01](../historias/US-20-cancelar-qualquer-reserva.md#us-20-ca-01)
- **TA:** [TA-61](../historias/US-07-desativar-e-reativar-espaco.md#ta-61), [TA-89](../historias/US-08-solicitar-reserva.md#ta-89), [TA-104](../historias/US-10-acompanhar-minhas-reservas.md#ta-104), [TA-117](../historias/US-11-acompanhar-todas-as-reservas.md#ta-117), [TA-125](../historias/US-12-ver-detalhe-e-historico.md#ta-125), [TA-128](../historias/US-12-ver-detalhe-e-historico.md#ta-128), [TA-137](../historias/US-13-cancelar-uma-reserva.md#ta-137), [TA-138](../historias/US-13-cancelar-uma-reserva.md#ta-138), [TA-139](../historias/US-13-cancelar-uma-reserva.md#ta-139), [TA-140](../historias/US-13-cancelar-uma-reserva.md#ta-140), [TA-143](../historias/US-13-cancelar-uma-reserva.md#ta-143), [TA-147](../historias/US-14-confirmar-uma-reserva.md#ta-147), [TA-148](../historias/US-14-confirmar-uma-reserva.md#ta-148), [TA-149](../historias/US-14-confirmar-uma-reserva.md#ta-149), [TA-150](../historias/US-14-confirmar-uma-reserva.md#ta-150), [TA-151](../historias/US-14-confirmar-uma-reserva.md#ta-151), [TA-155](../historias/US-14-confirmar-uma-reserva.md#ta-155), [TA-156](../historias/US-14-confirmar-uma-reserva.md#ta-156), [TA-161](../historias/US-15-recusar-uma-reserva.md#ta-161), [TA-162](../historias/US-15-recusar-uma-reserva.md#ta-162), [TA-163](../historias/US-15-recusar-uma-reserva.md#ta-163), [TA-167](../historias/US-15-recusar-uma-reserva.md#ta-167), [TA-170](../historias/US-16-concluir-uma-reserva.md#ta-170), [TA-171](../historias/US-16-concluir-uma-reserva.md#ta-171), [TA-172](../historias/US-16-concluir-uma-reserva.md#ta-172), [TA-173](../historias/US-16-concluir-uma-reserva.md#ta-173), [TA-174](../historias/US-16-concluir-uma-reserva.md#ta-174), [TA-176](../historias/US-16-concluir-uma-reserva.md#ta-176), [TA-190](../historias/US-20-cancelar-qualquer-reserva.md#ta-190), [TA-191](../historias/US-20-cancelar-qualquer-reserva.md#ta-191), [TA-192](../historias/US-20-cancelar-qualquer-reserva.md#ta-192)
- **Endpoint ou tela:** `GET /api/reservas/`; `GET /api/reservas/{id}/`; `/reservas`; `/reservas/:reservaId`; `PATCH /api/reservas/{id}/situacao/`
- **Código:** `reservas/domain/reserva.py::Reserva.acoes_permitidas_para`, `reservas/domain/situacao.py::transicoes_a_partir_de`, `reservas/api/serializers.py::ReservaSaidaSerializer.get_acoes_disponiveis`, `reservas/application/casos_de_uso.py::AlterarSituacaoReserva.executar`, `reservas/domain/reserva.py::Reserva.alterar_situacao`, `reservas/domain/situacao.py::SITUACOES_QUE_EXIGEM_MOTIVO`, `reservas/domain/situacao.py::DESTINOS_POR_PAPEL`, `reservas/domain/situacao.py::momento_permite`, `reservas/domain/excecoes.py::ConclusaoAntesDoTermino`, `reservas/domain/excecoes.py::MudancaAposOInicio`

## <a id="dec-05"></a>DEC-05 · Histórico só com mudanças efetivas

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-05.md)) |
| **Pergunta** | Uma tentativa recusada de mudar a situação de uma reserva (perfil sem permissão, transição não permitida, motivo ausente) precisa ficar registrada? Se sim, onde e quem a consulta? |
| **Opção adotada** | Toda tentativa recusada de mudar a situação de uma reserva visível ao ator fica no histórico dessa reserva, com ator, momento, situação pedida, resultado e código do erro, sem mudar a situação. |
| **Responsável** | Max Zimmermann dos Reis (grupo), com o professor. |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 15 TAs a rever (0 manuais), de 15 CAs em 7 histórias: 11 CAs dependem diretamente da DEC e 4 verificam os RF afetados |

- **RF:** [RF-22](matriz.md#rf-22)
- **RNF:** [RNF-R02](../requisitos/rnf.md#rnf-r02)
- **UC (passo, alternativa ou exceção):**
  - RF-22: [UC-09](../casos-de-uso/README.md#uc-09) · fluxo principal (UC-13 grava o que UC-09 mostra) — [UC-09 passo 3](../casos-de-uso/fichas-resumidas.md#uc09-p3), [UC-04 passo 10](../casos-de-uso/UC-04-solicitar-reserva.md#p10), [UC-10 passo 7](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#p7)
- **US:** [US-08](../historias/US-08-solicitar-reserva.md), [US-12](../historias/US-12-ver-detalhe-e-historico.md), [US-13](../historias/US-13-cancelar-uma-reserva.md), [US-14](../historias/US-14-confirmar-uma-reserva.md), [US-15](../historias/US-15-recusar-uma-reserva.md), [US-16](../historias/US-16-concluir-uma-reserva.md), [US-20](../historias/US-20-cancelar-qualquer-reserva.md)
- **CA que dependem da DEC:** US-08: [CA-25](../historias/US-08-solicitar-reserva.md#us-08-ca-25); US-12: [CA-03](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-03), [CA-10](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-10), [CA-11](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-11); US-13: [CA-08](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-08), [CA-10](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-10); US-14: [CA-11](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-11), [CA-12](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-12); US-15: [CA-08](../historias/US-15-recusar-uma-reserva.md#us-15-ca-08); US-16: [CA-08](../historias/US-16-concluir-uma-reserva.md#us-16-ca-08); US-20: [CA-04](../historias/US-20-cancelar-qualquer-reserva.md#us-20-ca-04)
- **CA dos RF afetados (regressão):** US-12: [CA-02](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-02), [CA-04](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-04), [CA-06](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-06), [CA-09](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-09)
- **TA:** [TA-91](../historias/US-08-solicitar-reserva.md#ta-91), [TA-126](../historias/US-12-ver-detalhe-e-historico.md#ta-126), [TA-127](../historias/US-12-ver-detalhe-e-historico.md#ta-127), [TA-128](../historias/US-12-ver-detalhe-e-historico.md#ta-128), [TA-130](../historias/US-12-ver-detalhe-e-historico.md#ta-130), [TA-133](../historias/US-12-ver-detalhe-e-historico.md#ta-133), [TA-134](../historias/US-12-ver-detalhe-e-historico.md#ta-134), [TA-135](../historias/US-12-ver-detalhe-e-historico.md#ta-135), [TA-144](../historias/US-13-cancelar-uma-reserva.md#ta-144), [TA-146](../historias/US-13-cancelar-uma-reserva.md#ta-146), [TA-157](../historias/US-14-confirmar-uma-reserva.md#ta-157), [TA-158](../historias/US-14-confirmar-uma-reserva.md#ta-158), [TA-168](../historias/US-15-recusar-uma-reserva.md#ta-168), [TA-177](../historias/US-16-concluir-uma-reserva.md#ta-177), [TA-193](../historias/US-20-cancelar-qualquer-reserva.md#ta-193)
- **Endpoint ou tela:** `GET /api/reservas/{id}/historico/`; `/reservas/:reservaId`
- **Código:** `reservas/application/casos_de_uso.py::ConsultarHistoricoDaReserva.executar`, `reservas/domain/registro_de_situacao.py::RegistroDeSituacao`, `reservas/infrastructure/repositorio_django.py::RepositorioReservasDjango.salvar`, `reservas/infrastructure/repositorio_django.py::RepositorioReservasDjango.gravar_tentativa_recusada`, `reservas/domain/reserva.py::Reserva.registrar_tentativa_recusada`

## <a id="dec-07"></a>DEC-07 · Valores das regras de agenda

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-07.md)) |
| **Pergunta** | Em que período do dia os espaços podem ser usados, qual a duração mínima e máxima de uma reserva e com quantos dias de antecedência se pode pedir? Esses limites são os mesmos para todos os espaços e todos os dias? |
| **Opção adotada** | Cada espaço tem o próprio horário de funcionamento, com padrão das 07:00 às 00:00 (o término à meia-noite é o fim do dia da reserva); o pedido sugere 1 hora de duração; a duração mínima (30 minutos), a máxima (3 horas) e a antecedência máxima (30 dias) continuam iguais para todos. |
| **Responsável** | Max Zimmermann dos Reis (grupo), com o professor como representante do cliente. |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 22 TAs a rever (0 manuais), de 22 CAs em 4 histórias: 11 CAs dependem diretamente da DEC e 11 verificam os RF afetados |

- **RF:** [RF-05](matriz.md#rf-05), [RF-06](matriz.md#rf-06), [RF-11.5](matriz.md#rf-11-5), [RF-28](matriz.md#rf-28), [RF-30](matriz.md#rf-30), [RF-31](matriz.md#rf-31)
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):**
  - RF-05: [UC-14](../casos-de-uso/README.md#uc-14) · fluxo principal — [UC-14 passos 1 a 8](../casos-de-uso/UC-14-cadastrar-espaco.md#p1)
  - RF-06: [UC-15](../casos-de-uso/README.md#uc-15) · fluxo principal — [UC-15 passos 1 a 5](../casos-de-uso/fichas-resumidas.md#uc15-p1)
  - RF-11.5: [UC-05](../casos-de-uso/README.md#uc-05) · exceção — [UC-04 E6.1](../casos-de-uso/UC-04-solicitar-reserva.md#e6-1), [E6.2](../casos-de-uso/UC-04-solicitar-reserva.md#e6-2), [E6.3](../casos-de-uso/UC-04-solicitar-reserva.md#e6-3)
  - RF-28: [UC-04](../casos-de-uso/README.md#uc-04) · fluxo principal (as regras aparecem no pedido) — [UC-04 passo 2](../casos-de-uso/UC-04-solicitar-reserva.md#p2), [A2.1](../casos-de-uso/UC-04-solicitar-reserva.md#a2-1), [UC-06 passo 5](../casos-de-uso/fichas-resumidas.md#uc06-p5)
  - RF-30: [UC-06](../casos-de-uso/README.md#uc-06) · fluxo principal — [UC-06 passos 4 e 5](../casos-de-uso/fichas-resumidas.md#uc06-p4), [UC-04 A3.1](../casos-de-uso/UC-04-solicitar-reserva.md#a3-1)
  - RF-31: [UC-06](../casos-de-uso/README.md#uc-06) · alternativa (data que não é reservável) — [UC-06 A4.1](../casos-de-uso/fichas-resumidas.md#uc06-a4-1), [UC-04 A3.1](../casos-de-uso/UC-04-solicitar-reserva.md#a3-1)
- **US:** [US-05](../historias/US-05-cadastrar-espaco.md), [US-06](../historias/US-06-editar-espaco.md), [US-08](../historias/US-08-solicitar-reserva.md), [US-09](../historias/US-09-ver-a-agenda-do-dia.md)
- **CA que dependem da DEC:** US-05: [CA-03](../historias/US-05-cadastrar-espaco.md#us-05-ca-03); US-08: [CA-02](../historias/US-08-solicitar-reserva.md#us-08-ca-02), [CA-03](../historias/US-08-solicitar-reserva.md#us-08-ca-03), [CA-04](../historias/US-08-solicitar-reserva.md#us-08-ca-04), [CA-08](../historias/US-08-solicitar-reserva.md#us-08-ca-08), [CA-13](../historias/US-08-solicitar-reserva.md#us-08-ca-13), [CA-14](../historias/US-08-solicitar-reserva.md#us-08-ca-14), [CA-15](../historias/US-08-solicitar-reserva.md#us-08-ca-15), [CA-16](../historias/US-08-solicitar-reserva.md#us-08-ca-16), [CA-17](../historias/US-08-solicitar-reserva.md#us-08-ca-17); US-09: [CA-05](../historias/US-09-ver-a-agenda-do-dia.md#us-09-ca-05)
- **CA dos RF afetados (regressão):** US-05: [CA-01](../historias/US-05-cadastrar-espaco.md#us-05-ca-01), [CA-04](../historias/US-05-cadastrar-espaco.md#us-05-ca-04); US-06: [CA-01](../historias/US-06-editar-espaco.md#us-06-ca-01), [CA-02](../historias/US-06-editar-espaco.md#us-06-ca-02), [CA-03](../historias/US-06-editar-espaco.md#us-06-ca-03), [CA-09](../historias/US-06-editar-espaco.md#us-06-ca-09); US-08: [CA-06](../historias/US-08-solicitar-reserva.md#us-08-ca-06), [CA-18](../historias/US-08-solicitar-reserva.md#us-08-ca-18); US-09: [CA-01](../historias/US-09-ver-a-agenda-do-dia.md#us-09-ca-01), [CA-02](../historias/US-09-ver-a-agenda-do-dia.md#us-09-ca-02), [CA-03](../historias/US-09-ver-a-agenda-do-dia.md#us-09-ca-03)
- **TA:** [TA-36](../historias/US-05-cadastrar-espaco.md#ta-36), [TA-38](../historias/US-05-cadastrar-espaco.md#ta-38), [TA-39](../historias/US-05-cadastrar-espaco.md#ta-39), [TA-48](../historias/US-06-editar-espaco.md#ta-48), [TA-49](../historias/US-06-editar-espaco.md#ta-49), [TA-50](../historias/US-06-editar-espaco.md#ta-50), [TA-56](../historias/US-06-editar-espaco.md#ta-56), [TA-68](../historias/US-08-solicitar-reserva.md#ta-68), [TA-69](../historias/US-08-solicitar-reserva.md#ta-69), [TA-70](../historias/US-08-solicitar-reserva.md#ta-70), [TA-72](../historias/US-08-solicitar-reserva.md#ta-72), [TA-74](../historias/US-08-solicitar-reserva.md#ta-74), [TA-79](../historias/US-08-solicitar-reserva.md#ta-79), [TA-80](../historias/US-08-solicitar-reserva.md#ta-80), [TA-81](../historias/US-08-solicitar-reserva.md#ta-81), [TA-82](../historias/US-08-solicitar-reserva.md#ta-82), [TA-83](../historias/US-08-solicitar-reserva.md#ta-83), [TA-84](../historias/US-08-solicitar-reserva.md#ta-84), [TA-93](../historias/US-09-ver-a-agenda-do-dia.md#ta-93), [TA-94](../historias/US-09-ver-a-agenda-do-dia.md#ta-94), [TA-95](../historias/US-09-ver-a-agenda-do-dia.md#ta-95), [TA-97](../historias/US-09-ver-a-agenda-do-dia.md#ta-97)
- **Endpoint ou tela:** `POST /api/espacos/`; `/espacos`; `PATCH /api/espacos/{id}/`; `POST /api/reservas/`; `/reservas/nova`; `GET /api/reservas/regras-de-agenda/`; `GET /api/espacos/`; `GET /api/reservas/ocupacao/`
- **Código:** `espacos/application/casos_de_uso.py::CadastrarEspaco.executar`, `espacos/domain/espaco_esportivo.py::EspacoEsportivo`, `espacos/domain/horario_de_funcionamento.py::HorarioDeFuncionamento`, `espacos/application/casos_de_uso.py::EditarEspaco.executar`, `espacos/domain/espaco_esportivo.py::EspacoEsportivo.alterar_dados`, `espacos/infrastructure/repositorio_django.py::RepositorioEspacosDjango.salvar`, `espacos/domain/excecoes.py::HorarioIncompativelComReservas`, `reservas/domain/regras_de_agenda.py::garantir_regras_de_agenda`, `reservas/domain/reserva.py::Reserva.solicitar`, `reservas/domain/funcionamento.py::FuncionamentoDoEspaco`, `reservas/domain/regras_de_agenda.py::data_limite_para_reservar`, `reservas/domain/regras_de_agenda.py::DURACAO_SUGERIDA`, `reservas/api/serializers.py::RegrasDeAgendaSaidaSerializer.vigentes`, `espacos/api/serializers.py::EspacoSaidaSerializer`, `reservas/domain/regras_de_agenda.py::horarios_livres`, `reservas/application/casos_de_uso.py::ConsultarOcupacaoDoDia.executar`, `reservas/domain/regras_de_agenda.py::garantir_data_reservavel`, `reservas/domain/regras_de_agenda.py::motivo_de_indisponibilidade`

## <a id="dec-28"></a>DEC-28 · O Redis guarda projeções da agenda e das filas; o PostgreSQL segue como fonte da verdade

| Campo | Conteúdo |
|---|---|
| **Estado** | Adotada provisoriamente ([ficha](../decisoes/DEC-28.md)) |
| **Pergunta** | O Redis, que hoje só conta as tentativas de login, cadastro e troca de senha, pode também guardar a agenda dos espaços e as filas e contagens de reservas, sem tirar do PostgreSQL a garantia de integridade das reservas? Se puder, o que ele guarda, o que acontece quando ele falha ou perde os dados, e o que fica fora? |
| **Opção adotada** | **a) Papéis.** O PostgreSQL é a fonte da verdade das reservas, e a restrição de exclusão `reservas_reserva_sem_sobreposicao_no_espaco` continua sendo a guarda final contra conflito de horário. O Redis guarda só **projeções**, que podem ser reconstruídas a partir do PostgreSQL. O Redis nunca decide conflito, e não há pré-checagem de conflito em script Lua sobre a projeção. **b) Estruturas e chaves** (nomes lógicos). O prefixo é o que o projeto já usa em `contas/api/limites.py`: o `KEY_PREFIX` `conecta-campus` das `CACHES` e a versão padrão do cache do Django, de modo que a chave física é `conecta-campus:1:<nome lógico>`. `agenda:espaco:{id}:{data}` é um Sorted Set com score igual ao início da reserva em minutos; `reservas:pendentes` é um Sorted Set com score igual ao momento da solicitação; `reservas:situacao:{situacao}` é um Set de ids de reserva. **c) Falhas.** A leitura da agenda cai para o PostgreSQL quando a chave não existe ou o Redis falha, e nunca responde 503 por causa disso. A escrita da projeção acontece depois do commit; se falhar, só vai para o log, a reserva fica salva e a projeção se corrige pelo comando de reconstrução ou na próxima leitura. É diferente do limite de tentativas, que continua falhando fechado com 503 ([RNF-F12](../requisitos/rnf.md#rnf-f12) não muda). **d) Persistência.** O Redis padrão continua sem persistência. Um override opcional do Compose com AOF existe só para a demonstração (RDS-09); como a projeção é reconstruível, perder o Redis não perde dado. **e) Escopo essencial:** porta e adaptador da agenda, sincronização depois do commit, leitura com fallback, comando `reconstruir_agenda_redis`, fila de pendentes e contagens, persistência opcional, testes e medição (RDS-03 a RDS-10). **Opcionais:** cache de espaço em Hash com TTL e ranking de espaços (RDS-11 e RDS-12). A resposta da API de ocupação do dia não muda de formato. **f)** A consulta do Gestor à fila e às contagens (RDS-08) é funcionalidade nova: exige um CR e um RF próprios, abertos na própria RDS-08, e fica fora do que esta DEC decide. **g) Fora do escopo:** mover reservas, usuários ou espaços para o Redis como banco primário; pub/sub e filas de mensagens; pré-checagem de conflito no Redis. |
| **Responsável** | Max Zimmermann dos Reis (grupo). |
| **Prazo** | Adotada em 24/11/2026; confirmação do grupo pendente. |
| **Tipo de mudança se a resposta for outra** | editorial |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-29"></a>DEC-29 · Deploy em nuvem: backend no Render e frontend na Vercel, com PostgreSQL e Redis gerenciados no Render

| Campo | Conteúdo |
|---|---|
| **Estado** | Adotada provisoriamente ([ficha](../decisoes/DEC-29.md)) |
| **Pergunta** | Onde publicar o sistema para uma demonstração na internet, sem mudar o caminho da avaliação (`docker compose up` local) e sem perder a restrição de exclusão do PostgreSQL contra reservas sobrepostas? |
| **Opção adotada** | **a) Backend no Render**, serviço web Docker com o mesmo `Dockerfile.prod` da INF-08 (gunicorn e WhiteNoise, sem nginx), descrito no Blueprint `render.yaml` da raiz (fora do ZIP). **b) PostgreSQL 16 e Redis gerenciados no próprio Render** (Render Postgres e Render Key Value), na mesma região e acessíveis só pela rede interna. **c) Frontend na Vercel**, build do Vite com `VITE_API_URL` absoluta apontando para a API no Render, e `vercel.json` com o rewrite da SPA. **d) Tudo por variável de ambiente**, com o comportamento local como padrão: o código só ganhou a porta por `PORT` (`servir.sh`), o start da nuvem (`iniciar_em_nuvem.sh`: migrate, Gestor inicial e servidor) e o comando idempotente `garantir_gestor_inicial`. Regras de negócio e o tratamento do 401 no frontend não mudam. **e) Duas origens:** com o token em `localStorage` e o cabeçalho `Authorization`, basta o CORS (`CORS_ALLOWED_ORIGINS` com o domínio da Vercel); não há cookie entre domínios. |
| **Responsável** | Max Zimmermann dos Reis (grupo). |
| **Prazo** | Adotada em 01/12/2026; confirmação do grupo pendente. |
| **Tipo de mudança se a resposta for outra** | editorial |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-01"></a>DEC-01 · React no frontend

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-01.md)) |
| **Pergunta** | O frontend pode ser feito em React, ou deve ser uma interface simples (terminal, desktop ou templates do Django)? |
| **Opção adotada** | "É liberado utilizar React no front-end, com isso confirmamos a utilização no projeto." |
| **Responsável** | Professor (resposta); grupo (confirmação). |
| **Prazo** | Não registrado. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-02"></a>DEC-02 · Docker e PostgreSQL na correção

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-02.md)) |
| **Pergunta** | O projeto pode ser executado com Docker (e o PostgreSQL dentro dele) na correção, já que o enunciado não exige banco de dados e recomenda memória ou arquivo JSON? |
| **Opção adotada** | "Não tem problema utilizar o Docker." (resposta registrada junto com a [DEC-03](../decisoes/DEC-03.md)) |
| **Responsável** | Professor (resposta); grupo (adoção). |
| **Prazo** | Não registrado. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-03"></a>DEC-03 · Arquivos do Docker na estrutura do ZIP

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-03.md)) |
| **Pergunta** | O ZIP precisa ter exatamente `README.md`, `src/` e `docs/`. Os arquivos do Docker (`docker-compose.yml`, `.env.example`) podem ficar dentro de `src/`? |
| **Opção adotada** | "Não tem problema utilizar o Docker." (resposta registrada junto com a [DEC-02](../decisoes/DEC-02.md)). O grupo mantém `docker-compose.yml` e `.env.example` dentro de `src/`. |
| **Responsável** | Professor (resposta); grupo (localização dos arquivos). |
| **Prazo** | Não registrado. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-04"></a>DEC-04 · Autenticação e perfis de acesso

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-04.md)) |
| **Pergunta** | O sistema precisa identificar quem solicita uma reserva e quem pode aprová-la? O enunciado de Projeto de Programação não exige autenticação real. |
| **Opção adotada** | O sistema terá cadastro e login de usuários (JWT) e dois perfis. `SOLICITANTE` solicita reservas, consulta as próprias e cancela as próprias. `GESTOR` cadastra e edita espaços, consulta todas as reservas e pode confirmá-las, recusá-las, concluí-las ou cancelá-las. O solicitante de uma reserva passa a ser sempre o usuário autenticado, e não um nome digitado no formulário. |
| **Responsável** | Professor (resposta); grupo (decisão). |
| **Prazo** | Decidida em 16/10/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 48 TAs a rever (2 manuais), de 48 CAs em 16 histórias: 2 CAs dependem diretamente da DEC e 46 verificam os RF afetados |

- **RF:** [RF-05](matriz.md#rf-05), [RF-10](matriz.md#rf-10), [RF-11](matriz.md#rf-11), [RF-13](matriz.md#rf-13), [RF-23](matriz.md#rf-23), [RF-27](matriz.md#rf-27), [RF-32](matriz.md#rf-32), [RF-33](matriz.md#rf-33), [RF-34](matriz.md#rf-34), [RF-36](matriz.md#rf-36), [RF-37](matriz.md#rf-37)
- **RNF:** [RNF-F01](../requisitos/rnf.md#rnf-f01), [RNF-F02](../requisitos/rnf.md#rnf-f02), [RNF-F03](../requisitos/rnf.md#rnf-f03), [RNF-F04](../requisitos/rnf.md#rnf-f04), [RNF-F09](../requisitos/rnf.md#rnf-f09), [RNF-F13](../requisitos/rnf.md#rnf-f13)
- **UC (passo, alternativa ou exceção):**
  - RF-05: [UC-14](../casos-de-uso/README.md#uc-14) · fluxo principal — [UC-14 passos 1 a 8](../casos-de-uso/UC-14-cadastrar-espaco.md#p1)
  - RF-10: [UC-14](../casos-de-uso/README.md#uc-14) · exceção (recusa comum) — [UC-14 E1.1](../casos-de-uso/UC-14-cadastrar-espaco.md#e1-1), [UC-15 E1.1](../casos-de-uso/fichas-resumidas.md#uc15-e1-1), [UC-16 E1.1](../casos-de-uso/fichas-resumidas.md#uc16-e1-1)
  - RF-11: [UC-04](../casos-de-uso/README.md#uc-04) · fluxo principal — [UC-04 passos 1 a 11](../casos-de-uso/UC-04-solicitar-reserva.md#p1)
  - RF-13: [UC-07](../casos-de-uso/README.md#uc-07) · fluxo principal (o Solicitante vê só as próprias; para o Gestor, alternativa "somente as minhas") — [UC-07 passo 2](../casos-de-uso/fichas-resumidas.md#uc07-p2), [A3.1](../casos-de-uso/fichas-resumidas.md#uc07-a3-1)
  - RF-23: [UC-08](../casos-de-uso/README.md#uc-08) · exceção (recusa comum) — [UC-08 E2.1](../casos-de-uso/fichas-resumidas.md#uc08-e2-1), [UC-09 E2.1](../casos-de-uso/fichas-resumidas.md#uc09-e2-1), [UC-10 E6.2](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#e6-2)
  - RF-27: [UC-10](../casos-de-uso/README.md#uc-10) · exceção (herdada pelos filhos) — [UC-10 E6.4](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#e6-4)
  - RF-32: [UC-01](../casos-de-uso/README.md#uc-01) · fluxo principal — [UC-01 passos 1 a 4](../casos-de-uso/fichas-resumidas.md#uc01-p1)
  - RF-33: [UC-02](../casos-de-uso/README.md#uc-02) · fluxo principal — [UC-02 passos 1 a 4](../casos-de-uso/UC-02-autenticar.md#p1)
  - RF-34: [UC-02](../casos-de-uso/README.md#uc-02) · alternativa (continuar identificado) — [UC-02 A4.1](../casos-de-uso/UC-02-autenticar.md#a4-1)
  - RF-36: [UC-02](../casos-de-uso/README.md#uc-02) · alternativa (sair) — [UC-02 A4.3](../casos-de-uso/UC-02-autenticar.md#a4-3)
  - RF-37: [UC-20](../casos-de-uso/README.md#uc-20) · fluxo principal — [UC-20 passos 1 a 4](../casos-de-uso/fichas-resumidas.md#uc20-p1)
- **US:** [US-01](../historias/US-01-criar-minha-conta.md), [US-02](../historias/US-02-entrar-no-sistema.md), [US-03](../historias/US-03-manter-e-encerrar-a-sessao.md), [US-04](../historias/US-04-consultar-os-espacos.md), [US-05](../historias/US-05-cadastrar-espaco.md), [US-06](../historias/US-06-editar-espaco.md), [US-07](../historias/US-07-desativar-e-reativar-espaco.md), [US-08](../historias/US-08-solicitar-reserva.md), [US-10](../historias/US-10-acompanhar-minhas-reservas.md), [US-11](../historias/US-11-acompanhar-todas-as-reservas.md), [US-12](../historias/US-12-ver-detalhe-e-historico.md), [US-13](../historias/US-13-cancelar-uma-reserva.md), [US-14](../historias/US-14-confirmar-uma-reserva.md), [US-15](../historias/US-15-recusar-uma-reserva.md), [US-16](../historias/US-16-concluir-uma-reserva.md), [US-17](../historias/US-17-criar-o-primeiro-gestor.md)
- **CA que dependem da DEC:** US-01: [CA-10](../historias/US-01-criar-minha-conta.md#us-01-ca-10); US-08: [CA-26](../historias/US-08-solicitar-reserva.md#us-08-ca-26)
- **CA dos RF afetados (regressão):** US-01: [CA-01](../historias/US-01-criar-minha-conta.md#us-01-ca-01), [CA-02](../historias/US-01-criar-minha-conta.md#us-01-ca-02), [CA-03](../historias/US-01-criar-minha-conta.md#us-01-ca-03), [CA-04](../historias/US-01-criar-minha-conta.md#us-01-ca-04); US-02: [CA-01](../historias/US-02-entrar-no-sistema.md#us-02-ca-01), [CA-02](../historias/US-02-entrar-no-sistema.md#us-02-ca-02), [CA-03](../historias/US-02-entrar-no-sistema.md#us-02-ca-03), [CA-04](../historias/US-02-entrar-no-sistema.md#us-02-ca-04), [CA-07](../historias/US-02-entrar-no-sistema.md#us-02-ca-07); US-03: [CA-01](../historias/US-03-manter-e-encerrar-a-sessao.md#us-03-ca-01), [CA-02](../historias/US-03-manter-e-encerrar-a-sessao.md#us-03-ca-02), [CA-05](../historias/US-03-manter-e-encerrar-a-sessao.md#us-03-ca-05), [CA-06](../historias/US-03-manter-e-encerrar-a-sessao.md#us-03-ca-06), [CA-09](../historias/US-03-manter-e-encerrar-a-sessao.md#us-03-ca-09); US-04: [CA-08](../historias/US-04-consultar-os-espacos.md#us-04-ca-08); US-05: [CA-01](../historias/US-05-cadastrar-espaco.md#us-05-ca-01), [CA-03](../historias/US-05-cadastrar-espaco.md#us-05-ca-03), [CA-04](../historias/US-05-cadastrar-espaco.md#us-05-ca-04), [CA-12](../historias/US-05-cadastrar-espaco.md#us-05-ca-12); US-06: [CA-10](../historias/US-06-editar-espaco.md#us-06-ca-10); US-07: [CA-09](../historias/US-07-desativar-e-reativar-espaco.md#us-07-ca-09); US-08: [CA-01](../historias/US-08-solicitar-reserva.md#us-08-ca-01), [CA-02](../historias/US-08-solicitar-reserva.md#us-08-ca-02), [CA-03](../historias/US-08-solicitar-reserva.md#us-08-ca-03), [CA-05](../historias/US-08-solicitar-reserva.md#us-08-ca-05), [CA-07](../historias/US-08-solicitar-reserva.md#us-08-ca-07); US-10: [CA-01](../historias/US-10-acompanhar-minhas-reservas.md#us-10-ca-01), [CA-05](../historias/US-10-acompanhar-minhas-reservas.md#us-10-ca-05), [CA-07](../historias/US-10-acompanhar-minhas-reservas.md#us-10-ca-07), [CA-11](../historias/US-10-acompanhar-minhas-reservas.md#us-10-ca-11), [CA-12](../historias/US-10-acompanhar-minhas-reservas.md#us-10-ca-12); US-11: [CA-05](../historias/US-11-acompanhar-todas-as-reservas.md#us-11-ca-05), [CA-10](../historias/US-11-acompanhar-todas-as-reservas.md#us-11-ca-10); US-12: [CA-07](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-07), [CA-08](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-08), [CA-12](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-12); US-13: [CA-09](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-09), [CA-10](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-10); US-14: [CA-12](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-12), [CA-13](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-13), [CA-14](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-14); US-15: [CA-09](../historias/US-15-recusar-uma-reserva.md#us-15-ca-09); US-16: [CA-09](../historias/US-16-concluir-uma-reserva.md#us-16-ca-09); US-17: [CA-01](../historias/US-17-criar-o-primeiro-gestor.md#us-17-ca-01), [CA-02](../historias/US-17-criar-o-primeiro-gestor.md#us-17-ca-02), [CA-03](../historias/US-17-criar-o-primeiro-gestor.md#us-17-ca-03)
- **TA:** [TA-01](../historias/US-01-criar-minha-conta.md#ta-01), [TA-02](../historias/US-01-criar-minha-conta.md#ta-02), [TA-03](../historias/US-01-criar-minha-conta.md#ta-03), [TA-04 (manual)](../historias/US-01-criar-minha-conta.md#ta-04), [TA-10](../historias/US-01-criar-minha-conta.md#ta-10), [TA-11](../historias/US-02-entrar-no-sistema.md#ta-11), [TA-12](../historias/US-02-entrar-no-sistema.md#ta-12), [TA-13](../historias/US-02-entrar-no-sistema.md#ta-13), [TA-14](../historias/US-02-entrar-no-sistema.md#ta-14), [TA-17](../historias/US-02-entrar-no-sistema.md#ta-17), [TA-18](../historias/US-03-manter-e-encerrar-a-sessao.md#ta-18), [TA-19](../historias/US-03-manter-e-encerrar-a-sessao.md#ta-19), [TA-22](../historias/US-03-manter-e-encerrar-a-sessao.md#ta-22), [TA-23](../historias/US-03-manter-e-encerrar-a-sessao.md#ta-23), [TA-26](../historias/US-03-manter-e-encerrar-a-sessao.md#ta-26), [TA-35](../historias/US-04-consultar-os-espacos.md#ta-35), [TA-36](../historias/US-05-cadastrar-espaco.md#ta-36), [TA-38](../historias/US-05-cadastrar-espaco.md#ta-38), [TA-39](../historias/US-05-cadastrar-espaco.md#ta-39), [TA-47](../historias/US-05-cadastrar-espaco.md#ta-47), [TA-57](../historias/US-06-editar-espaco.md#ta-57), [TA-66](../historias/US-07-desativar-e-reativar-espaco.md#ta-66), [TA-67](../historias/US-08-solicitar-reserva.md#ta-67), [TA-68](../historias/US-08-solicitar-reserva.md#ta-68), [TA-69](../historias/US-08-solicitar-reserva.md#ta-69), [TA-71](../historias/US-08-solicitar-reserva.md#ta-71), [TA-73](../historias/US-08-solicitar-reserva.md#ta-73), [TA-92](../historias/US-08-solicitar-reserva.md#ta-92), [TA-103](../historias/US-10-acompanhar-minhas-reservas.md#ta-103), [TA-107](../historias/US-10-acompanhar-minhas-reservas.md#ta-107), [TA-109](../historias/US-10-acompanhar-minhas-reservas.md#ta-109), [TA-113](../historias/US-10-acompanhar-minhas-reservas.md#ta-113), [TA-114](../historias/US-10-acompanhar-minhas-reservas.md#ta-114), [TA-119](../historias/US-11-acompanhar-todas-as-reservas.md#ta-119), [TA-124](../historias/US-11-acompanhar-todas-as-reservas.md#ta-124), [TA-131](../historias/US-12-ver-detalhe-e-historico.md#ta-131), [TA-132](../historias/US-12-ver-detalhe-e-historico.md#ta-132), [TA-136](../historias/US-12-ver-detalhe-e-historico.md#ta-136), [TA-145](../historias/US-13-cancelar-uma-reserva.md#ta-145), [TA-146](../historias/US-13-cancelar-uma-reserva.md#ta-146), [TA-158](../historias/US-14-confirmar-uma-reserva.md#ta-158), [TA-159](../historias/US-14-confirmar-uma-reserva.md#ta-159), [TA-160](../historias/US-14-confirmar-uma-reserva.md#ta-160), [TA-169](../historias/US-15-recusar-uma-reserva.md#ta-169), [TA-178](../historias/US-16-concluir-uma-reserva.md#ta-178), [TA-179](../historias/US-17-criar-o-primeiro-gestor.md#ta-179), [TA-180](../historias/US-17-criar-o-primeiro-gestor.md#ta-180), [TA-181 (manual)](../historias/US-17-criar-o-primeiro-gestor.md#ta-181)
- **Endpoint ou tela:** `POST /api/espacos/`; `/espacos`; `PATCH /api/espacos/{id}/`; `POST /api/espacos/{id}/desativar/`; `POST /api/espacos/{id}/ativar/`; `POST /api/reservas/`; `/reservas/nova`; `GET /api/reservas/`; `/reservas`; `GET /api/reservas/{id}/`; `/reservas/:reservaId`; `PATCH /api/reservas/{id}/situacao/`; `GET /api/reservas/{id}/historico/`; `POST /api/auth/cadastro/`; `/cadastro`; `POST /api/auth/login/`; `/entrar`; `POST /api/auth/refresh/`; `POST /api/auth/logout/`; `/admin/`; `comando createsuperuser`
- **Código:** `espacos/application/casos_de_uso.py::CadastrarEspaco.executar`, `espacos/domain/espaco_esportivo.py::EspacoEsportivo`, `espacos/domain/horario_de_funcionamento.py::HorarioDeFuncionamento`, `compartilhado/api/permissoes.py::ApenasGestor`, `espacos/api/views.py::_ViewComMetodosDoGestor.get_permissions`, `reservas/application/casos_de_uso.py::CriarReserva.executar`, `reservas/domain/reserva.py::Reserva.solicitar`, `reservas/application/casos_de_uso.py::ConsultarReservas.executar`, `reservas/domain/reserva.py::Reserva.visivel_para`, `reservas/application/casos_de_uso.py::_obter_ou_falhar`, `reservas/domain/excecoes.py::ReservaNaoEncontrada`, `reservas/domain/reserva.py::Reserva.alterar_situacao`, `reservas/domain/situacao.py::papel_pode_levar_a`, `reservas/domain/excecoes.py::AlteracaoDeSituacaoNaoPermitida`, `contas/application/casos_de_uso.py::CadastrarSolicitante.executar`, `contas/domain/cadastro.py::DadosDeCadastro`, `contas/api/views.py::LoginView.post`, `contas/api/views.py::RenovarTokenView.post`, `contas/api/views.py::_refresh_de_usuario_ativo`, `contas/api/views.py::_trocar_refresh`, `api/cliente.ts::comTravaEntreAbas`, `api/cliente.ts::renovarSeAindaPreciso`, `api/cliente.ts::accessDeOutraAba`, `contas/api/views.py::SairView.post`, `components/sessao/SessaoProvider.tsx::SessaoProvider`, `api/sessao.ts::limparSessao`, `contas/infrastructure/models.py::UsuarioManager.create_superuser`

## <a id="dec-05"></a>DEC-05 · Histórico só com mudanças efetivas

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-05.md)) |
| **Pergunta** | Uma tentativa recusada de mudar a situação de uma reserva (perfil sem permissão, transição não permitida, motivo ausente) precisa ficar registrada? Se sim, onde e quem a consulta? |
| **Opção adotada** | Toda tentativa recusada de mudar a situação de uma reserva visível ao ator fica no histórico dessa reserva, com ator, momento, situação pedida, resultado e código do erro, sem mudar a situação. |
| **Responsável** | Max Zimmermann dos Reis (grupo), com o professor. |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 15 TAs a rever (0 manuais), de 15 CAs em 7 histórias: 11 CAs dependem diretamente da DEC e 4 verificam os RF afetados |

- **RF:** [RF-22](matriz.md#rf-22)
- **RNF:** [RNF-R02](../requisitos/rnf.md#rnf-r02)
- **UC (passo, alternativa ou exceção):**
  - RF-22: [UC-09](../casos-de-uso/README.md#uc-09) · fluxo principal (UC-13 grava o que UC-09 mostra) — [UC-09 passo 3](../casos-de-uso/fichas-resumidas.md#uc09-p3), [UC-04 passo 10](../casos-de-uso/UC-04-solicitar-reserva.md#p10), [UC-10 passo 7](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#p7)
- **US:** [US-08](../historias/US-08-solicitar-reserva.md), [US-12](../historias/US-12-ver-detalhe-e-historico.md), [US-13](../historias/US-13-cancelar-uma-reserva.md), [US-14](../historias/US-14-confirmar-uma-reserva.md), [US-15](../historias/US-15-recusar-uma-reserva.md), [US-16](../historias/US-16-concluir-uma-reserva.md), [US-20](../historias/US-20-cancelar-qualquer-reserva.md)
- **CA que dependem da DEC:** US-08: [CA-25](../historias/US-08-solicitar-reserva.md#us-08-ca-25); US-12: [CA-03](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-03), [CA-10](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-10), [CA-11](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-11); US-13: [CA-08](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-08), [CA-10](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-10); US-14: [CA-11](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-11), [CA-12](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-12); US-15: [CA-08](../historias/US-15-recusar-uma-reserva.md#us-15-ca-08); US-16: [CA-08](../historias/US-16-concluir-uma-reserva.md#us-16-ca-08); US-20: [CA-04](../historias/US-20-cancelar-qualquer-reserva.md#us-20-ca-04)
- **CA dos RF afetados (regressão):** US-12: [CA-02](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-02), [CA-04](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-04), [CA-06](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-06), [CA-09](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-09)
- **TA:** [TA-91](../historias/US-08-solicitar-reserva.md#ta-91), [TA-126](../historias/US-12-ver-detalhe-e-historico.md#ta-126), [TA-127](../historias/US-12-ver-detalhe-e-historico.md#ta-127), [TA-128](../historias/US-12-ver-detalhe-e-historico.md#ta-128), [TA-130](../historias/US-12-ver-detalhe-e-historico.md#ta-130), [TA-133](../historias/US-12-ver-detalhe-e-historico.md#ta-133), [TA-134](../historias/US-12-ver-detalhe-e-historico.md#ta-134), [TA-135](../historias/US-12-ver-detalhe-e-historico.md#ta-135), [TA-144](../historias/US-13-cancelar-uma-reserva.md#ta-144), [TA-146](../historias/US-13-cancelar-uma-reserva.md#ta-146), [TA-157](../historias/US-14-confirmar-uma-reserva.md#ta-157), [TA-158](../historias/US-14-confirmar-uma-reserva.md#ta-158), [TA-168](../historias/US-15-recusar-uma-reserva.md#ta-168), [TA-177](../historias/US-16-concluir-uma-reserva.md#ta-177), [TA-193](../historias/US-20-cancelar-qualquer-reserva.md#ta-193)
- **Endpoint ou tela:** `GET /api/reservas/{id}/historico/`; `/reservas/:reservaId`
- **Código:** `reservas/application/casos_de_uso.py::ConsultarHistoricoDaReserva.executar`, `reservas/domain/registro_de_situacao.py::RegistroDeSituacao`, `reservas/infrastructure/repositorio_django.py::RepositorioReservasDjango.salvar`, `reservas/infrastructure/repositorio_django.py::RepositorioReservasDjango.gravar_tentativa_recusada`, `reservas/domain/reserva.py::Reserva.registrar_tentativa_recusada`

## <a id="dec-06"></a>DEC-06 · Reservas de um espaço desativado

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-06.md)) |
| **Pergunta** | Um espaço pode ser excluído? Quando o gestor desativa um espaço, o que acontece com as reservas que ele já tem? |
| **Opção adotada** | **a)** Espaço nunca é excluído, só desativado. Desativar impede **novos** pedidos ([espaço inativo](../glossario.md#espaco-inativo)). As reservas existentes continuam valendo, com as mesmas ações; o gestor cancela, uma a uma, as que precisar. Reativar volta a aceitar pedidos. |
| **Responsável** | Max Zimmermann dos Reis (grupo), com o professor como representante do cliente (premissa P-01). |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 15 TAs a rever (0 manuais), de 15 CAs em 5 histórias: 5 CAs dependem diretamente da DEC e 10 verificam os RF afetados |

- **RF:** [RF-06](matriz.md#rf-06), [RF-07](matriz.md#rf-07), [RF-08](matriz.md#rf-08), [RF-11.3](matriz.md#rf-11-3), [RF-20](matriz.md#rf-20)
- **RNF:** [RNF-R05](../requisitos/rnf.md#rnf-r05)
- **UC (passo, alternativa ou exceção):**
  - RF-06: [UC-15](../casos-de-uso/README.md#uc-15) · fluxo principal — [UC-15 passos 1 a 5](../casos-de-uso/fichas-resumidas.md#uc15-p1)
  - RF-07: [UC-16](../casos-de-uso/README.md#uc-16) · fluxo principal (desativar) — [UC-16 passos 1 a 5](../casos-de-uso/fichas-resumidas.md#uc16-p1)
  - RF-08: [UC-16](../casos-de-uso/README.md#uc-16) · alternativa (reativar) — [UC-16 A1.1](../casos-de-uso/fichas-resumidas.md#uc16-a1-1)
  - RF-11.3: [UC-05](../casos-de-uso/README.md#uc-05) · exceção — [UC-04 E8.1](../casos-de-uso/UC-04-solicitar-reserva.md#e8-1), [E8.2](../casos-de-uso/UC-04-solicitar-reserva.md#e8-2)
  - RF-20: [UC-11](../casos-de-uso/README.md#uc-11) · fluxo principal (pelo Gestor) — [UC-10 passos 1 a 8, variação UC-11](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#v-uc-11)
- **US:** [US-06](../historias/US-06-editar-espaco.md), [US-07](../historias/US-07-desativar-e-reativar-espaco.md), [US-08](../historias/US-08-solicitar-reserva.md), [US-13](../historias/US-13-cancelar-uma-reserva.md), [US-20](../historias/US-20-cancelar-qualquer-reserva.md)
- **CA que dependem da DEC:** US-07: [CA-01](../historias/US-07-desativar-e-reativar-espaco.md#us-07-ca-01), [CA-04](../historias/US-07-desativar-e-reativar-espaco.md#us-07-ca-04); US-08: [CA-22](../historias/US-08-solicitar-reserva.md#us-08-ca-22); US-20: [CA-01](../historias/US-20-cancelar-qualquer-reserva.md#us-20-ca-01), [CA-02](../historias/US-20-cancelar-qualquer-reserva.md#us-20-ca-02)
- **CA dos RF afetados (regressão):** US-06: [CA-01](../historias/US-06-editar-espaco.md#us-06-ca-01), [CA-02](../historias/US-06-editar-espaco.md#us-06-ca-02), [CA-03](../historias/US-06-editar-espaco.md#us-06-ca-03), [CA-09](../historias/US-06-editar-espaco.md#us-06-ca-09); US-07: [CA-02](../historias/US-07-desativar-e-reativar-espaco.md#us-07-ca-02), [CA-03](../historias/US-07-desativar-e-reativar-espaco.md#us-07-ca-03), [CA-08](../historias/US-07-desativar-e-reativar-espaco.md#us-07-ca-08); US-08: [CA-09](../historias/US-08-solicitar-reserva.md#us-08-ca-09), [CA-21](../historias/US-08-solicitar-reserva.md#us-08-ca-21); US-13: [CA-03](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-03)
- **TA:** [TA-48](../historias/US-06-editar-espaco.md#ta-48), [TA-49](../historias/US-06-editar-espaco.md#ta-49), [TA-50](../historias/US-06-editar-espaco.md#ta-50), [TA-56](../historias/US-06-editar-espaco.md#ta-56), [TA-58](../historias/US-07-desativar-e-reativar-espaco.md#ta-58), [TA-59](../historias/US-07-desativar-e-reativar-espaco.md#ta-59), [TA-60](../historias/US-07-desativar-e-reativar-espaco.md#ta-60), [TA-61](../historias/US-07-desativar-e-reativar-espaco.md#ta-61), [TA-65](../historias/US-07-desativar-e-reativar-espaco.md#ta-65), [TA-75](../historias/US-08-solicitar-reserva.md#ta-75), [TA-87](../historias/US-08-solicitar-reserva.md#ta-87), [TA-88](../historias/US-08-solicitar-reserva.md#ta-88), [TA-139](../historias/US-13-cancelar-uma-reserva.md#ta-139), [TA-190](../historias/US-20-cancelar-qualquer-reserva.md#ta-190), [TA-191](../historias/US-20-cancelar-qualquer-reserva.md#ta-191)
- **Endpoint ou tela:** `PATCH /api/espacos/{id}/`; `/espacos`; `POST /api/espacos/{id}/desativar/`; `POST /api/espacos/{id}/ativar/`; `POST /api/reservas/`; `/reservas/nova`; `PATCH /api/reservas/{id}/situacao/`
- **Código:** `espacos/application/casos_de_uso.py::EditarEspaco.executar`, `espacos/domain/espaco_esportivo.py::EspacoEsportivo.alterar_dados`, `espacos/infrastructure/repositorio_django.py::RepositorioEspacosDjango.salvar`, `espacos/domain/excecoes.py::HorarioIncompativelComReservas`, `espacos/application/casos_de_uso.py::DesativarEspaco.executar`, `espacos/domain/espaco_esportivo.py::EspacoEsportivo.desativar`, `espacos/application/casos_de_uso.py::AtivarEspaco.executar`, `espacos/domain/espaco_esportivo.py::EspacoEsportivo.ativar`, `reservas/application/casos_de_uso.py::CriarReserva.executar`, `reservas/application/portas.py::ConsultaDeEspacos.obter_espaco_reservavel`, `espacos/publico.py::verificar_espaco_disponivel`, `espacos/domain/espaco_esportivo.py::EspacoEsportivo.garantir_que_esta_ativo`, `reservas/application/casos_de_uso.py::AlterarSituacaoReserva.executar`, `reservas/domain/reserva.py::Reserva.alterar_situacao`, `reservas/domain/situacao.py::SITUACOES_QUE_EXIGEM_MOTIVO`

## <a id="dec-07"></a>DEC-07 · Valores das regras de agenda

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-07.md)) |
| **Pergunta** | Em que período do dia os espaços podem ser usados, qual a duração mínima e máxima de uma reserva e com quantos dias de antecedência se pode pedir? Esses limites são os mesmos para todos os espaços e todos os dias? |
| **Opção adotada** | Cada espaço tem o próprio horário de funcionamento, com padrão das 07:00 às 00:00 (o término à meia-noite é o fim do dia da reserva); o pedido sugere 1 hora de duração; a duração mínima (30 minutos), a máxima (3 horas) e a antecedência máxima (30 dias) continuam iguais para todos. |
| **Responsável** | Max Zimmermann dos Reis (grupo), com o professor como representante do cliente. |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 22 TAs a rever (0 manuais), de 22 CAs em 4 histórias: 11 CAs dependem diretamente da DEC e 11 verificam os RF afetados |

- **RF:** [RF-05](matriz.md#rf-05), [RF-06](matriz.md#rf-06), [RF-11.5](matriz.md#rf-11-5), [RF-28](matriz.md#rf-28), [RF-30](matriz.md#rf-30), [RF-31](matriz.md#rf-31)
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):**
  - RF-05: [UC-14](../casos-de-uso/README.md#uc-14) · fluxo principal — [UC-14 passos 1 a 8](../casos-de-uso/UC-14-cadastrar-espaco.md#p1)
  - RF-06: [UC-15](../casos-de-uso/README.md#uc-15) · fluxo principal — [UC-15 passos 1 a 5](../casos-de-uso/fichas-resumidas.md#uc15-p1)
  - RF-11.5: [UC-05](../casos-de-uso/README.md#uc-05) · exceção — [UC-04 E6.1](../casos-de-uso/UC-04-solicitar-reserva.md#e6-1), [E6.2](../casos-de-uso/UC-04-solicitar-reserva.md#e6-2), [E6.3](../casos-de-uso/UC-04-solicitar-reserva.md#e6-3)
  - RF-28: [UC-04](../casos-de-uso/README.md#uc-04) · fluxo principal (as regras aparecem no pedido) — [UC-04 passo 2](../casos-de-uso/UC-04-solicitar-reserva.md#p2), [A2.1](../casos-de-uso/UC-04-solicitar-reserva.md#a2-1), [UC-06 passo 5](../casos-de-uso/fichas-resumidas.md#uc06-p5)
  - RF-30: [UC-06](../casos-de-uso/README.md#uc-06) · fluxo principal — [UC-06 passos 4 e 5](../casos-de-uso/fichas-resumidas.md#uc06-p4), [UC-04 A3.1](../casos-de-uso/UC-04-solicitar-reserva.md#a3-1)
  - RF-31: [UC-06](../casos-de-uso/README.md#uc-06) · alternativa (data que não é reservável) — [UC-06 A4.1](../casos-de-uso/fichas-resumidas.md#uc06-a4-1), [UC-04 A3.1](../casos-de-uso/UC-04-solicitar-reserva.md#a3-1)
- **US:** [US-05](../historias/US-05-cadastrar-espaco.md), [US-06](../historias/US-06-editar-espaco.md), [US-08](../historias/US-08-solicitar-reserva.md), [US-09](../historias/US-09-ver-a-agenda-do-dia.md)
- **CA que dependem da DEC:** US-05: [CA-03](../historias/US-05-cadastrar-espaco.md#us-05-ca-03); US-08: [CA-02](../historias/US-08-solicitar-reserva.md#us-08-ca-02), [CA-03](../historias/US-08-solicitar-reserva.md#us-08-ca-03), [CA-04](../historias/US-08-solicitar-reserva.md#us-08-ca-04), [CA-08](../historias/US-08-solicitar-reserva.md#us-08-ca-08), [CA-13](../historias/US-08-solicitar-reserva.md#us-08-ca-13), [CA-14](../historias/US-08-solicitar-reserva.md#us-08-ca-14), [CA-15](../historias/US-08-solicitar-reserva.md#us-08-ca-15), [CA-16](../historias/US-08-solicitar-reserva.md#us-08-ca-16), [CA-17](../historias/US-08-solicitar-reserva.md#us-08-ca-17); US-09: [CA-05](../historias/US-09-ver-a-agenda-do-dia.md#us-09-ca-05)
- **CA dos RF afetados (regressão):** US-05: [CA-01](../historias/US-05-cadastrar-espaco.md#us-05-ca-01), [CA-04](../historias/US-05-cadastrar-espaco.md#us-05-ca-04); US-06: [CA-01](../historias/US-06-editar-espaco.md#us-06-ca-01), [CA-02](../historias/US-06-editar-espaco.md#us-06-ca-02), [CA-03](../historias/US-06-editar-espaco.md#us-06-ca-03), [CA-09](../historias/US-06-editar-espaco.md#us-06-ca-09); US-08: [CA-06](../historias/US-08-solicitar-reserva.md#us-08-ca-06), [CA-18](../historias/US-08-solicitar-reserva.md#us-08-ca-18); US-09: [CA-01](../historias/US-09-ver-a-agenda-do-dia.md#us-09-ca-01), [CA-02](../historias/US-09-ver-a-agenda-do-dia.md#us-09-ca-02), [CA-03](../historias/US-09-ver-a-agenda-do-dia.md#us-09-ca-03)
- **TA:** [TA-36](../historias/US-05-cadastrar-espaco.md#ta-36), [TA-38](../historias/US-05-cadastrar-espaco.md#ta-38), [TA-39](../historias/US-05-cadastrar-espaco.md#ta-39), [TA-48](../historias/US-06-editar-espaco.md#ta-48), [TA-49](../historias/US-06-editar-espaco.md#ta-49), [TA-50](../historias/US-06-editar-espaco.md#ta-50), [TA-56](../historias/US-06-editar-espaco.md#ta-56), [TA-68](../historias/US-08-solicitar-reserva.md#ta-68), [TA-69](../historias/US-08-solicitar-reserva.md#ta-69), [TA-70](../historias/US-08-solicitar-reserva.md#ta-70), [TA-72](../historias/US-08-solicitar-reserva.md#ta-72), [TA-74](../historias/US-08-solicitar-reserva.md#ta-74), [TA-79](../historias/US-08-solicitar-reserva.md#ta-79), [TA-80](../historias/US-08-solicitar-reserva.md#ta-80), [TA-81](../historias/US-08-solicitar-reserva.md#ta-81), [TA-82](../historias/US-08-solicitar-reserva.md#ta-82), [TA-83](../historias/US-08-solicitar-reserva.md#ta-83), [TA-84](../historias/US-08-solicitar-reserva.md#ta-84), [TA-93](../historias/US-09-ver-a-agenda-do-dia.md#ta-93), [TA-94](../historias/US-09-ver-a-agenda-do-dia.md#ta-94), [TA-95](../historias/US-09-ver-a-agenda-do-dia.md#ta-95), [TA-97](../historias/US-09-ver-a-agenda-do-dia.md#ta-97)
- **Endpoint ou tela:** `POST /api/espacos/`; `/espacos`; `PATCH /api/espacos/{id}/`; `POST /api/reservas/`; `/reservas/nova`; `GET /api/reservas/regras-de-agenda/`; `GET /api/espacos/`; `GET /api/reservas/ocupacao/`
- **Código:** `espacos/application/casos_de_uso.py::CadastrarEspaco.executar`, `espacos/domain/espaco_esportivo.py::EspacoEsportivo`, `espacos/domain/horario_de_funcionamento.py::HorarioDeFuncionamento`, `espacos/application/casos_de_uso.py::EditarEspaco.executar`, `espacos/domain/espaco_esportivo.py::EspacoEsportivo.alterar_dados`, `espacos/infrastructure/repositorio_django.py::RepositorioEspacosDjango.salvar`, `espacos/domain/excecoes.py::HorarioIncompativelComReservas`, `reservas/domain/regras_de_agenda.py::garantir_regras_de_agenda`, `reservas/domain/reserva.py::Reserva.solicitar`, `reservas/domain/funcionamento.py::FuncionamentoDoEspaco`, `reservas/domain/regras_de_agenda.py::data_limite_para_reservar`, `reservas/domain/regras_de_agenda.py::DURACAO_SUGERIDA`, `reservas/api/serializers.py::RegrasDeAgendaSaidaSerializer.vigentes`, `espacos/api/serializers.py::EspacoSaidaSerializer`, `reservas/domain/regras_de_agenda.py::horarios_livres`, `reservas/application/casos_de_uso.py::ConsultarOcupacaoDoDia.executar`, `reservas/domain/regras_de_agenda.py::garantir_data_reservavel`, `reservas/domain/regras_de_agenda.py::motivo_de_indisponibilidade`

## <a id="dec-08"></a>DEC-08 · Cobertura-alvo dos testes

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-08.md)) |
| **Pergunta** | Que meta de qualidade dos testes o grupo adota, já que a disciplina de Projeto de Programação não exige testes automatizados nem cobertura? |
| **Opção adotada** | 100% de linhas e ramos nas camadas `domain` e `application` de `espacos` e `reservas`; no mínimo 99% no total (`fail_under`). Antes da entrega: testes por propriedade no perfil `exaustivo` e testes de mutação sem mutante sobrevivente sem justificativa. |
| **Responsável** | Max Zimmermann dos Reis (grupo). Decisão interna; não depende do professor. |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** [RNF-S03](../requisitos/rnf.md#rnf-s03)
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-09"></a>DEC-09 · Formato da matrícula

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-09.md)) |
| **Pergunta** | Qual é o formato da matrícula na instituição (quantidade de caracteres, só dígitos, prefixo)? Ela precisa ser conferida com o cadastro acadêmico? |
| **Opção adotada** | A matrícula é obrigatória, única e formada só por dígitos, sem quantidade mínima ou máxima definida pela instituição; o limite de 20 caracteres continua apenas como limite técnico do armazenamento. |
| **Responsável** | Max Zimmermann dos Reis (grupo), com o professor. |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 9 TAs a rever (1 manuais), de 9 CAs em 2 histórias: 5 CAs dependem diretamente da DEC e 4 verificam os RF afetados |

- **RF:** [RF-32](matriz.md#rf-32), [RF-32.1](matriz.md#rf-32-1)
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):**
  - RF-32: [UC-01](../casos-de-uso/README.md#uc-01) · fluxo principal — [UC-01 passos 1 a 4](../casos-de-uso/fichas-resumidas.md#uc01-p1)
  - RF-32.1: [UC-01](../casos-de-uso/README.md#uc-01) · exceção — [UC-01 E3.1](../casos-de-uso/fichas-resumidas.md#uc01-e3-1)
- **US:** [US-01](../historias/US-01-criar-minha-conta.md), [US-02](../historias/US-02-entrar-no-sistema.md)
- **CA que dependem da DEC:** US-01: [CA-02](../historias/US-01-criar-minha-conta.md#us-01-ca-02), [CA-03](../historias/US-01-criar-minha-conta.md#us-01-ca-03), [CA-05](../historias/US-01-criar-minha-conta.md#us-01-ca-05), [CA-06](../historias/US-01-criar-minha-conta.md#us-01-ca-06), [CA-07](../historias/US-01-criar-minha-conta.md#us-01-ca-07)
- **CA dos RF afetados (regressão):** US-01: [CA-01](../historias/US-01-criar-minha-conta.md#us-01-ca-01), [CA-04](../historias/US-01-criar-minha-conta.md#us-01-ca-04), [CA-10](../historias/US-01-criar-minha-conta.md#us-01-ca-10); US-02: [CA-03](../historias/US-02-entrar-no-sistema.md#us-02-ca-03)
- **TA:** [TA-01](../historias/US-01-criar-minha-conta.md#ta-01), [TA-02](../historias/US-01-criar-minha-conta.md#ta-02), [TA-03](../historias/US-01-criar-minha-conta.md#ta-03), [TA-04 (manual)](../historias/US-01-criar-minha-conta.md#ta-04), [TA-05](../historias/US-01-criar-minha-conta.md#ta-05), [TA-06](../historias/US-01-criar-minha-conta.md#ta-06), [TA-07](../historias/US-01-criar-minha-conta.md#ta-07), [TA-10](../historias/US-01-criar-minha-conta.md#ta-10), [TA-13](../historias/US-02-entrar-no-sistema.md#ta-13)
- **Endpoint ou tela:** `POST /api/auth/cadastro/`; `/cadastro`
- **Código:** `contas/application/casos_de_uso.py::CadastrarSolicitante.executar`, `contas/domain/cadastro.py::DadosDeCadastro`, `contas/domain/excecoes.py::MatriculaInvalida`

## <a id="dec-10"></a>DEC-10 · Nome de espaço único

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-10.md)) |
| **Pergunta** | Dois espaços esportivos podem ter o mesmo nome? Se não, "Ginásio A" e "ginásio a" contam como o mesmo nome? |
| **Opção adotada** | O nome é único sem diferenciar maiúsculas de minúsculas, comparado depois de removidos os espaços das pontas e os repetidos. Cadastrar ou renomear para um nome já usado é recusado. |
| **Responsável** | Max Zimmermann dos Reis (grupo), com o professor como representante do cliente. |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 6 TAs a rever (0 manuais), de 6 CAs em 2 histórias: 3 CAs dependem diretamente da DEC e 3 verificam os RF afetados |

- **RF:** [RF-05.2](matriz.md#rf-05-2), [RF-06.2](matriz.md#rf-06-2)
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):**
  - RF-05.2: [UC-14](../casos-de-uso/README.md#uc-14) · exceção — [UC-14 E6.1](../casos-de-uso/UC-14-cadastrar-espaco.md#e6-1), [UC-14 E7.1](../casos-de-uso/UC-14-cadastrar-espaco.md#e7-1), [UC-15 E4.5](../casos-de-uso/fichas-resumidas.md#uc15-e4-5)
  - RF-06.2: [UC-15](../casos-de-uso/README.md#uc-15) · exceção — [UC-15 E4.1](../casos-de-uso/fichas-resumidas.md#uc15-e4-1), [UC-15 E4.4](../casos-de-uso/fichas-resumidas.md#uc15-e4-4)
- **US:** [US-05](../historias/US-05-cadastrar-espaco.md), [US-06](../historias/US-06-editar-espaco.md)
- **CA que dependem da DEC:** US-05: [CA-10](../historias/US-05-cadastrar-espaco.md#us-05-ca-10), [CA-11](../historias/US-05-cadastrar-espaco.md#us-05-ca-11); US-06: [CA-08](../historias/US-06-editar-espaco.md#us-06-ca-08)
- **CA dos RF afetados (regressão):** US-06: [CA-02](../historias/US-06-editar-espaco.md#us-06-ca-02), [CA-04](../historias/US-06-editar-espaco.md#us-06-ca-04), [CA-07](../historias/US-06-editar-espaco.md#us-06-ca-07)
- **TA:** [TA-45](../historias/US-05-cadastrar-espaco.md#ta-45), [TA-46](../historias/US-05-cadastrar-espaco.md#ta-46), [TA-49](../historias/US-06-editar-espaco.md#ta-49), [TA-51](../historias/US-06-editar-espaco.md#ta-51), [TA-54](../historias/US-06-editar-espaco.md#ta-54), [TA-55](../historias/US-06-editar-espaco.md#ta-55)
- **Endpoint ou tela:** `POST /api/espacos/`; `/espacos`; `PATCH /api/espacos/{id}/`
- **Código:** `espacos/application/casos_de_uso.py::CadastrarEspaco.executar`, `espacos/application/repositorio.py::RepositorioEspacos.existe_com_nome`, `espacos/infrastructure/models.py::EspacoEsportivoModel`, `espacos/infrastructure/repositorio_django.py::RepositorioEspacosDjango.salvar`, `espacos/domain/espaco_esportivo.py::EspacoEsportivo.alterar_dados`, `espacos/application/casos_de_uso.py::EditarEspaco.executar`

## <a id="dec-11"></a>DEC-11 · Períodos ocupados por outras pessoas na agenda do dia

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-11.md)) |
| **Pergunta** | Um Solicitante pode ver, antes de pedir, os períodos de um espaço já ocupados por reservas de outras pessoas? Com quais dados? |
| **Opção adotada** | **a)** Sim. A [agenda do dia](../glossario.md#agenda-do-dia) mostra a qualquer usuário identificado o início, o término e a situação de cada [horário ocupado](../glossario.md#horario-ocupado), nunca quem pediu, a finalidade nem o motivo. Fora da agenda, a reserva de outra pessoa continua inexistente para o Solicitante. |
| **Responsável** | Max Zimmermann dos Reis (grupo), com o professor como representante do cliente. |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 5 TAs a rever (0 manuais), de 5 CAs em 1 histórias: 2 CAs dependem diretamente da DEC e 3 verificam os RF afetados |

- **RF:** [RF-29](matriz.md#rf-29)
- **RNF:** [RNF-F06](../requisitos/rnf.md#rnf-f06)
- **UC (passo, alternativa ou exceção):**
  - RF-29: [UC-06](../casos-de-uso/README.md#uc-06) · fluxo principal — [UC-06 passo 3](../casos-de-uso/fichas-resumidas.md#uc06-p3), [UC-04 A3.1](../casos-de-uso/UC-04-solicitar-reserva.md#a3-1)
- **US:** [US-09](../historias/US-09-ver-a-agenda-do-dia.md)
- **CA que dependem da DEC:** US-09: [CA-01](../historias/US-09-ver-a-agenda-do-dia.md#us-09-ca-01), [CA-10](../historias/US-09-ver-a-agenda-do-dia.md#us-09-ca-10)
- **CA dos RF afetados (regressão):** US-09: [CA-04](../historias/US-09-ver-a-agenda-do-dia.md#us-09-ca-04), [CA-06](../historias/US-09-ver-a-agenda-do-dia.md#us-09-ca-06), [CA-09](../historias/US-09-ver-a-agenda-do-dia.md#us-09-ca-09)
- **TA:** [TA-93](../historias/US-09-ver-a-agenda-do-dia.md#ta-93), [TA-96](../historias/US-09-ver-a-agenda-do-dia.md#ta-96), [TA-98](../historias/US-09-ver-a-agenda-do-dia.md#ta-98), [TA-101](../historias/US-09-ver-a-agenda-do-dia.md#ta-101), [TA-102](../historias/US-09-ver-a-agenda-do-dia.md#ta-102)
- **Endpoint ou tela:** `GET /api/reservas/ocupacao/`; `/reservas/nova`
- **Código:** `reservas/application/casos_de_uso.py::ConsultarOcupacaoDoDia.executar`, `reservas/application/ocupacao_do_dia.py::OcupacaoDoDia`

## <a id="dec-12"></a>DEC-12 · Metas de desempenho

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-12.md)) |
| **Pergunta** | Em quanto tempo a consulta de reservas e a agenda do dia precisam responder, e com quantas reservas cadastradas essa meta vale? |
| **Opção adotada** | Com **1.000 reservas** cadastradas: a consulta de reservas responde em até **1 s** no percentil 95 (inclusive a lista do Gestor sem critério, com todas as reservas na resposta); a agenda do dia responde em até **500 ms** no percentil 95. Medido dentro do ambiente de execução local (container do backend, com o banco no container ao lado), sem contar a rede nem o navegador. |
| **Responsável** | Max Zimmermann dos Reis (grupo), com o professor como representante do cliente. |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** [RNF-P01](../requisitos/rnf.md#rnf-p01), [RNF-P02](../requisitos/rnf.md#rnf-p02)
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-13"></a>DEC-13 · Mudança de situação em relação ao horário da reserva

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-13.md)) |
| **Pergunta** | A mudança de situação deve depender do horário da reserva? Em especial: (1) o Gestor pode [concluir](../glossario.md#concluida) uma reserva cujo término ainda não chegou? (2) pode [confirmar](../glossario.md#confirmada) ou [recusar](../glossario.md#recusada) uma reserva cujo início já passou? (3) o Solicitante ou o Gestor podem [cancelar](../glossario.md#cancelada) depois do início? (4) o que acontece com uma reserva [Solicitada](../glossario.md#solicitada) que ninguém decidiu até a data dela passar? |
| **Opção adotada** | O Gestor só conclui uma reserva a partir do término dela e só recusa ou cancela uma reserva antes do início dela; confirmar, o cancelamento pelo Solicitante e a ocupação do horário pela Solicitada não decidida não dependem do horário. |
| **Responsável** | Max Zimmermann dos Reis (grupo), com o professor como representante do cliente. |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 31 TAs a rever (0 manuais), de 31 CAs em 10 histórias: 15 CAs dependem diretamente da DEC e 16 verificam os RF afetados |

- **RF:** [RF-16](matriz.md#rf-16), [RF-17](matriz.md#rf-17), [RF-18](matriz.md#rf-18), [RF-19](matriz.md#rf-19), [RF-20](matriz.md#rf-20), [RF-21](matriz.md#rf-21), [RF-24.1](matriz.md#rf-24-1)
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):**
  - RF-16: [UC-07](../casos-de-uso/README.md#uc-07) · fluxo principal — [UC-07 passo 2](../casos-de-uso/fichas-resumidas.md#uc07-p2), [UC-08 passo 3](../casos-de-uso/fichas-resumidas.md#uc08-p3), [UC-10 passo 2](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#p2)
  - RF-17: [UC-17](../casos-de-uso/README.md#uc-17) · fluxo principal — [UC-10 passos 1 a 8, variação UC-17](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#v-uc-17)
  - RF-18: [UC-18](../casos-de-uso/README.md#uc-18) · fluxo principal — [UC-10 passos 1 a 8, variação UC-18](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#v-uc-18)
  - RF-19: [UC-19](../casos-de-uso/README.md#uc-19) · fluxo principal — [UC-10 passos 1 a 8, variação UC-19](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#v-uc-19)
  - RF-20: [UC-11](../casos-de-uso/README.md#uc-11) · fluxo principal (pelo Gestor) — [UC-10 passos 1 a 8, variação UC-11](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#v-uc-11)
  - RF-21: [UC-11](../casos-de-uso/README.md#uc-11) · fluxo principal (pelo Solicitante, na própria) — [UC-10 passos 1 a 8, variação UC-11](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#v-uc-11)
  - RF-24.1: [UC-10](../casos-de-uso/README.md#uc-10) · exceção (herdada pelos filhos) — [UC-10 E6.8](../casos-de-uso/UC-10-alterar-situacao-da-reserva.md#e6-8)
- **US:** [US-07](../historias/US-07-desativar-e-reativar-espaco.md), [US-08](../historias/US-08-solicitar-reserva.md), [US-10](../historias/US-10-acompanhar-minhas-reservas.md), [US-11](../historias/US-11-acompanhar-todas-as-reservas.md), [US-12](../historias/US-12-ver-detalhe-e-historico.md), [US-13](../historias/US-13-cancelar-uma-reserva.md), [US-14](../historias/US-14-confirmar-uma-reserva.md), [US-15](../historias/US-15-recusar-uma-reserva.md), [US-16](../historias/US-16-concluir-uma-reserva.md), [US-20](../historias/US-20-cancelar-qualquer-reserva.md)
- **CA que dependem da DEC:** US-08: [CA-23](../historias/US-08-solicitar-reserva.md#us-08-ca-23); US-13: [CA-01](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-01), [CA-02](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-02); US-14: [CA-01](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-01), [CA-03](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-03), [CA-04](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-04); US-15: [CA-01](../historias/US-15-recusar-uma-reserva.md#us-15-ca-01), [CA-03](../historias/US-15-recusar-uma-reserva.md#us-15-ca-03), [CA-07](../historias/US-15-recusar-uma-reserva.md#us-15-ca-07); US-16: [CA-01](../historias/US-16-concluir-uma-reserva.md#us-16-ca-01), [CA-02](../historias/US-16-concluir-uma-reserva.md#us-16-ca-02), [CA-04](../historias/US-16-concluir-uma-reserva.md#us-16-ca-04), [CA-07](../historias/US-16-concluir-uma-reserva.md#us-16-ca-07); US-20: [CA-02](../historias/US-20-cancelar-qualquer-reserva.md#us-20-ca-02), [CA-03](../historias/US-20-cancelar-qualquer-reserva.md#us-20-ca-03)
- **CA dos RF afetados (regressão):** US-07: [CA-04](../historias/US-07-desativar-e-reativar-espaco.md#us-07-ca-04); US-10: [CA-02](../historias/US-10-acompanhar-minhas-reservas.md#us-10-ca-02); US-11: [CA-03](../historias/US-11-acompanhar-todas-as-reservas.md#us-11-ca-03); US-12: [CA-01](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-01), [CA-04](../historias/US-12-ver-detalhe-e-historico.md#us-12-ca-04); US-13: [CA-03](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-03), [CA-04](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-04), [CA-07](../historias/US-13-cancelar-uma-reserva.md#us-13-ca-07); US-14: [CA-02](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-02), [CA-05](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-05), [CA-09](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-09), [CA-10](../historias/US-14-confirmar-uma-reserva.md#us-14-ca-10); US-15: [CA-02](../historias/US-15-recusar-uma-reserva.md#us-15-ca-02); US-16: [CA-03](../historias/US-16-concluir-uma-reserva.md#us-16-ca-03), [CA-05](../historias/US-16-concluir-uma-reserva.md#us-16-ca-05); US-20: [CA-01](../historias/US-20-cancelar-qualquer-reserva.md#us-20-ca-01)
- **TA:** [TA-61](../historias/US-07-desativar-e-reativar-espaco.md#ta-61), [TA-89](../historias/US-08-solicitar-reserva.md#ta-89), [TA-104](../historias/US-10-acompanhar-minhas-reservas.md#ta-104), [TA-117](../historias/US-11-acompanhar-todas-as-reservas.md#ta-117), [TA-125](../historias/US-12-ver-detalhe-e-historico.md#ta-125), [TA-128](../historias/US-12-ver-detalhe-e-historico.md#ta-128), [TA-137](../historias/US-13-cancelar-uma-reserva.md#ta-137), [TA-138](../historias/US-13-cancelar-uma-reserva.md#ta-138), [TA-139](../historias/US-13-cancelar-uma-reserva.md#ta-139), [TA-140](../historias/US-13-cancelar-uma-reserva.md#ta-140), [TA-143](../historias/US-13-cancelar-uma-reserva.md#ta-143), [TA-147](../historias/US-14-confirmar-uma-reserva.md#ta-147), [TA-148](../historias/US-14-confirmar-uma-reserva.md#ta-148), [TA-149](../historias/US-14-confirmar-uma-reserva.md#ta-149), [TA-150](../historias/US-14-confirmar-uma-reserva.md#ta-150), [TA-151](../historias/US-14-confirmar-uma-reserva.md#ta-151), [TA-155](../historias/US-14-confirmar-uma-reserva.md#ta-155), [TA-156](../historias/US-14-confirmar-uma-reserva.md#ta-156), [TA-161](../historias/US-15-recusar-uma-reserva.md#ta-161), [TA-162](../historias/US-15-recusar-uma-reserva.md#ta-162), [TA-163](../historias/US-15-recusar-uma-reserva.md#ta-163), [TA-167](../historias/US-15-recusar-uma-reserva.md#ta-167), [TA-170](../historias/US-16-concluir-uma-reserva.md#ta-170), [TA-171](../historias/US-16-concluir-uma-reserva.md#ta-171), [TA-172](../historias/US-16-concluir-uma-reserva.md#ta-172), [TA-173](../historias/US-16-concluir-uma-reserva.md#ta-173), [TA-174](../historias/US-16-concluir-uma-reserva.md#ta-174), [TA-176](../historias/US-16-concluir-uma-reserva.md#ta-176), [TA-190](../historias/US-20-cancelar-qualquer-reserva.md#ta-190), [TA-191](../historias/US-20-cancelar-qualquer-reserva.md#ta-191), [TA-192](../historias/US-20-cancelar-qualquer-reserva.md#ta-192)
- **Endpoint ou tela:** `GET /api/reservas/`; `GET /api/reservas/{id}/`; `/reservas`; `/reservas/:reservaId`; `PATCH /api/reservas/{id}/situacao/`
- **Código:** `reservas/domain/reserva.py::Reserva.acoes_permitidas_para`, `reservas/domain/situacao.py::transicoes_a_partir_de`, `reservas/api/serializers.py::ReservaSaidaSerializer.get_acoes_disponiveis`, `reservas/application/casos_de_uso.py::AlterarSituacaoReserva.executar`, `reservas/domain/reserva.py::Reserva.alterar_situacao`, `reservas/domain/situacao.py::SITUACOES_QUE_EXIGEM_MOTIVO`, `reservas/domain/situacao.py::DESTINOS_POR_PAPEL`, `reservas/domain/situacao.py::momento_permite`, `reservas/domain/excecoes.py::ConclusaoAntesDoTermino`, `reservas/domain/excecoes.py::MudancaAposOInicio`

## <a id="dec-14"></a>DEC-14 · Alternativas e exceções nos casos de uso

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-14.md)) |
| **Pergunta** | Nas fichas de caso de uso, as exceções são numeradas com `E` (como sugere A3·s12: `A3` / `E5`) ou tudo fica como `A` (como A3·s15 numera uma exceção, `A2.2`)? |
| **Opção adotada** | Alternativas numeradas com `A` e exceções com `E`, ligadas ao passo (`A3.1`, `E9.1`), como nas fichas de caso de uso desde a REQ-04 ([decisão i](../casos-de-uso/README.md#decisao-i)). Nada muda. |
| **Responsável** | Professor (resposta); grupo (decisão). |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-15"></a>DEC-15 · Critérios de aceite em Dado/Quando/Então

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-15.md)) |
| **Pergunta** | O formato Dado/Quando/Então dos critérios de aceite atende à disciplina de Requisitos? |
| **Opção adotada** | Os critérios de aceite são escritos em Dado/Quando/Então, como os 156 CAs das [histórias](../historias/README.md). Nada muda. |
| **Responsável** | Professor (resposta); grupo (decisão). |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-16"></a>DEC-16 · Rastreabilidade até o código

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-16.md)) |
| **Pergunta** | Os slides param em CA/TA. A rastreabilidade deve ir também até a implementação (endpoint ou tela e código)? |
| **Opção adotada** | A rastreabilidade vai até o endpoint ou a tela e o código, como colunas complementares da [matriz](README.md#decisao-b), geradas dos campos Evidência (complementar) e Código (complementar) das fichas de RF. Nada muda. |
| **Responsável** | Professor (resposta); grupo (decisão). |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-17"></a>DEC-17 · Convenção de versão dos documentos

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-17.md)) |
| **Pergunta** | O professor diz que 0.1 → 0.2 → 1.0 → 1.1 "não é regra universal" (A4·s15). O grupo adota essa convenção ou define a sua? |
| **Opção adotada** | 0.1 Rascunho → 0.2 Em revisão → 1.0 Aprovado (primeira baseline) → 1.1, 1.2… (baselines seguintes, cada uma por um CR aprovado), como no [README da fonte oficial](../README.md#versão-e-estado). Nada muda. |
| **Responsável** | Professor (resposta); grupo (decisão). |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-18"></a>DEC-18 · Index Card das histórias

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-18.md)) |
| **Pergunta** | Quais campos compõem o "Index Card padrão"? O "Custo em Semanas" aceita fração? |
| **Opção adotada** | O Index Card tem nove campos (ID, título, história, valor, origem, prioridade, estimativa em custo em semanas, conversa e pronta quando), e o custo em semanas aceita fração (ex.: 1,2), como nas 19 [histórias](../historias/README.md#decisao-d). Nada muda. |
| **Responsável** | Professor (resposta); grupo (decisão). |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-19"></a>DEC-19 · Outros diagramas além dos casos de uso

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-19.md)) |
| **Pergunta** | Outros diagramas (sequência, C4, DER ou a jornada em raias) serão exigidos, ou só o diagrama de casos de uso? |
| **Opção adotada** | Além dos diagramas existentes, sem mudança, o grupo faz o DER. |
| **Responsável** | Professor (resposta); grupo (decisão). |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-20"></a>DEC-20 · Entrega separada dos documentos de Requisitos

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-20.md)) |
| **Pergunta** | Como os documentos de Requisitos são entregues? |
| **Opção adotada** | Os documentos de Requisitos são entregues à parte; o ZIP de Projeto de Programação continua com `README.md`, `src/` e `docs/`, sem `docs/fontes/`. |
| **Responsável** | Professor (resposta); grupo (decisão). |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-21"></a>DEC-21 · Capa do modelagem.pdf

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-21.md)) |
| **Pergunta** | A capa conta nas 6 páginas do `modelagem.pdf`, e precisa ser uma capa formal? |
| **Opção adotada** | A capa do `modelagem.pdf` fica fora do limite de 6 páginas e tem só o título e os nomes; a folga do plano do PDF fica para as quebras de página. |
| **Responsável** | Professor (resposta); grupo (decisão). |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-22"></a>DEC-22 · Modelo do contribuicoes.pdf

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-22.md)) |
| **Pergunta** | Há um modelo para o `contribuicoes.pdf`? |
| **Opção adotada** | Não há modelo do professor; o formato do `contribuicoes.pdf` fica a critério do grupo. |
| **Responsável** | Professor (resposta); grupo (decisão). |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-23"></a>DEC-23 · Apresentação

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-23.md)) |
| **Pergunta** | Como e onde é a apresentação do sistema? |
| **Opção adotada** | A apresentação é feita em aula, no notebook do grupo, com o sistema funcionando, em até 10 minutos. |
| **Responsável** | Professor (resposta); grupo (decisão). |
| **Prazo** | Decidida em 06/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-24"></a>DEC-24 · A necessidade de ser avisado de mudanças (NS-17) fica fora do 1.0

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-24.md)) |
| **Pergunta** | A necessidade [NS-17](../visao.md#ns-17) (ficar sabendo que a situação de um pedido próprio mudou, em especial quando um uso confirmado é cancelado) entra no 1.0 ou fica fora dele? |
| **Opção adotada** | **a)** A NS-17 fica registrada na Visão e **fora do 1.0**. O aviso ativo (e-mail, SMS ou aplicativo de mensagens) segue no fora do escopo "Notificações" da Visão. **b)** O Solicitante continua acompanhando a situação do pedido consultando o sistema ([NS-07](../visao.md#ns-07), [RF-13](../requisitos/rf-reservas.md#rf-13) e [RF-14](../requisitos/rf-reservas.md#rf-14)); isso atende a NS-17 só em parte. **c)** Nenhum RF, UC, US, CA, TA nem código muda. A NS-17 fica sem RF derivado até a REQ-13. **d)** O item "Bloqueio de períodos para manutenção ou eventos da instituição" (ACH-19) **continua fora do escopo**, sem NS própria; a evidência fica na [síntese do levantamento](../levantamento/sintese-do-levantamento.md) como motivo para reavaliá-lo com um cliente real. |
| **Responsável** | Max Zimmermann dos Reis (grupo). |
| **Prazo** | Decidida em 10/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-25"></a>DEC-25 · Atendente responsável como papel da especificação; um perfil cobre Atendente e Gestor no sistema mínimo

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-25.md)) |
| **Pergunta** | O enunciado do Projeto Final (§2) pede os papéis "solicitante, atendente responsável e gestor do serviço". O sistema só tem os perfis Solicitante e [Gestor](../glossario.md#gestor). Como a especificação trata os três papéis? |
| **Opção adotada** | **a)** O **Atendente responsável** é um papel da especificação: o servidor que opera os espaços no dia a dia e confirma, recusa, conclui e cancela reservas. **b)** O **Gestor do serviço** é o papel que cadastra e mantém os espaços e define as regras de uso. **c)** No sistema mínimo (1.0), **um único perfil cobre os dois papéis**: o perfil Gestor (`PerfilUsuario.GESTOR`, `PapelDoAtor.GESTOR`). Os dois papéis são distintos na especificação e coincidem no produto. **d)** O Solicitante segue como o outro papel; o Gestor também solicita em nome próprio ([DEC-04](../decisoes/DEC-04.md)). |
| **Responsável** | Max Zimmermann dos Reis (grupo). |
| **Prazo** | Decidida em 10/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 0 TAs a rever (0 manuais), de 0 CAs em 0 histórias: 0 CAs dependem diretamente da DEC e 0 verificam os RF afetados |

- **RF:** nenhum
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):** nenhum
- **US:** —
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** —
- **TA:** —
- **Endpoint ou tela:** nenhum
- **Código:** nenhum

## <a id="dec-26"></a>DEC-26 · O usuário autenticado pode trocar a própria senha

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-26.md)) |
| **Pergunta** | A troca da própria senha, hoje listada como fora do escopo na [Visão](../visao.md#fora-do-escopo), entra no 1.0? Se entrar, como tratar a senha atual errada, as sessões abertas em outros aparelhos e o limite de tentativas? |
| **Opção adotada** | **a)** O usuário autenticado, de qualquer perfil, troca **só a própria** senha informando a senha atual e a nova ([RF-41](../requisitos/rf-contas.md#rf-41)). A conta vem sempre da identificação, nunca de um dado do pedido. **b)** A senha nova segue a **mesma** política de senha do cadastro e precisa ser diferente da atual; as conferências vêm nesta ordem: limite de tentativas, campos informados, senha atual, igual à atual, política ([RF-41.1](../requisitos/rf-contas.md#rf-41-1)). **c)** Errar a senha atual é um erro de validação com código próprio (`SENHA_ATUAL_INCORRETA`, 400), **nunca** um 401: um 401 faria o navegador renovar ou encerrar a sessão, e a pessoa seria deslogada por errar a senha. **d)** A troca tem limite de 5 tentativas por minuto **por conta**, e não por origem do pedido (`LIMITE_TROCA_DE_SENHA_POR_USUARIO`), porque no Docker todos os acessos chegam da mesma origem ([RF-41.2](../requisitos/rf-contas.md#rf-41-2)). **e)** Depois da troca, a credencial de renovação das **outras** sessões da conta é revogada e a da sessão atual continua; o aparelho informa a própria credencial de renovação para a API saber qual manter, e sem ela todas são revogadas. **f)** A credencial de **acesso** já emitida não é revogável e vale até expirar (30 minutos): isso fica documentado como limitação conhecida ([L-04](../requisitos/srs.md#l-04)). **g)** **Fora do escopo:** recuperar a senha esquecida por e-mail, que exigiria um servidor de e-mail ([Notificações](../visao.md#fora-do-escopo)); quem esquece a senha continua dependendo da administração (Equipe de TI). |
| **Responsável** | Max Zimmermann dos Reis (grupo). |
| **Prazo** | Decidida em 16/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 7 TAs a rever (0 manuais), de 7 CAs em 1 histórias: 0 CAs dependem diretamente da DEC e 7 verificam os RF afetados |

- **RF:** [RF-41](matriz.md#rf-41), [RF-41.1](matriz.md#rf-41-1), [RF-41.2](matriz.md#rf-41-2)
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):**
  - RF-41: [UC-02](../casos-de-uso/README.md#uc-02) · alternativa (trocar a própria senha) — [UC-02 A4.4](../casos-de-uso/UC-02-autenticar.md#a4-4)
  - RF-41.1: [UC-02](../casos-de-uso/README.md#uc-02) · exceção — [UC-02 E4.4](../casos-de-uso/UC-02-autenticar.md#e4-4), [UC-02 E4.5](../casos-de-uso/UC-02-autenticar.md#e4-5), [UC-02 E4.6](../casos-de-uso/UC-02-autenticar.md#e4-6)
  - RF-41.2: [UC-02](../casos-de-uso/README.md#uc-02) · exceção — [UC-02 E4.3](../casos-de-uso/UC-02-autenticar.md#e4-3)
- **US:** [US-21](../historias/US-21-trocar-a-propria-senha.md)
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** US-21: [CA-01](../historias/US-21-trocar-a-propria-senha.md#us-21-ca-01), [CA-02](../historias/US-21-trocar-a-propria-senha.md#us-21-ca-02), [CA-03](../historias/US-21-trocar-a-propria-senha.md#us-21-ca-03), [CA-04](../historias/US-21-trocar-a-propria-senha.md#us-21-ca-04), [CA-05](../historias/US-21-trocar-a-propria-senha.md#us-21-ca-05), [CA-06](../historias/US-21-trocar-a-propria-senha.md#us-21-ca-06), [CA-07](../historias/US-21-trocar-a-propria-senha.md#us-21-ca-07)
- **TA:** [TA-194](../historias/US-21-trocar-a-propria-senha.md#ta-194), [TA-195](../historias/US-21-trocar-a-propria-senha.md#ta-195), [TA-196](../historias/US-21-trocar-a-propria-senha.md#ta-196), [TA-197](../historias/US-21-trocar-a-propria-senha.md#ta-197), [TA-198](../historias/US-21-trocar-a-propria-senha.md#ta-198), [TA-199](../historias/US-21-trocar-a-propria-senha.md#ta-199), [TA-200](../historias/US-21-trocar-a-propria-senha.md#ta-200)
- **Endpoint ou tela:** `POST /api/auth/senha/`; `/conta`
- **Código:** `contas/application/casos_de_uso.py::AlterarSenha`, `contas/api/views.py::AlterarSenhaView`, `components/sessao/FormularioDeTrocaDeSenha.tsx::FormularioDeTrocaDeSenha`, `pages/PaginaMinhaConta.tsx::PaginaMinhaConta`, `contas/domain/excecoes.py::SenhaAtualIncorreta`, `contas/domain/excecoes.py::NovaSenhaIgualAAtual`, `contas/domain/excecoes.py::SenhaFraca`, `contas/api/limites.py::LimiteDeTrocaDeSenhaPorUsuario`

## <a id="dec-27"></a>DEC-27 · O Gestor gerencia usuários pela tela: perfil e situação da conta

| Campo | Conteúdo |
|---|---|
| **Estado** | Decidida ([ficha](../decisoes/DEC-27.md)) |
| **Pergunta** | Trocar o perfil e desativar contas pela tela, hoje fora do escopo da [Visão](../visao.md#fora-do-escopo) e só possível pela administração da Equipe de TI, entra no 1.0 para o Gestor? Se entrar, quais regras impedem que o sistema fique sem Gestor, como tratar a corrida entre dois Gestores, o que acontece com a sessão e com as reservas de quem é rebaixado ou desativado? |
| **Opção adotada** | **a)** Só o Gestor lista os usuários e altera o **perfil** (Solicitante ou Gestor) e a **situação** da conta (ativa ou inativa) de outra pessoa ([RF-42](../requisitos/rf-contas.md#rf-42), [RF-43](../requisitos/rf-contas.md#rf-43)). Não há exclusão de usuário nem criação de usuário pela tela. **b)** Pedir o estado em que o usuário já está devolve sucesso e não muda nada (idempotente); promover e reativar são sempre permitidos. **c)** Ordem das conferências, uma regra de cada vez, no domínio: limite de tentativas → permissão → formato do pedido (perfil válido; ao menos um dos dois campos) → usuário existe (404) → mudança efetiva (senão, sucesso sem gravar) → o próprio Gestor não rebaixa a si (403 `NAO_PODE_REBAIXAR_A_SI_MESMO`) nem desativa a si (403 `NAO_PODE_DESATIVAR_A_SI_MESMO`) ([RF-43.1](../requisitos/rf-contas.md#rf-43-1), [RN-18](../requisitos/regras-de-negocio.md#rn-18)) → nunca fica sem Gestor ativo: rebaixar ou desativar o último Gestor ativo é recusado, mesmo quando quem pede é outra pessoa (409 `ULTIMO_GESTOR_ATIVO`) ([RF-43.2](../requisitos/rf-contas.md#rf-43-2), [RN-19](../requisitos/regras-de-negocio.md#rn-19)). Nenhuma recusa de regra usa 401: um 401 faria o navegador renovar ou encerrar a sessão. **d)** **Corrida:** dois Gestores que se rebaixam ou se desativam ao mesmo tempo passariam, cada um, na conferência isolada. A alteração roda numa transação que trava, em ordem de id, a linha do usuário e as de todos os Gestores ativos antes de contá-los; o domínio recebe a contagem já travada, e o segundo pedido vê o efeito do primeiro. **e)** **Sessão e perfil:** o perfil e a situação são lidos do banco a cada pedido, e não de uma credencial. Quem é rebaixado perde os poderes na próxima ação, com a mesma credencial; quem é desativado não entra (a mesma resposta de credenciais inválidas, sem revelar o estado da conta), a credencial de acesso dele deixa de valer e a de renovação não renova nem troca ([RNF-F07](../requisitos/rnf.md#rnf-f07)). Reativar devolve o acesso. **f)** **Reservas:** desativar ou rebaixar uma pessoa não mexe nas reservas dela; elas continuam como estão, e o Gestor continua podendo cancelá-las ou recusá-las pelas regras da [DEC-13](../decisoes/DEC-13.md). Reativar não restaura nada. **g)** A alteração tem limite de 30 tentativas por minuto **por conta de quem pede** (`LIMITE_GESTAO_DE_USUARIOS_POR_USUARIO`), o mesmo mecanismo da troca de senha. **h)** **Fora do escopo:** criar usuário e redefinir a senha de outra pessoa pela tela; registrar quem alterou quem (auditoria); revogar sessões de quem foi rebaixado ou desativado em outros aparelhos além do que já vale na próxima ação (o perfil e a situação são lidos do banco a cada pedido, então a credencial já emitida deixa de dar poderes ou acesso na hora; não há "sair de todos os aparelhos" pela tela). |
| **Responsável** | Max Zimmermann dos Reis (grupo). |
| **Prazo** | Decidida em 16/11/2026. |
| **Tipo de mudança se a resposta for outra** | decidida: outra resposta só por CR (comportamental) |
| **Regressão estimada** | 8 TAs a rever (0 manuais), de 8 CAs em 1 histórias: 0 CAs dependem diretamente da DEC e 8 verificam os RF afetados |

- **RF:** [RF-42](matriz.md#rf-42), [RF-43](matriz.md#rf-43), [RF-43.1](matriz.md#rf-43-1), [RF-43.2](matriz.md#rf-43-2)
- **RNF:** nenhum
- **UC (passo, alternativa ou exceção):**
  - RF-42: [UC-23](../casos-de-uso/README.md#uc-23) · fluxo principal — [UC-23 passos 1 a 3](../casos-de-uso/fichas-resumidas.md#uc23-p1)
  - RF-43: [UC-23](../casos-de-uso/README.md#uc-23) · fluxo principal — [UC-23 passos 4 a 6](../casos-de-uso/fichas-resumidas.md#uc23-p4)
  - RF-43.1: [UC-23](../casos-de-uso/README.md#uc-23) · exceção — [UC-23 E6.5](../casos-de-uso/fichas-resumidas.md#uc23-e6-5), [UC-23 E6.6](../casos-de-uso/fichas-resumidas.md#uc23-e6-6)
  - RF-43.2: [UC-23](../casos-de-uso/README.md#uc-23) · exceção — [UC-23 E6.7](../casos-de-uso/fichas-resumidas.md#uc23-e6-7)
- **US:** [US-22](../historias/US-22-gerir-usuarios.md)
- **CA que dependem da DEC:** —
- **CA dos RF afetados (regressão):** US-22: [CA-01](../historias/US-22-gerir-usuarios.md#us-22-ca-01), [CA-02](../historias/US-22-gerir-usuarios.md#us-22-ca-02), [CA-03](../historias/US-22-gerir-usuarios.md#us-22-ca-03), [CA-04](../historias/US-22-gerir-usuarios.md#us-22-ca-04), [CA-05](../historias/US-22-gerir-usuarios.md#us-22-ca-05), [CA-06](../historias/US-22-gerir-usuarios.md#us-22-ca-06), [CA-07](../historias/US-22-gerir-usuarios.md#us-22-ca-07), [CA-08](../historias/US-22-gerir-usuarios.md#us-22-ca-08)
- **TA:** [TA-201](../historias/US-22-gerir-usuarios.md#ta-201), [TA-202](../historias/US-22-gerir-usuarios.md#ta-202), [TA-203](../historias/US-22-gerir-usuarios.md#ta-203), [TA-204](../historias/US-22-gerir-usuarios.md#ta-204), [TA-205](../historias/US-22-gerir-usuarios.md#ta-205), [TA-206](../historias/US-22-gerir-usuarios.md#ta-206), [TA-207](../historias/US-22-gerir-usuarios.md#ta-207), [TA-208](../historias/US-22-gerir-usuarios.md#ta-208)
- **Endpoint ou tela:** `GET /api/usuarios/`; `/usuarios`; `PATCH /api/usuarios/{id}/`
- **Código:** `contas/application/casos_de_uso.py::ListarUsuarios`, `contas/infrastructure/repositorio_django.py::RepositorioGestaoDeUsuariosDjango`, `contas/api/views.py::UsuariosView`, `compartilhado/domain/paginacao.py::Paginacao`, `pages/PaginaUsuarios.tsx::PaginaUsuarios`, `contas/application/casos_de_uso.py::AlterarUsuario`, `contas/domain/gestao.py::situacao_pedida`, `contas/api/views.py::UsuarioDetalheView`, `contas/api/limites.py::LimiteDeGestaoDeUsuariosPorUsuario`, `components/usuarios/DialogoDeUsuario.tsx::DialogoDeUsuario`, `contas/domain/gestao.py::garantir_alteracao_permitida`, `contas/domain/excecoes.py::NaoPodeRebaixarASiMesmo`, `contas/domain/excecoes.py::NaoPodeDesativarASiMesmo`, `contas/domain/excecoes.py::UltimoGestorAtivo`
