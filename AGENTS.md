# AGENTS.md

## Visão geral do projeto
Este repositório contém o **site público** e o **sistema interno de gestão** da **MFV Advocacia (*Melo Fernandes & Vasconcelos - Advogados Associados*)**, sediada em **Sousa – PB** (`CNPJ 22.233.391/0001-27`). A estrutura segue a árvore do **SistemaEXTREMETEAM** (camadas modulares, layout base compartilhado, componentes reutilizáveis e separação por domínio).

**Regra de integridade:** só entra no site público o que tem fonte (site oficial do escritório ou registro público). A origem de cada dado está em `conteudo.md`. Sem depoimentos, resultados de causas, preços ou comparações: o Provimento 205/2021 da OAB limita esse tipo de publicidade.

## Documentos da atividade (*Do briefing ao site multipágina*)
- `briefing.md`, `mapa-site.md`, `conteudo.md`: negócio, páginas e textos do site público. **`mapa-site.md` é o único mapa do projeto:** não crie outro (`mapa-do-projeto.md` e similares foram removidos; a estrutura de pastas está no `README.md` e neste arquivo). Um teste falha se aparecer outro arquivo de mapa.
- `design-system.md`: fonte de verdade visual. As seções "Extensão de 06/11/2026" (palco escuro, ouro do logotipo, linguagem Apple Design, movimento 3D), "Extensão de 10/11/2026" (trilho cinematográfico no padrão Framerate; índice editorial de áreas) e "Extensão de 30/11/2026" (vídeo da Home controlado pela rolagem; fotos geradas com IA nos topos) foram acrescentadas a pedido do autor; o conteúdo original ficou intacto (o roteiro diz "Não altere o DESIGN.md inicialmente", e um teste confere o hash dos primeiros 23.247 bytes: mudanças novas vão ao fim, como extensão datada). Os tokens saem dele (`static/css/tokens.css`).
- `auditoria.md`: auditoria, ciclos de refinamento e pendências.
- `docs/sistema-interno/`: briefing do sistema de gestão (versão anterior de `briefing.md`). O mapa antigo foi removido.
- `docs/midia-ia/`: registro da mídia gerada com IA (`prompts.md`, com o prompt de cada imagem e vídeo), o prompt de continuação usado no Claude AI, a captura da Home usada no mockup e o mockup da apresentação. O site não carrega nada dali.

## Código
- `app.py`: ponto de entrada WSGI do Gunicorn (`from servidor import app`).
- `vercel.json` e `.python-version`: hospedagem na Vercel. O `vercel.json` usa `builds` (`@vercel/python` para `app.py`, `@vercel/static` para `static/**`) de propósito: com `"framework": "flask"`, a Vercel ainda escolhe o builder do Next por causa do `package.json` (conferido com `vercel build` em 30/11/2026). Sem `SISTEMA_INTERNO=true` (o padrão, inclusive na Vercel) só o site público responde; na Vercel (`VERCEL=1`) o banco vai para `/tmp`. O `vercel.json` também põe cabeçalhos de segurança nos arquivos de `static/`, que a Vercel serve sem passar pelo Flask.
- `servidor.py`: monta a aplicação Flask (blueprints, rotas `/api/*`, comandos CLI e filtros Jinja).
- `config.py`: configuração global (`DATABASE_URL`, SQLite `prisma/dev.db`, sessões). Dados institucionais em `backend/config.py`.
- `comandos.py`: comandos CLI (`flask --app servidor popular-institucional`).
- `modelos/`, `dao/`: entidades SQLAlchemy e persistência.
- `servicos/`: autenticação, autorização, formatação, minutas, relatórios e **`conteudo_publico.py`** (navegação e textos verificados do site público).
- `blueprints/`: rotas por domínio. `publico_bp.py` serve `/`, `/areas-de-atuacao`, `/escritorio`, `/artigos`, `/contato`, `/termos` e `/privacidade`.
- `backend/`: API REST Python (Flask + SQLAlchemy + Pydantic) e testes (`backend/tests/test_api.py`, `test_site_publico.py` e `test_roteiro_md.py`, que trava os `.md` do roteiro).

