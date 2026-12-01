# Frontend — interface do Conecta Campus

Aplicação React 19.3 + TypeScript 6.0, com Vite 8.3 e React Router 8.4, rodando no serviço `frontend` do Docker Compose (Node 24) em http://localhost:5173. Testes com Vitest 5, Testing Library 16 e jsdom 30 (só desenvolvimento); lint com ESLint 10. Fala com a API pelo endereço de `VITE_API_URL`, que o Compose monta a partir de `BACKEND_PORT_HOST` ([variáveis derivadas](../README.md#derivadas-pelo-compose-a-partir-das-portas)). Não tem regra de negócio: mostra o que a API devolve e envia o que a pessoa digitou.

## Pastas de `src/`

| Pasta ou arquivo | Papel |
|---|---|
| `main.tsx`, `App.tsx`, `RotasDaAplicacao.tsx` | Entrada (`MensagensProvider` > `BrowserRouter` > `SessaoProvider`) e, em `RotasDaAplicacao.tsx`, a tabela de rotas (separada para os testes de acessibilidade renderizarem as rotas de verdade). |
| `navegacao.ts` | Itens do menu (com `exigeLogin`) e os caminhos das telas, montados num lugar só (`caminhoParaReservar`, `caminhoDaReserva`, `proximoSeguro` etc.). |
| `formatacao.ts` | Datas e horários para exibição, por texto, sem `new Date("AAAA-MM-DD")` (que leria a data em UTC e poderia mostrar o dia anterior no Brasil). |
| `api/` | Cliente HTTP (`cliente.ts`), sessão (`sessao.ts`) e uma função por endpoint (`autenticacao.ts`, `espacos.ts`, `reservas.ts`), com os tipos das respostas; `erros.ts` extrai a mensagem e os erros de cada campo. |
| `pages/` | Uma página por rota (`PaginaEntrar`, `PaginaCadastro`, `PaginaMinhaConta`, `PaginaEspacos`, `PaginaReservas`, `PaginaNovaReserva`, `PaginaReserva`, `PaginaUsuarios`). |
| `components/` | Componentes por assunto: `layout/` (cabeçalho, menu, área do usuário), `sessao/` (provider, rota protegida, formulários de entrar e de cadastro), `mensagens/` (toasts e `Aviso`), `estados/` (carregando, vazio, falha), `formulario/` (`Campo`), `botao/` (botões e ícones), `dialogo/`, `etiqueta/`, `espacos/` e `reservas/`. Estilos em `<Componente>.module.css`; testes em `*.test.ts(x)` ao lado. |
| `hooks/` | `useConsulta` (carregar com carregando, sucesso e erro), `useEnvio` (enviar formulário e separar erros de campo e gerais), foco depois de erro ou recarga, `useSessao`, `useMensagens`, `useTituloDaPagina`, `useValorAtrasado`. |
| `testes/`, `configuracaoDosTestes.ts` | Só para os testes: renderizar com sessão controlada, usuários de teste, limpeza e o polyfill do `<dialog>` no jsdom. |
| `index.css` | Tokens de cor (contraste AA), espaçamentos, fontes, foco visível e movimento reduzido. |

## Rotas e telas

| Rota | Tela | Quem acessa |
|---|---|---|
| `/entrar` | Entrar (a tela inicial do sistema) | qualquer pessoa (com sessão, vai direto para o destino) |
| `/cadastro` | Criar conta | qualquer pessoa |
| `/conta` | Minha conta: trocar a própria senha | logado |
| `/espacos` | Espaços | logado; formulário e ações de gestão só para o Gestor |
| `/reservas` | Reservas ("Minhas reservas" para o Solicitante) | logado |
| `/reservas/nova` | Nova reserva | logado |
| `/reservas/:reservaId` | Detalhe da reserva | logado (Solicitante: só as próprias) |
| `/usuarios` | Usuários: listar, buscar e filtrar; promover, rebaixar, desativar e reativar contas | só o Gestor (outros perfis voltam para as reservas) |
| `/` e qualquer outra | Sem tela: sem sessão leva a `/entrar`; com sessão, a `/reservas` (CR-08) | qualquer pessoa |

