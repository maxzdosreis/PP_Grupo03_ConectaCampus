# Deploy em nuvem: backend no Render, frontend na Vercel

INF-10 • 0.1 • Rascunho. Autor: Max Zimmermann dos Reis. Revisor: Matheus Cezar Santos. Aprovador: Eduardo Almeida da Cunha.
Decisão: [DEC-29](../requisitos/decisoes/DEC-29.md). Este documento é o passo a passo para quem publica; **a avaliação continua local** (`docker compose up`), e nada aqui a altera. Fica fora do ZIP.

Nada abaixo é um valor real. `<servico>` é o subdomínio que o Render der ao serviço web (ex.: `conecta-campus-api`), e `<projeto>` é o da Vercel. Nenhuma senha, chave ou URL com credencial vai para o repositório.

## O que já está pronto no repositório

| Arquivo | Para quê |
|---|---|
| `render.yaml` (raiz) | Blueprint: Postgres 16 (`conecta-campus-db`), Key Value (`conecta-campus-redis`) e o serviço web Docker (`conecta-campus-api`), na região Virginia, plano free. Variáveis sensíveis com `sync: false`. |
| `src/backend/Dockerfile.prod` | O mesmo da INF-08; o `CMD` agora é `./servir.sh`. |
| `src/backend/servir.sh` | gunicorn em `0.0.0.0:${PORT:-8000}` (o Render injeta `PORT`; o compose de produção continua na 8000). |
| `src/backend/iniciar_em_nuvem.sh` | Start do Render: `migrate --noinput`, `garantir_gestor_inicial` e `servir.sh`. |
| comando `garantir_gestor_inicial` (`contas`) | Cria o primeiro Gestor a partir de `GESTOR_INICIAL_NOME`, `_MATRICULA`, `_EMAIL` e `_SENHA`, com as regras do cadastro e a política de senha. Sem as variáveis, ou com o e-mail já cadastrado, não faz nada. Nunca imprime a senha. |
| `src/frontend/vercel.json` | Build do Vite, rewrite da SPA para `index.html`, cabeçalhos iguais aos do `nginx.conf` e cache imutável em `/assets/`. |

## Pré-requisitos

- Contas no Render e na Vercel ligadas ao GitHub, com acesso ao repositório.
- A branch com estes arquivos integrada à `main` (os dois painéis publicam a partir dela).
- Python no seu computador, só para gerar a chave.

## Passo 1 — Backend, banco e Redis no Render

1. Gere a chave (no seu computador; não cole em nenhum arquivo):

   ```powershell
   python -c "import secrets; print(secrets.token_urlsafe(64))"
   ```

   Não use o "Generate" do painel: ele cria 44 caracteres, e o modo de produção exige pelo menos 50.
2. No Render: **New → Blueprint**, escolha o repositório e a branch `main`. O Render lê o `render.yaml` e mostra os três recursos.
3. Preencha as variáveis `sync: false`:

   | Variável | Valor |
   |---|---|
   | `DJANGO_SECRET_KEY` | a chave do item 1 |
   | `DJANGO_ALLOWED_HOSTS` | `<servico>.onrender.com` (sem `https://` e sem porta). Se o nome `conecta-campus-api` já estiver em uso, o Render acrescenta um sufixo: use o host que ele mostrar. |
   | `DJANGO_CSRF_TRUSTED_ORIGINS` | `https://<servico>.onrender.com` |
   | `CORS_ALLOWED_ORIGINS` | deixe vazio por enquanto (passo 3) |
   | `GESTOR_INICIAL_NOME` | um nome fictício, ex.: `Gestora da Demonstração` |
   | `GESTOR_INICIAL_MATRICULA` | só dígitos, ex.: `9000001` |
   | `GESTOR_INICIAL_EMAIL` | um e-mail seu ou fictício, ex.: `gestora@exemplo.com` |
   | `GESTOR_INICIAL_SENHA` | uma senha forte (8 ou mais caracteres, não comum, não parecida com nome, e-mail ou matrícula) |

