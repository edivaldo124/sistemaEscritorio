# Auditoria da A2 — MFV Advocacia

> **Etapa 6 do guia da A2.** Registra os testes, os problemas encontrados, os prompts de correção, os ajustes e o resultado dos novos testes, no ciclo **OBSERVAR → IDENTIFICAR → CORRIGIR → TESTAR → DECIDIR**. A auditoria da A1 continua no [auditoria.md](auditoria.md). Os ciclos 8 e 9 de lá já foram trabalho da A2 e estão resumidos aqui como ciclos 1 e 2.

## Como foi testado

- **Testes automáticos do projeto:** `python -m unittest discover -s backend/tests -t .`. Cobrem rotas, links internos, arquivos estáticos, ausência de estilo e script inline (a CSP bloqueia), e a coerência entre as páginas e os `.md` (todo título, botão e rótulo das páginas tem de estar no [conteudo.md](conteudo.md)).
- **Navegador de verdade:** Chromium controlado pelo Playwright, nas 7 páginas públicas, em computador (1440 × 900) e celular (390 × 844, toque, tela 2x). Em cada página: erros de console e respostas 4xx/5xx, rolagem lateral, imagens quebradas, número de `h1` e todos os links internos. Na Home, a rolagem é levada a frações do trilho para ler o tempo do vídeo.
- **Contraste sobre imagem:** o texto é escondido, o fundo é fotografado e conta o pixel no percentil 95 de luminância (o pior ponto atrás do texto). O mínimo é 4,5:1 para texto comum e 3:1 para títulos, em 1440, 390 e 360 px.
- **Olho humano:** capturas de cada página no topo e no fim, nas duas larguras, conferidas uma a uma.

## Ciclo 1 (29–30/11) — Mídia gerada com IA e parallax

- **OBSERVAR:** o site só tinha as fotos copiadas do site oficial, e o topo das páginas internas não tinha imagem.
- **IDENTIFICAR:** faltavam a hero em vídeo controlada pela rolagem e as imagens geradas com IA pedidas pela A2.
- **CORRIGIR (prompt):** "Meu professor quer que implemente isso no meu projeto: use o Google Flow, use o ChatGPT para gerar os prompts e gere também imagens, com tudo o que tem nos slides, para melhorar mais ainda." Os quadros, o vídeo e as imagens de Áreas, Artigos e Contato estão em [imagens-a2.md](imagens-a2.md) e [video-a2.md](video-a2.md).
- **TESTAR:** o vídeo segue a rolagem e volta ao subir; o celular recebe a versão em pé; zero erros de console.
- **Problemas achados no teste e corrigidos:**
  - A primeira tentativa usou o objeto do exemplo da aula (uma caneta). O assunto passou a ser a fachada do escritório.
  - No celular o painel cortava o monograma no fim do vídeo. Entrou o vídeo em pé e um enquadramento que acompanha a rolagem.
  - O Flow escreveu letras erradas no mockup ("Felar", "Conhacer") e embaralhou o nome do escritório na TV da sala. As letras foram trocadas pelas da própria imagem ou da foto original.
- **DECIDIR:** mantido.

## Ciclo 2 (30/11) — Regras de negócio, celular e contraste

- **OBSERVAR / IDENTIFICAR:** com o vídeo e as fotos, alguns textos no celular caíram a 2,5:1 e 2,9:1. O WhatsApp ficava escondido no menu do celular, e os números da Home contavam a partir de zero (mostravam valores que o escritório nunca informou).
- **CORRIGIR (prompt):** "use minhas skills de front pra refinar o projeto olhe as regras de negocios".
- **TESTAR:** das 10 medidas de contraste que falhavam, nenhuma falha depois. O WhatsApp ficou no cabeçalho do celular, e os números aparecem parados no valor final.
- **DECIDIR:** mantido. Detalhes no ciclo 9 do [auditoria.md](auditoria.md).

## Ciclo 3 (01/12) — Conferência contra o guia da A2

- **OBSERVAR:** leitura do guia da A2 item a item, contra o repositório. Prompt: "não mexa em nada, só olhe se tem tudo isso".
- **IDENTIFICAR:**
  1. Os seis documentos `*-a2.md` não existiam.
  2. Início e O escritório não tinham imagem própria. O topo de O escritório era o quadro final do vídeo, e o guia diz que os quadros não substituem as imagens das páginas.
  3. Os quadros do vídeo não estavam salvos como arquivos (`frame-inicial` e `frame-final`).
  4. O texto da Home descrevia características ("Advocacia em Sousa, Paraíba", "Para empresas e para pessoas", "No centro de Sousa") em vez de benefícios.
