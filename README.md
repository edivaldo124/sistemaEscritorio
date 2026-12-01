# MFV Advocacia — site e sistema de gestão (Sousa – PB)

Projeto da atividade *Do briefing ao site multipágina com IA* (Desenvolvimento de Aplicações Web). Reúne:

1. **Site público** (Flask + Jinja, CSS e JavaScript sem dependências): Início, Áreas de atuação, O escritório, Artigos e Contato.
2. **Sistema interno de gestão** (clientes, processos, agenda, documentos, relatórios, mural), atrás da "Área restrita da equipe".

O negócio é o escritório real **Melo Fernandes & Vasconcelos Advocacia (MFV)**. Este **não é o site oficial**: o oficial é <https://mfv.adv.br>. Logotipo, fotos e vídeos pertencem ao escritório.

## Documentos do roteiro

| Arquivo | Papel no roteiro | Conteúdo |
|---|---|---|
| [briefing.md](briefing.md) | PARA QUEM e POR QUÊ | Negócio, público, problema, objetivo, proposta de valor, diferenciais, CTA, personalidade e materiais |
| [mapa-site.md](mapa-site.md) | O QUE será construído | **O único mapa:** páginas, seções, informação e ação esperada de cada uma |
| [conteudo.md](conteudo.md) | O QUE será comunicado | Textos e CTAs de cada página e a **fonte de cada fato** |
| [design-system.md](design-system.md) | COMO deve parecer e se comportar | Referência do Refero (texto original intacto) mais três extensões datadas ao final |
| [auditoria.md](auditoria.md) | Etapas 9 e 10 | Auditoria, ciclos de refinamento, checklist, pendências e pergunta final |

A mídia gerada com IA para a aula de 29/11 (o vídeo da Home, as fotos dos topos e o mockup para a apresentação) está registrada em [docs/midia-ia/prompts.md](docs/midia-ia/prompts.md), com todos os prompts usados.

## Conformidade com o roteiro

| Etapa | O roteiro pede | Onde está | Situação |
|---|---|---|---|
| 1 e 2 | `briefing.md` com público-alvo, problema, objetivo, proposta de valor, diferenciais, CTA, personalidade e materiais | `briefing.md` | Cumprido |
| 3 | `mapa-site.md` com pelo menos 4 páginas e 4 campos por página | `mapa-site.md` | Cumprido: 5 páginas, mais 4 de apoio |
| 4 | `conteudo.md` sem Lorem Ipsum e sem fatos inventados | `conteudo.md` | Cumprido, com a fonte de cada dado |
| 5 | `design-system.md` do Refero, "não altere inicialmente" | `design-system.md` | Texto original intacto, conferido por teste. Três extensões ao final, a pedido do autor (veja a pendência 10 da auditoria) |
| 6 | Pasta com os quatro `.md` e uma pasta `site/` | Raiz do repositório | **Diferente:** não há pasta `site/` (veja a nota abaixo) |
| 8 | Pelo menos 4 páginas navegáveis, responsivas e com a mesma identidade | `templates/publico/` | Cumprido, com testes automáticos |
| 9 | `auditoria.md` com pelo menos 5 pontos e os 8 critérios | `auditoria.md` | Cumprido: 10 pontos |
| 10 | Pelo menos 3 ciclos: problema → prompt → resultado | `auditoria.md` | 8 ciclos |
| Final | Checklist e pergunta final | `auditoria.md`, seções 4 e 6 | Checklist feito. **A resposta à pergunta final é um rascunho: reescreva com as suas palavras** |

## Estrutura de pastas

```text
sistemaEscritorio/                  # faz o papel da pasta "projeto/" do roteiro
├── briefing.md · mapa-site.md · conteudo.md · design-system.md · auditoria.md
├── README.md · AGENTS.md
├── docs/sistema-interno/           # briefing do sistema de gestão (versão anterior)
├── docs/midia-ia/                  # prompts da mídia gerada com IA e o mockup da apresentação
│
├── app.py · servidor.py · config.py · comandos.py   # entrada WSGI, fábrica Flask, config, CLI
├── blueprints/ · servicos/ · modelos/ · dao/        # rotas, regras, entidades e persistência
├── backend/                        # API REST Python e testes
├── templates/                      # layouts, components, publico, e as telas do sistema interno
├── static/                         # css, js, img e fonts
│
└── app/ · components/ · lib/ · prisma/ · tests/     # interface alternativa em Next.js e testes Jest
```

**Sobre a pasta `site/`:** o roteiro mostra o site em uma pasta `site/` ao lado dos quatro `.md`. Aqui o site fica na raiz, junto do sistema interno. Mover o código para `site/` exigiria mudar também a hospedagem, que inicia por `gunicorn app:app` na raiz. O detalhe de cada pasta está em [AGENTS.md](AGENTS.md).

## Dados do escritório (conferidos em 06/11/2026)

Fontes: site oficial, cadastro público de CNPJ, Diário Eletrônico da OAB e Diário da Justiça da Paraíba. Detalhes e divergências em [conteudo.md](conteudo.md).

- **Razão social:** Melo Fernandes & Vasconcelos - Advogados Associados · **CNPJ** 22.233.391/0001-27
- **Sócios-fundadores:** Dra. Bárbara de Melo Fernandes Vasconcelos (OAB/PB 19.571) e Dr. Higor Vasconcelos de Almeida (OAB/PB 19.503)
- **Endereço:** Rua Lafaiete Píres Ferreira, 35, Centro, Sousa/PB, CEP 58800-510
- **Contato:** WhatsApp e telefone (83) 98122-9292 · contato@mfv.adv.br · Instagram @mfvadvogados
- **Atendimento:** segunda a sexta-feira, 07h30–12h00 e 13h30–18h00

## Como executar

```bash
pip install -r requirements.txt

# Só o site público (o padrão, como na hospedagem): o sistema interno responde 404
PYTHON_DATABASE_URL=sqlite:////tmp/mfv-teste.db python3 -m flask --app servidor run

# Site e sistema interno (http://127.0.0.1:5000). Exige uma chave própria de pelo menos 32 caracteres:
export PYTHON_SECRET_KEY="$(python3 -c 'import secrets; print(secrets.token_hex(32))')"
export SISTEMA_INTERNO=true PYTHON_DATABASE_URL=sqlite:////tmp/mfv-teste.db
python3 -m flask --app servidor definir-senha barbara@mfv.adv.br   # pede a senha sem mostrar na tela
python3 -m flask --app servidor run

# Testes
python3 -m unittest discover -s backend/tests -v
npx jest --watchAll=false
```

## Observações importantes

- O **sistema interno fica desligado por padrão**. Ele só liga com `SISTEMA_INTERNO=true` e uma `PYTHON_SECRET_KEY` própria; cada usuário entra com a própria senha (mínimo de 8 caracteres, sem as senhas mais comuns), cadastrada por `flask --app servidor definir-senha <email>`. Ainda não hospede com dados reais: o banco da Vercel fica em `/tmp` e é apagado. Veja a pendência 6 em [auditoria.md](auditoria.md).
- As pastas `app/`, `components/`, `lib/` e `prisma/` são uma interface alternativa em Next.js, **não redesenhada** e com dados anteriores à correção. O login dela está desligado (aceitava qualquer e-mail sem senha) e ela não funciona com o backend corrigido.
- O site não usa cookies de rastreamento, análise de audiência nem fontes de terceiros.