4. **Apply**. O Render cria o banco e o Key Value, faz o build do `Dockerfile.prod` e sobe o serviço.
5. Confira o log do serviço web, nesta ordem:
   - `Applying reservas.0001_initial... OK` (a migration cria a extensão `btree_gist`; erro de permissão aqui é bloqueio, veja "Problemas");
   - `Gestor inicial criado.`;
   - `Listening at: http://0.0.0.0:<PORT>` do gunicorn;
   - o health check ficando verde.
6. Teste:

   ```powershell
   curl.exe https://<servico>.onrender.com/api/health/
   ```

   Esperado: 200. Depois abra `https://<servico>.onrender.com/admin/` e entre com o Gestor inicial (o CSS do admin carregado prova o WhiteNoise).
7. **Apague as quatro `GESTOR_INICIAL_*` juntas** no painel (Environment) e salve, para a senha não ficar guardada lá. Apagar só a senha faz o próximo start falhar de propósito ("defina também GESTOR_INICIAL_SENHA"); sem nenhuma das quatro, o comando só diz "nada a fazer".

## Passo 2 — Frontend na Vercel

1. **Add New → Project**, importe o repositório.
2. Configure:
   - **Root Directory:** `src/frontend` (é onde fica o `vercel.json`).
   - **Framework Preset:** Vite (o `vercel.json` já define build `npm run build`, saída `dist` e instalação `npm ci`).
   - **Node.js Version** (Settings → General): 24.x, a mesma do `Dockerfile`.
   - **Environment Variables**, ambiente Production: `VITE_API_URL` = `https://<servico>.onrender.com/api` (com `/api`, sem barra no final). O Vite grava o valor no build: mudar exige redeploy.
3. **Deploy**. Anote o domínio de produção, `https://<projeto>.vercel.app`.

## Passo 3 — Ligar os dois (CORS)

No Render, Environment do `conecta-campus-api`: `CORS_ALLOWED_ORIGINS` = `https://<projeto>.vercel.app` (sem barra no final; várias origens separadas por vírgula). Salve: o Render reinicia o serviço.

O token fica no `localStorage` e vai no cabeçalho `Authorization`, então não há cookie entre domínios nem CSRF na API: só o CORS precisa conhecer a Vercel.

## Passo 4 — Roteiro de fumaça (no navegador, em `https://<projeto>.vercel.app`)

1. Entrar com o Gestor inicial.
2. Cadastrar um espaço; cadastrar um solicitante em `/cadastro` (dados fictícios).
3. Como solicitante, pedir uma reserva; pedir outra no mesmo horário → **409** "Este espaço já tem uma reserva...".
4. Como solicitante, tentar confirmar a própria reserva pela API → **403** (ou ver que o botão não aparece).
5. Abrir direto uma rota profunda, ex.: `https://<projeto>.vercel.app/reservas/1`, e recarregar → a tela abre (prova o rewrite da SPA).
6. Esperar o access vencer ou recarregar depois de 30 min → a renovação acontece sem pedir login.

## Passo 5 — Conferir o `DJANGO_NUM_PROXIES` (limite por IP)

O `render.yaml` usa `DJANGO_NUM_PROXIES=1` (um proxy do Render à frente do gunicorn). O DRF pega o IP na posição `NUM_PROXIES` contando da direita do `X-Forwarded-For`. Confira uma vez:

1. No Render, crie por alguns minutos a variável `GUNICORN_CMD_ARGS` = `--access-logformat '%(h)s %({x-forwarded-for}i)s "%(r)s" %(s)s'` (o gunicorn a lê sozinho; nenhum código muda).
2. Faça um login pelo navegador e veja a linha no log. Em que posição, contando da direita, está o seu IP público? Essa posição é o valor certo de `DJANGO_NUM_PROXIES`.
3. Prova de que forjar o cabeçalho não escapa do limite (21 tentativas com `X-Forwarded-For` diferente; a 21ª tem de dar **429**). Use um e-mail que não exista, para não travar ninguém:

   ```powershell
   1..21 | ForEach-Object { curl.exe -s -o NUL -w "%{http_code} " -H "Content-Type: application/json" -H "X-Forwarded-For: 203.0.113.$_" -d '{\"email\":\"ninguem@exemplo.com\",\"senha\":\"x\"}' https://<servico>.onrender.com/api/auth/login/ }
   ```

   As 5 primeiras dão 401, e a partir da 6ª vem 429 (limite por e-mail). Para testar só o limite por IP, troque o e-mail a cada tentativa (`ninguem$_@exemplo.com`): a 21ª tem de dar 429. Se todas passarem, o valor está alto demais (o cliente consegue escolher o próprio IP).