- **CORRIGIR (prompt):** "faça o restante", depois "não precisa criar outro repositório no git e no render".
  1. Duas imagens novas no Google Flow, a partir da sala de reuniões real: a mesa pronta para a consulta, na chamada final da Home, e o lustre de anéis dourados, no topo de O escritório. Prompts H e I em [imagens-a2.md](imagens-a2.md).
  2. Os quadros A e B foram baixados do Flow em 2K e salvos como `static/img/frame-inicial.jpg` e `frame-final.jpg`.
  3. O subtítulo da hero, as três manchetes do trilho e a chamada final foram reescritos com foco em benefício. O antes e depois está em [conteudo-a2.md](conteudo-a2.md).
  4. Os documentos da A2 (`*-a2.md`) foram escritos. Os documentos que já existiam também foram atualizados: [briefing.md](briefing.md), [conteudo.md](conteudo.md), [design-system.md](design-system.md), [auditoria.md](auditoria.md) (ciclos 10 a 12) e [docs/midia-ia/prompts.md](docs/midia-ia/prompts.md).
- **TESTAR:**
  - Testes do projeto: passaram.
  - Navegador, 7 páginas × 2 larguras: nenhum erro de console, nenhuma resposta 4xx/5xx, nenhuma rolagem lateral, nenhuma imagem quebrada, um `h1` por página e os 10 links internos respondendo.
  - Vídeo nos dois sentidos, no computador: 0 → 1,83 → 3,90 → 5,86 → 7,78 s ao descer e 7,78 → 5,89 → 3,92 → 1,96 → 0,05 s ao subir. No celular, o mesmo padrão. A tabela completa está em [video-a2.md](video-a2.md).
- **DECIDIR:** seguir para o ciclo 4 com o problema achado nas capturas.

## Ciclo 4 (01/12) — Manchete quebrada em três linhas

- **OBSERVAR:** na captura do computador, com o trilho a 50%, a manchete nova "Um caminho claro / para o seu caso." aparecia em três linhas: "Um caminho / claro / para o seu caso.". A palavra "claro" ficava sozinha numa linha.
- **IDENTIFICAR:** o título das manchetes tem `max-width: 12ch`, o que cabe cerca de 15 letras finas por linha. "Um caminho claro" (16) e "no centro de Sousa." (19) passam disso.
- **CORRIGIR:** "Um caminho / para o seu caso." e "Perto de você, / em Sousa.". O "Centro" voltou para o texto de apoio, junto do endereço.
- **TESTAR:**
  - As três manchetes ficam em 2 linhas em 1440, 390 e 360 px (altura do título dividida pela altura da linha).
  - O contraste da chamada final sobre a foto nova está acima do mínimo em todas as medidas:

| Largura | Título "Fale com a MFV." (mín. 3:1) | Texto de apoio (mín. 4,5:1) | Botão em contorno (mín. 4,5:1) |
|---|---|---|---|
| 1440 px | 13,7:1 | 9,4:1 | 9,0:1 |
| 390 px | 12,9:1 | 8,6:1 | 7,6:1 |
| 360 px | 12,8:1 | 8,6:1 | 7,7:1 |

- **DECIDIR:** mantido.

## Checklist do guia (etapa 6)

| O que verificar | Resultado |
|---|---|
| Navegação | Menu, links, CTAs e botões funcionam nas 7 páginas. Todos os links internos respondem (o "Área restrita da equipe", que dava 404, saiu do rodapé publicado). Os externos (WhatsApp, mapa, redes, site oficial) abrem em outra aba. |
| Conteúdo | Textos revistos em todas as páginas. A Home foi reescrita com foco em benefício ([conteudo-a2.md](conteudo-a2.md)). Nenhum fato inventado, nenhuma promessa de resultado. |
| Coerência visual | Mesma paleta, fontes, botões e tratamento de imagem em todas as páginas ([design-system-a2.md](design-system-a2.md)). |
| Imagens e vídeo | Nenhuma imagem quebrada. Cada página tem a sua imagem gerada com IA, e o vídeo carrega nas duas orientações. |
| Hero e parallax | A rolagem controla o vídeo nos dois sentidos (ciclo 3). |
| Responsividade | Nenhuma rolagem lateral em 1440 e 390 px. As manchetes ficam em 2 linhas até 360 px, e o contraste está acima do mínimo. |
| Bugs e acabamento | Nenhum erro de console. A manchete em três linhas foi corrigida (ciclo 4), e o reflexo branco na medalha 3D também (ciclo 6). |

## Pendências

1. **MP4 original do Flow:** o vídeo do site é o do Flow recodificado para a busca nos dois sentidos. O arquivo baixado sem recodificação ainda falta no repositório ([video-a2.md](video-a2.md)).
2. **Design System do professor:** falta indicar quais dos arquivos `design_system1.html` a `design_system6.html` foram usados ([design-system-a2.md](design-system-a2.md)).
3. **Da A1, ainda abertas:** a autorização do escritório para as imagens e a confirmação do telefone ([auditoria.md](auditoria.md), seção 5).
4. ~~Link "Área restrita da equipe" no rodapé do site publicado~~: resolvido no commit `6a2aa40` (ciclo 5).