## Templates (`templates/`)
- `layouts/`: `base.html` (carrega os CSS e `ativar-js.js`, e as tags Open Graph da prévia do link compartilhado), `publico.html`, `admin.html`.
- `components/`: `cabecalho_publico.html` (no celular o WhatsApp fica fora do menu, ao lado do botão Menu), `rodape_publico.html` (traz os sócios com a OAB, pelo art. 44 do Código de Ética e Disciplina da OAB; os dados vêm do `context_processor` de `blueprints/publico_bp.py`), `abertura.html` (tela de abertura da Home), `palco_foto.html` (macro da foto do topo das páginas internas), `admin_nav.html`, `mensagens.html`, `toasts.html`, `confirm_modal.html`.
- `publico/`: `inicio.html`, `areas.html`, `escritorio.html`, `contato.html`.
- Raiz: `login.html` e `recuperar.html` (herdam de `auth/`), `termos_de_servico.html`, `politica_privacidade.html`, `erro.html`.
- Sistema interno: `admin/`, `clientes/`, `processos/`, `agenda/`, `documentos/`, `relatorios/`, `chat/`, `auth/`.

## Estáticos (`static/`)
- `css/`: `tokens.css` (única fonte de cor, fonte, espaço e raio, inclusive os canais `--x-rgb` para transparências), `base.css`, `componentes.css` (botões, formulários, avisos, painel interno), `publico.css` (site público: trilho da Home com o vídeo, manchetes, medidor, abertura, índice de áreas, fotos dos topos). **Não escreva cor ou fonte fora de `tokens.css`**; transparências são `rgba(var(--x-rgb), alfa)`.
- `js/`: `ativar-js.js` (marca `js`, `anima` e `abertura-pendente` no `<html>`), `site.js` (menu móvel, abertura, trilho cinematográfico da Home com manchetes, `inert`, medidor e o vídeo que segue a rolagem (o `currentTime` acompanha o progresso), parallax do palco, partículas, inclinação de cartões, frase que acende, formulário de contato; os números da Home não contam: ficam no valor final desde o ciclo 9 da auditoria; só escreve variáveis CSS e troca classes, e respeita movimento reduzido), `componentes.js` (toasts, formulários `data-api`, confirmação `data-confirmar`). Sem script inline nem atributo `style` (há teste para isso).
- `img/`, `video/`, `fonts/`: mídia otimizada do site (inclusive as fotos dos topos, `pagina-*.webp`, e o pôster do vídeo, gerados com IA, e `compartilhar-mfv.jpg`, a prévia do link em 1200×630), os dois MP4 da Home (`hero-fachada.mp4` e a versão em pé, sem som) e as fontes Cormorant Garamond e Inter (licença OFL, junto das fontes).

## Skills do projeto
`.agents/skills/` traz as skills (Apple Design, frontend-design, frontend-react-motion, framerate-scroll-video-site...). `.claude/skills/apple-design` é um link para `.agents/skills/apple-design`, para o Claude Code carregar a skill neste projeto. O visual do site público segue `apple-design/SKILL.md` sobre o `design-system.md`.

## Next.js (`app/`, `components/`, `lib/`, `prisma/`)
Interface alternativa em Next.js 14 ligada ao backend Python (`lib/python-backend.ts`). **Não faz parte do site redesenhado** e ainda traz dados anteriores à correção feita em `conteudo.md`. Decisão pendente: manter ou remover (veja `auditoria.md`, seção 5).

## Testes
- `python3 -m unittest discover -s backend/tests -v` (inclui `test_roteiro_md.py`: se o site mudar um título, botão ou rótulo, atualize o `conteudo.md`)
- `npx jest --watchAll=false` (`tests/firm-data.test.ts`)

## Como rodar o site
`python3 -m flask --app servidor run` (use `PYTHON_DATABASE_URL=sqlite:///caminho/teste.db` para não tocar em `prisma/dev.db`).
