# Referência candidata — Conecta Campus, Requisitos 1.0

| Identificação | Responsabilidade | Fonte oficial |
|---|---|---|
| **BL-01 • 0.1 • Rascunho** (manifesto da baseline candidata) | Autor: Max Zimmermann dos Reis • Revisor: Matheus Cezar Santos • Aprovador: Eduardo Almeida da Cunha | `docs/fontes/requisitos/baselines/conecta-campus-1.0-candidata.md` |

Modelo A4·s16: **baseline = manifesto + versões exatas de cada artefato + aprovação registrada + local de consulta**. Este arquivo tem o manifesto e as versões exatas; a aprovação e a referência Git ainda **não existem**. Ele é uma candidata: nada aqui está aprovado, nenhum documento mudou de estado, e salvo, commit ou push não são aprovação (A4·s14, s22–24).

**A especificação desta candidata e o código estão alinhados:** os CR-01 a CR-04 (respostas da Aula 7) foram aplicados nos requisitos em 10/11/2026 (REQ-13) e implementados nas tarefas RES-11 (16/11/2026), RES-12, ESP-07 e AUT-12 (17/11/2026); nenhum TA fica pendente. A [matriz](../rastreabilidade/matriz.md) e a [cobertura](../rastreabilidade/cobertura.md) mostram os TA automatizados e os manuais.

## Histórico de revisões

| Versão | Data | Autor | Alteração e referência da aprovação |
|---|---|---|---|
| 0.1 | 05/11/2026 | Max Zimmermann dos Reis | Criação da referência candidata: manifesto gerado, decisões que faltam, lacunas aceitas e checklist de aprovação (REQ-06). Sem aprovação. |
| 0.1 | 06/11/2026 | Max Zimmermann dos Reis | Respostas da Aula 7 (GES-02): nenhuma DEC aberta (o bloco gerado fica vazio), só o ponto 4 do `CLAUDE.md` segue aberto, evidência do item 2 do checklist e manifesto gerado de novo. A baseline continua candidata. Sem aprovação. |
| 0.1 | 07/11/2026 | Max Zimmermann dos Reis | AUT-08: a L-03 sai das lacunas aceitas (resolvida pelo RF-33.2 e pelo RNF-F12) e o manifesto é gerado de novo. A baseline continua candidata. Sem aprovação. |
| 0.1 | 08/11/2026 | Max Zimmermann dos Reis | Renumeração dos TAs: TA-19 e TA-20 passam a TA-20 e TA-21, e TA-21 a TA-158 passam a TA-24 a TA-161, para os TA-19, TA-22 e TA-23 novos da US-03 (revogação e troca da credencial de renovação) seguirem a ordem das histórias (AUT-09). Mudança editorial, sem nova obrigação. Sem aprovação. |
| 0.1 | 09/11/2026 | Max Zimmermann dos Reis | Renumeração dos TAs: TA-96 a TA-107 passam a TA-97, TA-98, TA-99, TA-102, TA-103, TA-105, TA-106, TA-107, TA-109, TA-110, TA-113 e TA-114, e TA-108 a TA-161 passam a TA-115 a TA-168, para os TAs novos das US-10 e US-11 (consulta em páginas) seguirem a ordem das histórias (RES-10). Mudança editorial, sem nova obrigação. Sem aprovação. |
| 0.1 | 09/11/2026 | Max Zimmermann dos Reis | RES-10: a L-05 sai das lacunas aceitas (resolvida pelo RF-12.2 e pela medição nova do RNF-P01) e o manifesto é gerado de novo. A baseline continua candidata. Sem aprovação. |
| 0.1 | 10/11/2026 | Max Zimmermann dos Reis | REQ-13: CR-01 a CR-04 aplicados na especificação, com o código pendente nas tarefas RES-11, RES-12, ESP-07 e AUT-12; 25 CAs com a marca "implementação pendente" e RF-24.1 novo; manifesto gerado de novo; números dos TA manuais do checklist corrigidos (TA-04, TA-185, TA-192). A especificação está adiante do código de propósito. A baseline continua candidata. Sem aprovação. |
| 0.1 | 17/11/2026 | Max Zimmermann dos Reis | ESP-07 (CR-03): o código chega à especificação; os 6 critérios da tarefa deixam de ter a marca de implementação pendente; manifesto gerado de novo. Sem aprovação. |