4. Apague `GUNICORN_CMD_ARGS` (o log com IP só serve para esta conferência).

## Problemas e o que fazer

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Health check falha e o log mostra `DisallowedHost` | O host do pedido não está em `DJANGO_ALLOWED_HOSTS` | Confira o host exato que o Render deu ao serviço. Se o host do health check for outro, acrescente-o à lista (separado por vírgula) e anote aqui qual foi. |
| `ImproperlyConfigured: DJANGO_SECRET_KEY precisa ter pelo menos 50...` | Chave curta ou gerada pelo painel | Gere de novo com o comando do passo 1. |
| `CommandError: Gestor inicial: defina também ...` | Só parte das `GESTOR_INICIAL_*` está definida | Defina as quatro ou apague as quatro. |
| `CommandError: Gestor inicial inválido: ...` | Senha fraca ou matrícula fora do formato | A mensagem é a mesma do cadastro; ajuste o valor. |
| `permission denied to create extension "btree_gist"` | Usuário do banco sem permissão de extensão | Não esperado no Render Postgres 16 (a extensão é confiável). Se acontecer, crie-a pelo `psql` do painel do banco com `CREATE EXTENSION IF NOT EXISTS btree_gist;` e faça um redeploy. |
| Tela mostra "Não foi possível conectar ao servidor" e o console fala em CORS | `CORS_ALLOWED_ORIGINS` sem o domínio da Vercel | Passo 3. Domínios de preview da Vercel (`*-git-*.vercel.app`) não estão liberados, de propósito. |
| Tela mostra "O endereço da API não foi configurado" | `VITE_API_URL` ausente no build | Defina no ambiente Production da Vercel e faça redeploy. |
| Login dá 503 `SERVICO_INDISPONIVEL` | Key Value fora do ar | O limite de tentativas falha fechado (AUT-08). Confira o Key Value no painel. |
| Primeira requisição demora perto de 1 minuto | Plano free dorme depois de 15 min sem uso | Abra o `/api/health/` antes de demonstrar. |

## Limitações conhecidas (plano free)

- O serviço web dorme depois de 15 minutos sem requisições; a primeira resposta depois disso é lenta.
- O Postgres free **expira 30 dias depois de criado** (o Render avisa antes). Para uma demonstração maior, troque o plano do banco no painel e no `render.yaml`.
- O Key Value do Render é Valkey 8, compatível com o Redis (os scripts Lua e o `EVALSHA` do limite de tentativas funcionam). Sem persistência, como no local: reiniciar zera os contadores; as projeções se refazem pelas leituras ou pelo `reconstruir_agenda_redis`, que no plano free só roda pelo start (sem terminal).
- A migração roda a cada start, porque o plano free não tem pre-deploy. Com mais de uma instância, troque para `preDeployCommand: python manage.py migrate --noinput` (planos pagos) e tire o `migrate` do `iniciar_em_nuvem.sh`.
- Não há dados de exemplo na nuvem: `carregar_dados_exemplo` recusa rodar com `DJANGO_DEBUG=False`, de propósito (senhas conhecidas).
- O access token não é revogado ao sair (vale até 30 min), como no local.

## Histórico

| Versão | Data | Autor | Alteração |
|---|---|---|---|
| 0.1 | 01/12/2026 | Max Zimmermann dos Reis | Criação, na tarefa INF-10. Ainda não executado: os resultados do primeiro deploy entram aqui. |