As rotas que exigem login ficam dentro de `RotaProtegida`; `/usuarios` fica ainda dentro de `RotaDeGestor`, que leva quem não é Gestor para `/reservas` (conveniência: a API responde 403). Sem sessão, a regra é a de `RotaProtegida`: sem sessão, a pessoa vai para `/entrar?proximo=<tela pedida>` e volta para ela depois do login. O `proximo` só é aceito se for um caminho do próprio site.

- Aplicação (frontend): http://localhost:5173 — sem sessão, abre direto a tela de entrar (com o link "Cadastre-se"); com sessão, as reservas. A situação da API fica em http://localhost:8000/api/health/.
- Entrar: http://localhost:5173/entrar (ou "Entrar" no cabeçalho) — com o e-mail e a senha de um dos [usuários de exemplo](../../README.md#dados-de-exemplo). Espaços e reservas exigem login: quem abre uma dessas telas sem login vai para a tela de entrar e volta para ela depois. O login continua valendo ao recarregar a página e em abas novas, e o token é renovado sozinho enquanto o refresh for válido (1 dia desde o login). O cabeçalho mostra "Minha conta" e o botão "Sair", na mesma linha do menu, que encerra a sessão também na API: depois de sair, aquele login não renova mais.
- Criar conta: http://localhost:5173/cadastro (ou "Cadastre-se" no cabeçalho) — cadastrar um solicitante com nome, matrícula, e-mail e senha; a conta já entra sozinha e abre a tela de nova reserva.
- Minha conta: http://localhost:5173/conta (ou "Minha conta" no cabeçalho, com sessão) — senha atual, nova senha e confirmação; a confirmação é só do navegador, e a API confere a senha atual (400 `SENHA_ATUAL_INCORRETA`, que não encerra a sessão), a política de senha e o limite de tentativas. No sucesso, os campos são limpos e a pessoa continua logada; as outras sessões da conta deixam de renovar (o `refresh` da sessão atual vai em `refresh_atual`).
- Tela de usuários (só Gestor): http://localhost:5173/usuarios (ou o item "Usuários" do menu, que só o Gestor vê) — tabela paginada com busca (nome, e-mail ou matrícula, aplicada depois de a pessoa parar de digitar), filtros de perfil e situação e as ações "Promover a Gestor" ou "Rebaixar a Solicitante" e "Desativar" ou "Reativar" em cada linha, todas com confirmação num diálogo. Os filtros e a página ficam no endereço (`busca`, `perfil`, `ativo`, `pagina`). Na linha do próprio Gestor, rebaixar e desativar ficam desabilitados, com a explicação em texto (a regra de verdade é do backend: 403). Os erros de regra (último Gestor ativo, a própria conta) aparecem no diálogo e **não** encerram a sessão, porque o cliente só renova ou encerra a sessão no 401 `NAO_AUTENTICADO`.
- Tela de espaços: http://localhost:5173/espacos (ou o item "Espaços" do menu) — listar os espaços (com a coluna "Funcionamento": o horário de cada um, com a meia-noite por extenso), com filtro por tipo e "Somente ativos"; o formulário de cadastro aparece só para o Gestor. Os filtros ficam no endereço da página, então recarregar mantém o filtro. Para o Gestor, cada linha também tem "Editar" (diálogo com os campos preenchidos, que envia só o que mudou) e "Desativar" ou "Reativar" (diálogo de confirmação; desativar avisa que novas reservas ficam bloqueadas e as existentes continuam valendo). O cadastro e a edição trazem a abertura e o fechamento (padrão 07:00 e 00:00, que o formulário explica como meia-noite). O Solicitante vê o aviso "Somente o gestor cadastra espaços." e só o link "Reservar".
- Tela de nova reserva: http://localhost:5173/reservas/nova (ou o item "Nova reserva" do menu, ou o link "Reservar" de um espaço ativo na tela de espaços, que já traz o espaço selecionado) — mostra quem está solicitando (nome e matrícula), solicitar uma reserva e ver o resumo com a situação "Solicitada". Depois de escolher o espaço, o texto "Este espaço funciona das 07:00 às meia-noite." mostra o horário dele; acima da data, uma dica com as regras de agenda vindas da API (duração sugerida, mínima e máxima e a data limite); ao informar o início, o término vem sugerido (início mais a duração sugerida, no máximo o fechamento do espaço, com um aviso) e pode ser trocado; depois de escolher espaço e data, a **agenda do dia** mostra os horários ocupados (só horário e situação, sem dizer de quem) e as janelas livres, dentro do horário do espaço, cada uma com "Usar este horário", que preenche início e término. A agenda é só ajuda: quem decide é a API ao enviar, e depois de um conflito ela é recarregada.
- Tela de consulta de reservas: http://localhost:5173/reservas (ou o item "Reservas" do menu, ou o link "Ver minhas reservas" do resumo de uma reserva solicitada) — listar as reservas com filtros por espaço, situação, data, solicitante (nome ou matrícula) e "Somente minhas reservas", que se combinam. O Gestor vê todas. O Solicitante vê só as próprias, e para ele a tela (e o item do menu) se chama "Minhas reservas", sem os filtros de solicitante e "Somente minhas reservas", que não mudariam nada. Os filtros ficam no endereço da página; por exemplo, dois critérios combinados: http://localhost:5173/reservas?espaco=1&situacao=SOLICITADA. A lista vem em páginas de 20: embaixo da tabela, "Anterior", "Página X de Y · N reservas" e "Próxima" (só quando há mais de uma página). A página também fica no endereço (http://localhost:5173/reservas?situacao=SOLICITADA&pagina=2), então recarregar ou voltar do detalhe de uma reserva mantém a página; trocar ou limpar um filtro volta à primeira.
- Detalhe de uma reserva: clicar no ícone do olho ("ver detalhes") de uma linha da lista (ou em "Ver reserva", no resumo de uma reserva recém-solicitada) abre http://localhost:5173/reservas/ID — os dados da reserva, os mesmos botões de ação da lista e a **linha do tempo do histórico**: a criação e cada mudança de situação, com data e hora, quem fez e o motivo; a tentativa recusada de mudar a situação aparece com o ícone ⚠ e o texto "Tentativa recusada: <quem> tentou <situação>. Motivo: <o que a recusa disse>" (o texto de cada código de erro está em `components/reservas/motivosDasTentativas.ts`; um código novo mostra uma frase genérica). Depois de uma ação, a reserva e a linha do tempo são recarregadas. O botão "Voltar" (seta e texto, no topo; nome acessível "Voltar para a lista de reservas") devolve à lista com os mesmos filtros e a mesma página de antes (ficam na URL e a origem viaja no `state` do link; sem origem, como em link direto, vai para `/reservas`) e põe o foco no título da lista. Uma reserva que não existe, ou de outra pessoa para um Solicitante, aparece como "Reserva não encontrada".
- Alterar a situação de uma reserva, na mesma tela: cada linha tem um botão só de ícone (check, X, calendário com X; o nome e a dica dizem a ação) para cada mudança permitida a partir da situação atual e ao perfil de quem está logado (para o Gestor, uma solicitada mostra "Confirmar", "Recusar" e "Cancelar" e uma confirmada, "Cancelar" antes do início e "Concluir" só a partir do término; o Solicitante só vê "Cancelar" nas próprias; as concluídas, recusadas e canceladas não têm ações). O botão abre um diálogo com o resumo da reserva; para recusar ou cancelar, ele pede o motivo, que o solicitante verá. Confirme no botão do diálogo (ex.: "Recusar reserva") ou feche com "Voltar" ou Esc sem alterar nada. Depois da mudança, a mensagem aparece no canto da tela e a lista é recarregada. Se outra pessoa já tiver mudado a reserva, o diálogo explica o motivo e oferece "Atualizar lista". As ações disponíveis vêm da API (`acoes_disponiveis` em cada reserva).