## 1. Identificação

| Campo | Conteúdo |
|---|---|
| **Baseline** | Conecta Campus — Requisitos 1.0 |
| **Estado** | Candidata, aguardando aprovação |
| **Escopo** | Toda a fonte oficial `docs/fontes/requisitos/`: Visão, glossário, SRS e fichas de RF e RNF, casos de uso, histórias, decisões, mudanças e rastreabilidade (seção 2). |
| **Critério de sucesso** | CS-07 da [Visão](../visao.md#critérios-de-sucesso): os documentos chegam à versão 1.0 antes de 20/11/2026, com cada DEC decidida ou aceita como premissa. |
| **Baseline anterior** | Nenhuma (primeira baseline). |

## 2. Manifesto

Gerado por `python scripts/gerar_rastreabilidade.py --manifesto` entre os marcadores abaixo; não edite à mão. O `--verificar` acusa qualquer artefato que mude depois do manifesto, e a versão acordada é a que tem este hash, não "o arquivo mais novo". Na aprovação, todos os documentos devem estar na versão e no estado aprovados (1.0 • Aprovado), e o manifesto é gerado de novo.

<!-- manifesto:inicio -->
121 artefatos (todo `.md`, `.puml` e `.csv` de `docs/fontes/requisitos/`, menos `baselines/`). SHA-256 do conteúdo com fim de linha LF, 8 primeiros caracteres. Impressão do manifesto: `729f30b2`.

| Artefato | ID | Versão | Estado | Caminho (a partir de `docs/fontes/requisitos/`) | SHA-256 |
|---|---|---|---|---|---|
| Requisitos do Conecta Campus — fonte oficial | IND-01 | 0.1 | Rascunho | `README.md` | `5b386ec6` |
| Casos de uso | UCD-01 | 0.1 | Rascunho | `casos-de-uso/README.md` | `37239deb` |
| UC-02 · Autenticar | UC-02 | 0.1 | Rascunho | `casos-de-uso/UC-02-autenticar.md` | `6f6e5b65` |
| UC-04 · Solicitar reserva | UC-04 | 0.1 | Rascunho | `casos-de-uso/UC-04-solicitar-reserva.md` | `72929dcc` |
| UC-10 · Alterar situação da reserva {abstrato} | UC-10 | 0.1 | Rascunho | `casos-de-uso/UC-10-alterar-situacao-da-reserva.md` | `407557b2` |
| UC-14 · Cadastrar espaço | UC-14 | 0.1 | Rascunho | `casos-de-uso/UC-14-cadastrar-espaco.md` | `a8c80988` |
| Diagrama de apoio (fonte PlantUML) | UCD-02 | 0.1 | Rascunho | `casos-de-uso/diagrama-administracao.puml` | `96bc0b4a` |
| Diagrama do negócio (fonte PlantUML) | UCD-01 | 0.1 | Rascunho | `casos-de-uso/diagrama-casos-de-uso.puml` | `a8f8b5f6` |
| Fichas resumidas dos casos de uso | UCR-01 | 0.1 | Rascunho | `casos-de-uso/fichas-resumidas.md` | `74942c53` |
| Fluxo de decisão de UC-04 (fonte PlantUML) | Parte de UC-04 | 0.1 | Rascunho | `casos-de-uso/fluxo-solicitar-reserva.puml` | `07e4b4b0` |
| DEC-01 — React no frontend | DEC-01 | 0.1 | Rascunho | `decisoes/DEC-01.md` | `9dd0f8c4` |
| DEC-02 — Docker e PostgreSQL na correção | DEC-02 | 0.1 | Rascunho | `decisoes/DEC-02.md` | `779aab49` |
| DEC-03 — Arquivos do Docker na estrutura do ZIP | DEC-03 | 0.1 | Rascunho | `decisoes/DEC-03.md` | `a4f3693d` |
| DEC-04 — Autenticação e perfis de acesso | DEC-04 | 0.1 | Rascunho | `decisoes/DEC-04.md` | `fcfab148` |
| DEC-05 — Histórico só com mudanças efetivas | DEC-05 | 0.1 | Rascunho | `decisoes/DEC-05.md` | `350498ac` |
| DEC-06 — Reservas de um espaço desativado | DEC-06 | 0.1 | Rascunho | `decisoes/DEC-06.md` | `eb191d97` |
| DEC-07 — Valores das regras de agenda | DEC-07 | 0.1 | Rascunho | `decisoes/DEC-07.md` | `b07b4d8f` |
| DEC-08 — Cobertura-alvo dos testes | DEC-08 | 0.1 | Rascunho | `decisoes/DEC-08.md` | `6097c9fa` |
| DEC-09 — Formato da matrícula | DEC-09 | 0.1 | Rascunho | `decisoes/DEC-09.md` | `92037460` |
| DEC-10 — Nome de espaço único | DEC-10 | 0.1 | Rascunho | `decisoes/DEC-10.md` | `177a8842` |
| DEC-11 — Períodos ocupados por outras pessoas na agenda do dia | DEC-11 | 0.1 | Rascunho | `decisoes/DEC-11.md` | `afc4ac01` |
| DEC-12 — Metas de desempenho | DEC-12 | 0.1 | Rascunho | `decisoes/DEC-12.md` | `8da85bb9` |
| DEC-13 — Mudança de situação em relação ao horário da reserva | DEC-13 | 0.1 | Rascunho | `decisoes/DEC-13.md` | `eb9b26ed` |
| DEC-14 — Alternativas e exceções nos casos de uso | DEC-14 | 0.1 | Rascunho | `decisoes/DEC-14.md` | `7d93edb1` |
| DEC-15 — Critérios de aceite em Dado/Quando/Então | DEC-15 | 0.1 | Rascunho | `decisoes/DEC-15.md` | `dafe499b` |
| DEC-16 — Rastreabilidade até o código | DEC-16 | 0.1 | Rascunho | `decisoes/DEC-16.md` | `c2a38b52` |
| DEC-17 — Convenção de versão dos documentos | DEC-17 | 0.1 | Rascunho | `decisoes/DEC-17.md` | `ca24428b` |
| DEC-18 — Index Card das histórias | DEC-18 | 0.1 | Rascunho | `decisoes/DEC-18.md` | `20cd8280` |
| DEC-19 — Outros diagramas além dos casos de uso | DEC-19 | 0.1 | Rascunho | `decisoes/DEC-19.md` | `26a250ce` |
| DEC-20 — Entrega separada dos documentos de Requisitos | DEC-20 | 0.1 | Rascunho | `decisoes/DEC-20.md` | `7ce451dc` |
| DEC-21 — Capa do modelagem.pdf | DEC-21 | 0.1 | Rascunho | `decisoes/DEC-21.md` | `9534846a` |
| DEC-22 — Modelo do contribuicoes.pdf | DEC-22 | 0.1 | Rascunho | `decisoes/DEC-22.md` | `e3cbd2cb` |
| DEC-23 — Apresentação | DEC-23 | 0.1 | Rascunho | `decisoes/DEC-23.md` | `decc0d59` |
| DEC-24 — A necessidade de ser avisado de mudanças (NS-17) fica fora do 1.0 | DEC-24 | 0.1 | Rascunho | `decisoes/DEC-24.md` | `9eddecfe` |
| DEC-25 — Atendente responsável como papel da especificação; um perfil cobre Atendente e Gestor no sistema mínimo | DEC-25 | 0.1 | Rascunho | `decisoes/DEC-25.md` | `3f4763da` |
| DEC-26 — O usuário autenticado pode trocar a própria senha | DEC-26 | 0.1 | Rascunho | `decisoes/DEC-26.md` | `9c2e4f7a` |
| DEC-27 — O Gestor gerencia usuários pela tela: perfil e situação da conta | DEC-27 | 0.1 | Rascunho | `decisoes/DEC-27.md` | `aea004e2` |
| DEC-28 — O Redis guarda projeções da agenda e das filas; o PostgreSQL segue como fonte da verdade | DEC-28 | 0.1 | Rascunho | `decisoes/DEC-28.md` | `8485094d` |
| DEC-29 — Deploy em nuvem: backend no Render e frontend na Vercel, com PostgreSQL e Redis gerenciados no Render | DEC-29 | 0.1 | Rascunho | `decisoes/DEC-29.md` | `5b1d9438` |
| Decisões (DEC) | IND-02 | 0.1 | Rascunho | `decisoes/README.md` | `38b54bee` |
| Pauta para o professor — Aula 7 (06/11/2026) | PAU-01 | 0.1 | Rascunho | `decisoes/pauta-aula-7.md` | `8a8aa2b4` |
| Conecta Campus: Especificação de Requisitos | RS-GRUPO03 | 0.1 | Rascunho | `entrega/RS_Grupo03_Especificacao.md` | `e0271d77` |
| Evidências do Levantamento de Requisitos | EVD-01 | 0.1 | Rascunho | `entrega/RS_Grupo03_Evidencias.md` | `1f4a63f4` |
| Ensaio cronometrado da apresentação de Requisitos | APR-03 | 0.1 | Rascunho | `entrega/apresentacao/APRESENTACAO_Grupo03_Ensaio.md` | `eb3b7194` |
| Perguntas prováveis da apresentação de Requisitos | APR-02 | 0.1 | Rascunho | `entrega/apresentacao/APRESENTACAO_Grupo03_Perguntas.md` | `cc3cbc45` |
| Roteiro da apresentação de Requisitos (Aula 8) | APR-01 | 0.1 | Rascunho | `entrega/apresentacao/APRESENTACAO_Grupo03_Roteiro.md` | `f0786b47` |
| Glossário do Conecta Campus | GLO-01 | 0.1 | Rascunho | `glossario.md` | `5fbdae71` |
| Histórias de usuário e aceite | HIS-01 | 0.1 | Rascunho | `historias/README.md` | `6fc4ad87` |
| US-01 · Criar minha conta | US-01 | 0.1 | Rascunho | `historias/US-01-criar-minha-conta.md` | `11b23e1d` |
| US-02 · Entrar no sistema | US-02 | 0.1 | Rascunho | `historias/US-02-entrar-no-sistema.md` | `ceea279a` |
| US-03 · Manter e encerrar a sessão | US-03 | 0.1 | Rascunho | `historias/US-03-manter-e-encerrar-a-sessao.md` | `d2de9f4c` |
| US-04 · Consultar os espaços | US-04 | 0.1 | Rascunho | `historias/US-04-consultar-os-espacos.md` | `cef3da4b` |
| US-05 · Cadastrar espaço | US-05 | 0.1 | Rascunho | `historias/US-05-cadastrar-espaco.md` | `80cb3479` |
| US-06 · Editar espaço | US-06 | 0.1 | Rascunho | `historias/US-06-editar-espaco.md` | `6b98e696` |
| US-07 · Desativar e reativar espaço | US-07 | 0.1 | Rascunho | `historias/US-07-desativar-e-reativar-espaco.md` | `2731bcce` |
| US-08 · Solicitar reserva | US-08 | 0.1 | Rascunho | `historias/US-08-solicitar-reserva.md` | `25e54290` |
| US-09 · Ver a agenda do dia antes de pedir | US-09 | 0.1 | Rascunho | `historias/US-09-ver-a-agenda-do-dia.md` | `892778f5` |
| US-10 · Acompanhar minhas reservas | US-10 | 0.1 | Rascunho | `historias/US-10-acompanhar-minhas-reservas.md` | `bc3503d9` |
| US-11 · Acompanhar todas as reservas | US-11 | 0.1 | Rascunho | `historias/US-11-acompanhar-todas-as-reservas.md` | `651d5fe4` |
| US-12 · Ver o detalhe e o histórico de uma reserva | US-12 | 0.1 | Rascunho | `historias/US-12-ver-detalhe-e-historico.md` | `4fe938f1` |
| US-13 · Cancelar uma reserva | US-13 | 0.1 | Rascunho | `historias/US-13-cancelar-uma-reserva.md` | `1f09f2dc` |
| US-14 · Confirmar uma reserva | US-14 | 0.1 | Rascunho | `historias/US-14-confirmar-uma-reserva.md` | `69c63977` |
| US-15 · Recusar uma reserva com motivo | US-15 | 0.1 | Rascunho | `historias/US-15-recusar-uma-reserva.md` | `99480542` |
| US-16 · Concluir uma reserva | US-16 | 0.1 | Rascunho | `historias/US-16-concluir-uma-reserva.md` | `363fde6f` |
| US-17 · Criar o primeiro Gestor | US-17 | 0.1 | Rascunho | `historias/US-17-criar-o-primeiro-gestor.md` | `f5a78288` |
| US-18 · Carregar os dados de exemplo | US-18 | 0.1 | Rascunho | `historias/US-18-carregar-os-dados-de-exemplo.md` | `109aa444` |
| US-19 · Verificar se o sistema está no ar | US-19 | 0.1 | Rascunho | `historias/US-19-verificar-se-o-sistema-esta-no-ar.md` | `39fb499b` |
| US-20 · Cancelar qualquer reserva | US-20 | 0.1 | Rascunho | `historias/US-20-cancelar-qualquer-reserva.md` | `279b4568` |
| US-21 · Trocar a própria senha | US-21 | 0.1 | Rascunho | `historias/US-21-trocar-a-propria-senha.md` | `7adec1f1` |
| US-22 · Gerir usuários | US-22 | 0.1 | Rascunho | `historias/US-22-gerir-usuarios.md` | `876f284f` |
| US-23 · Consultar a fila de pendentes e as contagens | US-23 | 0.1 | Rascunho | `historias/US-23-consultar-a-fila-de-pendentes.md` | `401f65a0` |
| US-24 · Consultar o ranking de espaços mais reservados | US-24 | 0.1 | Rascunho | `historias/US-24-consultar-o-ranking-de-espacos.md` | `431793b1` |
| Levantamento de requisitos | IND-05 | 0.1 | Rascunho | `levantamento/README.md` | `dff48a00` |
| Entrevista ENT-01 — Representante do cliente | ENT-01 | 0.1 | Rascunho | `levantamento/entrevistas/ENT-01-representante-do-cliente.md` | `deb10660` |
| Entrevista ENT-02 — Solicitante (estudante), simulada | ENT-02 | 0.1 | Rascunho | `levantamento/entrevistas/ENT-02-solicitante-estudante-simulada.md` | `8cbb9c5b` |
| Entrevista ENT-03 — Solicitante (servidor), simulada | ENT-03 | 0.1 | Rascunho | `levantamento/entrevistas/ENT-03-solicitante-servidor-simulada.md` | `58427b01` |
| Entrevista ENT-04 — Atendente responsável, simulada | ENT-04 | 0.1 | Rascunho | `levantamento/entrevistas/ENT-04-atendente-responsavel-simulada.md` | `f30087d6` |
| Roteiro de entrevista — Representante do cliente | ROT-01 | 0.1 | Rascunho | `levantamento/entrevistas/ROT-01-representante-do-cliente.md` | `baeda0bd` |
| Roteiro de entrevista — Solicitante | ROT-02 | 0.1 | Rascunho | `levantamento/entrevistas/ROT-02-solicitante.md` | `7e2319e9` |
| Roteiro de entrevista — Atendente responsável | ROT-03 | 0.1 | Rascunho | `levantamento/entrevistas/ROT-03-atendente-responsavel.md` | `b7738640` |
| Modelo de registro de entrevista | MRE-01 | 0.1 | Rascunho | `levantamento/entrevistas/modelo-registro-entrevista.md` | `3b844f47` |
| Guia do entrevistador | GUI-01 | 0.1 | Rascunho | `levantamento/guia-do-entrevistador.md` | `12d17f1a` |
| Questionário — Uso de espaços esportivos do campus | QST-01 | 0.1 | Rascunho | `levantamento/questionario/QST-01-questionario.md` | `463c9381` |
| QST-01 — Resultados (versão de evidência, 1 página) | QST-01 | 0.1 | Rascunho | `levantamento/questionario/QST-01-resultados-evidencia.md` | `8dd0f04d` |
| Resultados do questionário QST-01 (aplicação simulada) | QST-01 | 0.1 | Rascunho | `levantamento/questionario/QST-01-resultados.md` | `4ee7d8f5` |
| QST-01 — Questionário (versão impressa) | QST-01 | 0.1 | Rascunho | `levantamento/questionario/QST-01-versao-impressa.md` | `ff6e60ac` |
| Modelo da síntese do questionário QST-01 | QST-01 | 0.1 | Rascunho | `levantamento/questionario/modelo-sintese-questionario.md` | `fbb15c1b` |
| Plano de aplicação do questionário QST-01 | QST-01 | 0.1 | Rascunho | `levantamento/questionario/plano-de-aplicacao.md` | `9c1c3190` |
| Síntese do levantamento | SIN-01 | 0.1 | Rascunho | `levantamento/sintese-do-levantamento.md` | `4e23b8aa` |
| Síntese do levantamento (evidência, 1 página) | SIN-01 | 0.1 | Rascunho | `levantamento/sintese-evidencia-1pag.md` | `58996748` |
| CR-01 — Mudança de situação em relação ao horário da reserva | CR-01 | 0.1 | Rascunho | `mudancas/CR-01-situacao-e-horario-da-reserva.md` | `375ab186` |
| CR-02 — Tentativas recusadas no histórico da reserva | CR-02 | 0.1 | Rascunho | `mudancas/CR-02-tentativas-recusadas-no-historico.md` | `6fa9fdf9` |
| CR-03 — Horário de funcionamento por espaço e duração sugerida | CR-03 | 0.1 | Rascunho | `mudancas/CR-03-horario-por-espaco.md` | `add131dc` |
| CR-04 — Matrícula só com dígitos | CR-04 | 0.1 | Rascunho | `mudancas/CR-04-matricula-so-digitos.md` | `34cfc0ee` |
| CR-05 — Atendente responsável e Gestor do serviço nos artefatos de ator misto | CR-05 | 0.1 | Rascunho | `mudancas/CR-05-atendente-e-gestor-nos-artefatos-mistos.md` | `e136ead4` |
| CR-06 — Trocar a própria senha | CR-06 | 0.1 | Rascunho | `mudancas/CR-06-trocar-a-propria-senha.md` | `04837bb4` |
| CR-07 — Gestão de usuários pelo Gestor | CR-07 | 0.1 | Rascunho | `mudancas/CR-07-gestao-de-usuarios.md` | `851c9b66` |
| CR-08 — Login como tela inicial (sem a tela de Início) | CR-08 | 0.1 | Rascunho | `mudancas/CR-08-login-como-tela-inicial.md` | `7d3aa101` |
| CR-09 — Gestor consulta a fila de pendentes e as contagens por situação | CR-09 | 0.1 | Rascunho | `mudancas/CR-09-fila-de-pendentes-e-contagens.md` | `1531e7b8` |
| CR-10 — Gestor consulta o ranking de espaços mais reservados | CR-10 | 0.1 | Rascunho | `mudancas/CR-10-ranking-de-espacos.md` | `1fc6e381` |
| Pedidos de mudança | IND-03 | 0.1 | Rascunho | `mudancas/README.md` | `7b3470d9` |
| Modelo de pedido de mudança (CR) | MCR-01 | 0.1 | Rascunho | `mudancas/modelo-cr.md` | `a4aa7557` |
| Rastreabilidade | RAS-01 | 0.1 | Rascunho | `rastreabilidade/README.md` | `a890ae11` |
| Cobertura da rastreabilidade | Parte da RAS-01 | 0.1 | Rascunho | `rastreabilidade/cobertura.md` | `2ef2ade8` |
| Mapa de impacto por decisão (DEC) | Parte da RAS-01 | 0.1 | Rascunho | `rastreabilidade/impacto-por-dec.md` | `23864d91` |
| Matriz de rastreabilidade (planilha, gerada) | Parte da RAS-01 | 0.1 | Rascunho | `rastreabilidade/matriz.csv` | `42cc288b` |
| Matriz de rastreabilidade (NS → RF → UC → US → CA/TA → endpoint ou tela → código) | Parte da RAS-01 | 0.1 | Rascunho | `rastreabilidade/matriz.md` | `e0936c2c` |
| Rastreabilidade das regras de negócio (RN → RF → UC → US → CA) | Parte da RAS-01 | 0.1 | Rascunho | `rastreabilidade/regras-de-negocio.md` | `bea28abe` |
| Rastreabilidade dos RNF (RNF → NS, RF ou DEC → forma de verificação → evidência) | Parte da RAS-01 | 0.1 | Rascunho | `rastreabilidade/rnf.md` | `508cbd98` |
| Rastreabilidade no sentido inverso (rota ou tela → RF → NS) | Parte da RAS-01 | 0.1 | Rascunho | `rastreabilidade/sentido-inverso.md` | `9362ebc0` |
| Requisitos funcionais e não funcionais | Parte da SRS-01 | 0.1 | Rascunho | `requisitos/README.md` | `9675686f` |
| Regras de negócio — Conecta Campus | RNG-01 | 0.1 | Rascunho | `requisitos/regras-de-negocio.md` | `bfcc62aa` |
| Requisitos funcionais — Regras de agenda e agenda do dia | Parte da SRS-01 | 0.1 | Rascunho | `requisitos/rf-agenda.md` | `561b4477` |
| Requisitos funcionais — Contas e acesso | Parte da SRS-01 | 0.1 | Rascunho | `requisitos/rf-contas.md` | `7192fe08` |
| Requisitos funcionais — Espaços | Parte da SRS-01 | 0.1 | Rascunho | `requisitos/rf-espacos.md` | `ed4f08af` |
| Requisitos funcionais — Mensagens e operação | Parte da SRS-01 | 0.1 | Rascunho | `requisitos/rf-gerais.md` | `b139d53a` |
| Requisitos funcionais — Reservas | Parte da SRS-01 | 0.1 | Rascunho | `requisitos/rf-reservas.md` | `7ab7756d` |
| Requisitos não funcionais (FURPS) e restrições | Parte da SRS-01 | 0.1 | Rascunho | `requisitos/rnf.md` | `96190b80` |
| Especificação de Requisitos de Software (SRS) — Conecta Campus | SRS-01 | 0.1 | Rascunho | `requisitos/srs.md` | `6b39698d` |
| Verificação de responsividade e acessibilidade (RNF-U02 a RNF-U05) | VER-01 | 0.1 | Rascunho | `verificacoes/FE-08-usabilidade.md` | `12498484` |
| Documento de Visão — Conecta Campus | VIS-01 | 0.1 | Rascunho | `visao.md` | `9bfbc450` |
<!-- manifesto:fim -->

## 3. Decisões que ainda faltam

Pelo CS-07, cada DEC abaixo precisa estar **decidida** ou **aceita como premissa** antes da aprovação. Perguntas, opções e impacto: [pauta da Aula 7](../decisoes/pauta-aula-7.md).

<!-- decisoes:inicio -->
| DEC | Título | Estado | Prazo | CAs afetados | Na pauta |
|---|---|---|---|---|---|
| [DEC-28](../decisoes/DEC-28.md) | O Redis guarda projeções da agenda e das filas; o PostgreSQL segue como fonte da verdade | Adotada provisoriamente | Adotada em 24/11/2026; confirmação do grupo pendente. | [0](../rastreabilidade/impacto-por-dec.md#dec-28) | [pauta](../decisoes/pauta-aula-7.md#dec-28) |
| [DEC-29](../decisoes/DEC-29.md) | Deploy em nuvem: backend no Render e frontend na Vercel, com PostgreSQL e Redis gerenciados no Render | Adotada provisoriamente | Adotada em 01/12/2026; confirmação do grupo pendente. | [0](../rastreabilidade/impacto-por-dec.md#dec-29) | [pauta](../decisoes/pauta-aula-7.md#dec-29) |
<!-- decisoes:fim -->

Nenhuma DEC aberta: as DEC-05 a DEC-13 foram decididas na Aula 7 (06/11/2026), e os pontos a confirmar respondidos e as respostas sobre entrega e apresentação viraram as DEC-14 a DEC-23 ([resultado](../decisoes/pauta-aula-7.md#resultado)). As respostas que mudam o comportamento viraram os [CR-01 a CR-04](../mudancas/README.md#índice), aprovados e aguardando implementação. Segue aberto só o ponto 4 do `CLAUDE.md` (composição do grupo nas duas disciplinas), que não foi perguntado ([índice das decisões](../decisoes/README.md#pontos-a-confirmar-ainda-abertos)).

## 4. Lacunas aceitas

Lacunas da [SRS](../requisitos/srs.md#lacunas) com proposta "aceitar" (no todo ou em parte), que a baseline registra e com as quais convive. As de proposta "DEC" estão na seção 3.

<!-- lacunas:inicio -->
| Lacuna | Tipo | Afeta |
|---|---|---|
| [L-04](../requisitos/srs.md#l-04) | RNF ausente | RF-36; RNF-F03; RNF-F13 |
| [L-07](../requisitos/srs.md#l-07) | RF/RNF sem teste | RNF-R01; RF-11.4 |
| [L-08](../requisitos/srs.md#l-08) | RF sem teste | RF-40; US-19 · CA-02 (TA-188, roteiro manual, REQ-05) |
| [L-09](../requisitos/srs.md#l-09) | RNF sem verificação automática | RNF-U03 (em parte), RNF-S01, RNF-S06 |
| [L-10](../requisitos/srs.md#l-10) | Comportamento sem NS | RNF-F11; RF-37, RF-42, RF-43; RF-11, RF-12; Visão |
| [L-12](../requisitos/srs.md#l-12) | RF × comportamento | RF-11, RF-11.1; UC-04 |
| [L-13](../requisitos/srs.md#l-13) | RF incompleto | RF-17, RF-19, RF-26; UC-10 |
| [L-14](../requisitos/srs.md#l-14) | Comportamento sem RF | RF-33, RF-33.1; UC-02 |
| [L-15](../requisitos/srs.md#l-15) | CA sem TA automatizado | RF-32; UC-01 A1.1; US-01 |
| [L-16](../requisitos/srs.md#l-16) | CA sem TA automatizado | RF-37; UC-20 E2.1; US-17 |
| [L-17](../requisitos/srs.md#l-17) | Comportamento sem RF | Telas; NS-13 |
<!-- lacunas:fim -->

## 5. Checklist de aprovação

Preenchido por pessoas; nada aqui é marcado por um script. Itens do A4·s28 ("antes de chamar de versão oficial").

| # | Item | Feito? | Quem • Data • Evidência |
|---|---|---|---|
| 1 | Revisão por pares de cada documento feita (checklists da [Visão](../visao.md#5-checklist-de-revisão-por-pares) e da [SRS](../requisitos/srs.md#10-checklist-de-revisão-por-pares)), e cada documento passou para **0.2 • Em revisão** com a linha no histórico. | | |
| 2 | Cada DEC da seção 3 **decidida** ou **aceita como premissa** (CS-07), com o estado e a data na DEC; respostas diferentes da opção adotada passaram por [CR](../mudancas/modelo-cr.md). | Em parte: decididas; os CR-01 a CR-04 estão aplicados na especificação (REQ-13), com o código implementado nas tarefas RES-11, RES-12 e ESP-07 e pendente na AUT-12 | Max Zimmermann dos Reis • 06/11/2026 • DEC-05 a DEC-13 decididas na Aula 7 ([resultado](../decisoes/pauta-aula-7.md#resultado)); CR-01 a CR-04 aprovados, aguardando só a AUT-12 |
| 3 | As lacunas da seção 4 revistas e aceitas pelo aprovador; as verificações manuais da [L-09](../requisitos/srs.md#l-09) e os TA manuais (TA-04, TA-185, TA-192) executados no ensaio e registrados. | | |
| 4 | Verificações passando: `python scripts/verificar_requisitos.py`, `python scripts/verificar_casos_de_uso.py`, `python scripts/verificar_historias.py` e `python scripts/gerar_rastreabilidade.py --verificar`. | | |
| 5 | Documentos em **1.0 • Aprovado**, manifesto gerado de novo (`--manifesto`) e conferido. | | |
| 6 | Aprovação registrada: quem aprovou (aprovador da fonte oficial), quando e a referência (seção 6). | | |

## 6. Aprovação e local de consulta

| Campo | Conteúdo |
|---|---|
| **Aprovado por** | a preencher |
| **Data** | a preencher |
| **Referência da aprovação** | a preencher (ex.: ata, mensagem registrada ou PR aprovado) |
| **Referência Git** | a preencher no merge (hash do commit de merge na `main` e tag, se houver) |
| **Local de consulta** | Este diretório da fonte oficial no repositório e, na entrega, a cópia que for no ZIP (DOC-07); os PDFs gerados daqui servem só para consulta e mostram a versão e a origem. |

Quando uma baseline aprovada for substituída, esta fica preservada e marcada como **Substituída**, com o link para a nova (A4·s26).