## Ciclo 5 (01/12) — Site publicado no Render

- **OBSERVAR:** depois do push (commit `5a9a182`), o Render publicou o deploy em cerca de 1 minuto. A mesma auditoria do navegador rodou em https://mfv-advocacia.onrender.com. Cada página abriu num contexto novo do navegador, sem cookies nem cache, o equivalente à janela anônima pedida na etapa 7.
- **TESTAR:**
  - 7 páginas × 2 larguras: nenhum erro de console, nenhuma rolagem lateral, nenhuma imagem quebrada e um `h1` por página.
  - O texto novo da Home e as imagens novas (`inicio-consulta.webp`, `frame-inicial.jpg`) respondem 200 no endereço publicado.
  - Vídeo no site publicado. Computador: 0 → 1,90 → 3,92 → 5,87 → 7,78 s ao descer e 7,78 → 5,89 → 3,94 → 1,97 → 0,05 s ao subir. Celular: 0 → 1,94 → 3,91 → 5,86 → 7,78 → 5,89 → 3,92 → 1,98 → 0,01 s.
  - O sistema interno continua fechado: `/login`, `/painel` e `/api/*` respondem 404.
- **IDENTIFICAR:** dos 11 links internos, 1 está quebrado. O link "Área restrita da equipe", no rodapé, leva a `/login`, que responde 404 porque a hospedagem só serve o site público. Vem da A1 e não da mudança da A2. Localmente o link não aparecia, porque a correção já está pronta em outra frente de trabalho.
- **CORRIGIR:** o link passa a aparecer só quando o sistema interno está ligado. A correção veio no commit de segurança do sistema interno (`6a2aa40`).
- **TESTAR de novo:** depois desse deploy, o rodapé publicado não mostra mais o link, e `/login` continua 404. O subdomínio https://mfv.edivaldodev.online aponta para o mesmo serviço do Render.
- **DECIDIR:** mantido.

## Ciclo 6 (01/12) — Medalha 3D na chamada final

- **OBSERVAR:** o topo da Home tem bastante movimento (abertura, vídeo controlado pela rolagem, partículas), mas a chamada final "Fale com a MFV." era estática. No celular, as seções depois do vídeo não tinham nenhum movimento, porque a inclinação das fotos depende do mouse.
- **IDENTIFICAR:** faltava um elemento vivo no fecho da página, ligado à marca e não decorativo por acaso.
- **CORRIGIR (prompt):** "coloque alguma coisa se mexendo", com as skills de vídeo na rolagem e de 3D. Entre as opções apresentadas (medalha com o monograma, faixa de áreas correndo, seções entrando ao rolar), foi escolhida a medalha. Entre os níveis de 3D (só CSS, sem peso novo, ou Three.js, com cerca de 150 KB), foi escolhido o Three.js. A medalha está descrita no [design-system-a2.md](design-system-a2.md).
- **TESTAR (local, Chromium com Playwright em 1366 × 860, 390 × 844 e com movimento reduzido):**
  - Nenhum erro de console. O script da medalha não é baixado antes de rolar até perto da seção.
  - A medalha aparece inteira, sem cobrir o título nem os botões. No celular ela tem 176 px; no computador, 272 px.
  - Seis quadros seguidos do giro conferidos: o verso mostra o monograma no sentido certo (não espelhado), e de perfil aparece o aro.
  - Com movimento reduzido, a medalha fica parada, num ângulo que mostra o relevo.
  - Testes do projeto: 66 passaram.
- **Problema achado no teste e corrigido:** em alguns ângulos o mármore mostrava uma mancha branca grande, o reflexo do verniz. O verniz ficou mais fraco e mais fosco, e o fundo do mármore um tom mais escuro. Nos quadros seguintes a mancha não voltou.
- **TESTAR no site publicado** (commit `d774fb0`, no ar em cerca de 80 s): o mesmo teste em https://mfv.edivaldodev.online nas três situações. Nenhum erro de console, a medalha pronta em todas, e o script só é pedido depois da rolagem. Ele chega com compressão brotli: 152 KB transferidos.
- **DECIDIR:** mantido.

## Conclusão

A A2 cumpre o guia:
- O site evoluiu sem perder páginas: as 5 páginas da A1 continuam, mais Termos e Privacidade.
- A Home foi reescrita para comunicar valor, e cada página tem uma imagem nova gerada com IA.
- O vídeo da hero tem 7,8 s e é controlado pela rolagem nos dois sentidos, no computador e no celular.
- A chamada final ganhou uma medalha 3D com o monograma, que só é carregada quando a seção se aproxima.
- A identidade visual é uma só em todas as páginas.
- O site publicado no Render passou nos mesmos testes do site local.

Ficam as três pendências acima. Nenhuma impede a navegação.
