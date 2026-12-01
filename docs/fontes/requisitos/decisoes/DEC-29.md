# DEC-29 — Deploy em nuvem: backend no Render e frontend na Vercel, com PostgreSQL e Redis gerenciados no Render

| Identificação | Responsabilidade |
|---|---|
| **DEC-29 • 0.1 • Rascunho** | Autor: Max Zimmermann dos Reis • Revisor: Matheus Cezar Santos • Aprovador: Eduardo Almeida da Cunha |

| Campo | Conteúdo |
|---|---|
| **Estado da decisão** | Adotada provisoriamente em 01/12/2026, na tarefa INF-10. Decisão do Max Zimmermann dos Reis; o grupo ainda não confirmou. É um extra de infraestrutura, fora das seis funcionalidades mínimas. A especificação entregue em 13/11/2026 e o projeto entregue em 20/11/2026 não são alterados. |
| **Pergunta** | Onde publicar o sistema para uma demonstração na internet, sem mudar o caminho da avaliação (`docker compose up` local) e sem perder a restrição de exclusão do PostgreSQL contra reservas sobrepostas? |
| **Resposta do professor** | Não perguntada. |
| **Decisão** | **a) Backend no Render**, serviço web Docker com o mesmo `Dockerfile.prod` da INF-08 (gunicorn e WhiteNoise, sem nginx), descrito no Blueprint `render.yaml` da raiz (fora do ZIP). **b) PostgreSQL 16 e Redis gerenciados no próprio Render** (Render Postgres e Render Key Value), na mesma região e acessíveis só pela rede interna. **c) Frontend na Vercel**, build do Vite com `VITE_API_URL` absoluta apontando para a API no Render, e `vercel.json` com o rewrite da SPA. **d) Tudo por variável de ambiente**, com o comportamento local como padrão: o código só ganhou a porta por `PORT` (`servir.sh`), o start da nuvem (`iniciar_em_nuvem.sh`: migrate, Gestor inicial e servidor) e o comando idempotente `garantir_gestor_inicial`. Regras de negócio e o tratamento do 401 no frontend não mudam. **e) Duas origens:** com o token em `localStorage` e o cabeçalho `Authorization`, basta o CORS (`CORS_ALLOWED_ORIGINS` com o domínio da Vercel); não há cookie entre domínios. |
| **Motivo** | O Render roda o contêiner que a INF-08 já verifica e oferece PostgreSQL 16 de verdade, com `btree_gist` e a restrição de exclusão; a Vercel serve a SPA estática com CDN e sem servidor a manter. |
| **Achados** | A chave gerada pelo `generateValue` do Render tem 44 caracteres, abaixo dos 50 que o modo de produção exige: a `DJANGO_SECRET_KEY` é informada à mão. O plano gratuito do Render não tem pre-deploy nem terminal, por isso a migração e o primeiro Gestor rodam no start, de forma idempotente. |
| **Alternativas** | **i) TiDB Cloud:** descartado, porque é compatível com MySQL e não tem restrição de exclusão; o sistema depende de `reservas_reserva_sem_sobreposicao_no_espaco`. Migrar para MySQL está fora de questão. **j) VPS com o `docker-compose.prod.yml`** (INF-09): exige manter servidor, TLS e backup. **k) Ambiente Python nativo do Render:** descartado, porque duplicaria o build que o `Dockerfile.prod` já faz e verifica. |
| **Responsável** | Max Zimmermann dos Reis (grupo). |
| **Prazo** | Adotada em 01/12/2026; confirmação do grupo pendente. |
| **Artefatos afetados** | `render.yaml`, `src/frontend/vercel.json`, `src/backend/servir.sh`, `src/backend/iniciar_em_nuvem.sh`, `src/backend/Dockerfile.prod`, `contas/gestor_inicial.py`, o comando `garantir_gestor_inicial`, `src/.env.prod.example`, os READMEs de `src/`, `src/backend/contas/` e `src/frontend/`, o runbook `docs/fontes/infra/deploy-render-vercel.md` e `CLAUDE.md`. Nenhum RF, UC, US ou CA muda. · **REQ-06:** nenhuma história nem critério de aceite depende desta DEC: 0 critérios de aceite e 0 testes de aceite ([mapa de impacto](../rastreabilidade/impacto-por-dec.md#dec-29)). |
| **Origem** | Tarefa INF-10 do backlog. |
| **Observações** | Esta DEC não altera a [DEC-02](DEC-02.md) nem a [DEC-03](DEC-03.md): a avaliação continua local, com Docker, e o ZIP continua com `README.md`, `src/` e `docs/`. Limitações do plano gratuito no runbook. |

## Histórico

| Versão | Data | Autor | Alteração |
|---|---|---|---|
| 0.1 | 01/12/2026 | Max Zimmermann dos Reis | Criação e adoção provisória, na tarefa INF-10. |