## Cliente da API e sessão

- **`api/cliente.ts`** — `requisitar(caminho, { autenticar = true, ... })` monta a URL a partir de `VITE_API_URL`, envia `Authorization: Bearer <access>` quando há sessão e transforma toda resposta de erro em `ErroDaApi` (status, código, mensagem e `campos`).
- **Renovação automática:** um 401 `NAO_AUTENTICADO` numa requisição que levou token chama `POST /api/auth/refresh/` uma vez e repete a requisição uma vez. Requisições que recebem 401 ao mesmo tempo esperam a mesma renovação. A renovação devolve um `access` e um `refresh` novos, e os dois vão para a sessão (`atualizarTokens`, motivo `atualizacao`): o `refresh` é de uso único e o enviado deixa de valer. Se o refresh for recusado (ou a repetição voltar 401), a sessão é encerrada com "Sua sessão expirou. Faça login novamente." e a pessoa vai para a tela de entrar.
- **Duas abas:** as abas dividem a sessão no `localStorage`, então a renovação de uma troca o `refresh` da outra. Por isso a renovação roda numa trava entre abas (Web Locks, `navigator.locks`, trava `conecta-campus:renovacao`): só uma aba renova por vez, e grava o `access` e o `refresh` novos antes de soltar a trava. A aba que esperava relê a sessão ao pegar a trava: se o `access` já não é o recusado, usa o novo e repete a requisição uma vez, sem chamar o refresh. A espera dura o quanto a renovação da outra durar, sem tempo fixo. Se mesmo assim o refresh for recusado, o cliente relê a sessão antes de encerrar: se o `refresh` guardado já é outro (uma aba aberta com uma versão antiga do app, sem a trava), usa a sessão nova; senão a sessão termina, com o motivo `expiracao`. Num navegador sem Web Locks, sobra só essa releitura. Dentro de uma aba, a renovação continua sendo uma só. Sem conexão ou erro do servidor no refresh não encerram a sessão. Login, cadastro, refresh e logout usam `autenticar: false`.
- **`api/sessao.ts`** — único módulo que toca o armazenamento. A sessão (`access`, `refresh` e `usuario`) fica no `localStorage`, na chave `conecta-campus:sessao`, para sobreviver ao recarregar e a abas novas. Um valor corrompido é lido como "sem sessão"; se o navegador recusar o `localStorage` (navegação privada), a sessão fica em memória até recarregar. O risco disso está nas [limitações conhecidas](../../README.md#limitações-conhecidas).
- **`SessaoProvider`** (`components/sessao/`) — expõe `usuario`, `verificando`, `autenticado`, `ehGestor`, `entrar`, `cadastrarEEntrar` e `sair` (por `useSessao`). Ao abrir com sessão salva, confere o usuário em `GET /api/auth/me/`. Depois do cadastro, faz o login com as mesmas credenciais. `sair` dispara `POST /api/auth/logout/` com o `refresh` da sessão **sem esperar a resposta** e limpa a sessão na hora, com o aviso "Você saiu da sua conta."; se a API estiver fora do ar, a saída funciona igual, só com um `console.warn`. O `access` não é revogado e vale até expirar (30 minutos).
- **Perfil é só conveniência:** a tela usa `usuario.eh_gestor`, vindo da API, para esconder o que o Solicitante não pode fazer. Quem garante as permissões é a API (403).

## Convenções

- **Sem regra de negócio no navegador.** Formulários com `noValidate`, sem `required`, `maxLength`, `min`, `max`, `pattern` nem `step`; os valores vão como foram digitados, e as mensagens exibidas são sempre as da API: erro de um campo embaixo do campo (`Campo`, com `aria-describedby` e `aria-invalid`), erro geral num `Aviso` no topo do formulário, que recebe o foco.
- **Vocabulário vem da API:** tipos de espaço (`GET /api/espacos/tipos/`), situações (`GET /api/reservas/situacoes/`), regras de agenda e as ações de cada reserva (`acoes_disponiveis`). Nenhuma lista nem tabela de transições é copiada no frontend.
- **Filtros na URL** (`useSearchParams` com `replace`), nas telas de espaços e de reservas: recarregar ou voltar mantém o filtro. O texto do solicitante só vai para a URL depois que a pessoa para de digitar (400 ms). Na lista de reservas, a página (`pagina`) também fica na URL, mas não é filtro: mudar um filtro a remove (volta à primeira), e mudar de página empilha no histórico (o voltar do navegador volta à página anterior). Se a API responder uma página além da última (o resultado encolheu), a tela troca para a última sem empilhar. Não há seletor de tamanho na tela; o tamanho (20) é o padrão da API.
- **Mensagens:** resultado de uma ação (cadastrou, alterou, falhou) vira toast com a mensagem da API (`useMensagens`; o sucesso some sozinho, o erro fica até fechar, no máximo 3 na tela). Estado da página e erros de carregamento usam `Aviso`, `Carregando`, `EstadoVazio` e `FalhaAoCarregar` ("Tentar novamente").
- **Ações irreversíveis pedem confirmação** num `<dialog>` (`Dialogo`), com o foco inicial em "Voltar" (ou no campo Motivo, quando a ação pede motivo, ou no Nome, na edição de espaço) e Esc para fechar.
- **Botões e ícones (FE-10):** um sistema só, em `components/botao/`. `Botao` (ícone e texto: envio de formulário, cabeçalho, paginação, "Tentar novamente"), `BotaoDeIcone` e `LinkDeIcone` (só ícone, para as ações de linha e "Limpar filtros"; o `rotulo` obrigatório vira `aria-label` e a dica que aparece ao passar o mouse e ao focar) e `LinkBotao`. O ícone é decorativo (`aria-hidden`, `focusable="false"`), cada botão só de ícone tem 44 × 44 px, e o significado não depende só da cor. `acoes.ts` é o mapa único ação → ícone (biblioteca `lucide-react`) e variante: `primario`, `neutro`, `editar` (lápis sobre amarelo, ícone escuro), `perigo` (recusar, cancelar, desativar, rebaixar) e `confirmar` (confirmar, concluir, reativar); `disabled` é o `disabled` real. As cores são tokens em `index.css` (`--cor-editar`, `--cor-erro-escura` etc.), cada um com o par de contraste verificado em `contraste.test.ts`. Para uma ação nova: acrescente-a em `ACOES` (o teste do mapa exige ícone e variante) e use o componente; as ações de reserva vêm da API e `acaoDaSituacao` as liga ao ícone, com a ação genérica para uma situação desconhecida.
- **Filtros de pesquisa (FE-11):** `components/filtros/`. `BarraDeFiltros` (um `<fieldset>` "Filtros" com os campos e as `acoes`, como `CaixaDeFiltro` e "Limpar filtros", na mesma linha: centralizada, quebra com `flex-wrap`, coluna única abaixo de 30rem) e `CampoFiltro` (o `<label>` de verdade fica acima do campo; todos os controles têm a mesma altura, `--altura-campo` = 48 px; o select tem seta própria em SVG e a data mantém o ícone nativo; a dica vira `placeholder` e descrição acessível). Usados em espaços, reservas e usuários; formulários de cadastro e edição continuam com `Campo`. As cores são tokens já verificados em `contraste.test.ts`.
- **Acessibilidade:** etiquetas com texto (nunca só cor), tabelas com `caption` e rolagem horizontal focável, nomes acessíveis com contexto nos botões de cada linha, foco devolvido depois de fechar diálogos e de recarregar listas.

## Comandos

Com os serviços no ar, dentro de `src`. O servidor de desenvolvimento (`npm run dev`, com recarga automática) já sobe com o `docker compose up`.

```bash
docker compose exec frontend npm run lint
```

Testes (Vitest e Testing Library, em jsdom; o fuso do processo é fixado em America/Sao_Paulo por `src/fusoDosTestes.ts`, então o resultado não depende do computador):

```bash
docker compose exec frontend npm test -- --run
```

Acessibilidade e contraste (RNF-U03 a U05): `src/acessibilidade.test.tsx` roda o axe (`axe-core`, em `src/testes/acessibilidade.ts`) em cada tela, estado e diálogo, pelas rotas de `RotasDaAplicacao.tsx`, com a regra de contraste desligada porque o jsdom não calcula estilos; `src/contraste.test.ts` calcula o contraste de cada par de cores do tema a partir de `index.css`. Uma cor nova usada como texto ou fundo num módulo CSS precisa de um par nesse teste. Para rodar só os dois:

```bash
docker compose exec frontend npx vitest --run src/acessibilidade.test.tsx src/contraste.test.ts
```

Contagem em 19/11/2026: 486 testes em 42 arquivos, dos quais 35 em `acessibilidade.test.tsx` e 39 em `contraste.test.ts`. Num computador sobrecarregado, testes que digitam (`userEvent`) podem passar dos 5 s e falhar por tempo; nesse caso, `npx vitest --run --maxWorkers=2` roda com menos processos em paralelo.

A parte que só o navegador mostra (larguras de 320 a 1280 px, ordem do foco, diálogos com Esc, tons de cinza) é um roteiro manual nas ferramentas do navegador, com os comandos de console na seção "Como repetir" da verificação VER-01, em `docs/fontes/requisitos/verificacoes/` (fora do ZIP).

```bash
docker compose exec frontend npm run build
```

As dependências do frontend ficam num volume próprio do container (`/app/node_modules`). Ao mudar o `package.json` (instalar, remover ou atualizar pacotes), recrie esse volume:

```bash
docker compose up --build -V frontend
```

Instale pacotes dentro do container (`docker compose run --rm --no-deps frontend npm install -D <pacote>`), para o `package-lock.json` sair do Linux: o Dockerfile roda `npm ci`, que exige o lock.

### Build de produção fora do Docker

O endereço da API entra no JavaScript **no build** (`VITE_API_URL`, lida por `api/cliente.ts`). No modo de produção do compose ela é `/api`, relativa, porque o nginx serve a tela e a API na mesma origem. Numa hospedagem estática separada da API (como a Vercel), defina-a no ambiente de build com o endereço absoluto, com `/api` e sem barra no final (ex.: `https://<servico>.onrender.com/api`), e libere a origem da tela em `CORS_ALLOWED_ORIGINS` do backend. `vercel.json` traz o build (`npm ci` e `npm run build`, saída `dist`), o rewrite de todas as rotas para `index.html` (o `BrowserRouter` precisa dele para abrir `/reservas/1` direto) e os mesmos cabeçalhos do `nginx.conf`. O token continua no `localStorage` e vai no cabeçalho `Authorization`: não há cookie entre domínios.

## Onde mexer

| Para mudar… | Arquivo |
|---|---|
| Uma rota ou item do menu | `RotasDaAplicacao.tsx` e `navegacao.ts` (cada tela nova acrescenta o seu item; `apenasGestor` esconde o item de quem não é Gestor) |
| Uma chamada à API | `api/<assunto>.ts` |
| Login, renovação e sessão | `api/cliente.ts`, `api/sessao.ts`, `components/sessao/SessaoProvider.tsx` |
| Uma tela | `pages/Pagina<Nome>.tsx` e os componentes de `components/<assunto>/` |
