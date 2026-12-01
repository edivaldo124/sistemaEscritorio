# Design System da A2 — MFV Advocacia

> **Etapa 4 do guia da A2.** Identifica as referências de design usadas no projeto e o que foi aplicado de cada uma. As regras completas, com os tokens, estão no [design-system.md](design-system.md). O texto original dele continua intacto (há um teste que confere), e as mudanças estão nas extensões datadas no fim do arquivo.

## Referências usadas

| Referência | De onde | O que foi aproveitado |
|---|---|---|
| **Design System do professor** — **[preencher: quais dos arquivos `design_system1.html` a `design_system6.html`]** | Arquivos disponibilizados pelo professor para a A2 | **[preencher: elementos aproveitados]** |
| **Legora — Style Reference** (o [design-system.md](design-system.md) da A1) | Referência editorial de um escritório jurídico, entregue na A1 | Tipografia display em serifa leve com tracking negativo; corpo em sans humanista; muito espaço; uma foto cinematográfica por página; botão sólido como única peça de alto contraste; linhas finas no lugar de sombra |
| **Linguagem Apple Design** (extensão de 06/11) | Páginas de produto da apple.com | Palco escuro alternado com faixas claras; botão em pílula; vídeo controlado pela rolagem, como nas páginas de produto; profundidade 3D com CSS (`perspective` + `translateZ`) no palco e nas fotos, e um objeto 3D de verdade (Three.js) só na chamada final da Home |
| **Padrão Framerate** (extensão de 10/11) | Templates de landing page cinematográfica | Hero fixo durante a rolagem ("trilho"), manchetes que trocam com o progresso, medidor de 00 a 100 e tela de abertura |

## Elementos aplicados, um por um

| Elemento | Como está no site |
|---|---|
| **Tipografia** | Títulos em **Cormorant Garamond** 300 (serifa leve, de 48 a 128 px), corpo e interface em **Inter**. As fontes ficam no próprio site (`static/fonts/`), sem Google Fonts. |
| **Cores** | Palco obsidiana `#0b0b0c` com texto marfim `#f5f5f7`. Faixas de leitura em papel `#fefefc` e marfim. O ouro do logotipo (`#ac8c54`, `#c8a674`, `#e3c79d`) marca só a ação principal, os números, o foco e o monograma. A mesma paleta entrou nos prompts de imagem e de vídeo. |
| **Hierarquia** | Um `h1` por página. Rótulo pequeno em caixa alta acima do título, título grande em serifa e subtítulo curto em sans. Na Home, a hierarquia acompanha a rolagem: nome do escritório, depois três manchetes. |
| **Espaçamentos** | Escala de 4 a 160 px em tokens (`--espaco-*`). As seções usam um intervalo fixo (`--intervalo-secao`), e o conteúdo fica num contêiner de largura máxima. |
| **Botões** | Pílula com 44 px de altura mínima. **Um principal por tela**, em ouro ("Falar pelo WhatsApp"); o secundário vai em contorno. |
| **Cards** | Fotos em cartão com raio de 20 px: a equipe e a fachada na Home, os sócios em O escritório. Inclinam em 3D até 10° com o ponteiro, com um brilho dourado que segue o mouse. |
| **Tabelas e listas** | Índice editorial de áreas na Home (nome, resumo e seta), lista das oito áreas, canais de contato em linhas separadas por fio fino e lista de artigos com data. |
| **Animações** | Vídeo da hero controlado pela rolagem (o parallax pedido na etapa 5). Painel que se endireita, palavras que acendem ao rolar e títulos que sobem ao entrar. Na chamada final, a medalha com o monograma gira devagar, ganha impulso com a rolagem e inclina com o mouse. Com `prefers-reduced-motion`, tudo para, e a medalha vira uma imagem parada. |
| **Efeitos** | Véus de obsidiana sobre fotos e vídeo, medidos para manter o texto acima de 4,5:1. Partículas douradas em profundidades diferentes no palco. Cabeçalho translúcido com `backdrop-filter`. |
| **Tratamento de imagens** | Uma imagem 16:9 por página, em WebP de 1376 px e 800 px, com os objetos no terço direito e o lado esquerdo escuro para o título. No celular, a foto do topo vira uma faixa acima do texto. As imagens são decorativas (`alt=""`) e ficam dentro da paleta. |

## O que a A2 acrescentou ao design

- **Chamada final da Home com foto** (`.secao--com-foto`): a sala de reuniões pronta para a consulta fica atrás de "Fale com a MFV.". Um véu radial, mais escuro no centro, mantém o título e os botões centralizados legíveis. Contraste medido no pior ponto do fundo: 13,7:1 no título, 9,4:1 no texto e 9,0:1 no botão em contorno, em 1440 px. A 390 e 360 px, de 7,6:1 a 12,9:1.
- **Medalha 3D na chamada final da Home** (`.medalha`, acima de "Fale com a MFV."): o monograma da MFV em ouro, em relevo com chanfro, sobre um disco de mármore preto com aro dourado. São os materiais do letreiro da fachada, o mesmo assunto do vídeo da hero. O contorno do monograma foi traçado do próprio arquivo do logotipo (`monograma-mfv.webp`), sem redesenhar nada. Feita com Three.js (fonte em `fontes-js/medalha-3d.js`). O script, de cerca de 150 KB comprimido, só é baixado quando a seção chega perto da tela, e fora dela nada é desenhado. Sem WebGL ou sem JavaScript, fica o monograma plano em ouro. A medalha é decorativa (`aria-hidden`) e fica acima do título, não atrás do texto: as medidas de contraste do item anterior continuam valendo. O giro é lento, cerca de uma volta a cada 13 s, para manter a sobriedade que a publicidade da advocacia exige.
- **Topo de O escritório** com imagem própria (o lustre da sala), no mesmo tratamento das outras páginas internas.
- **Manchetes da Home** reescritas com no máximo duas linhas de cerca de 15 letras, o limite do título de 12ch.

## Consistência

A identidade é uma só em todas as páginas: o mesmo palco escuro com ouro no topo, as mesmas faixas claras de leitura, os mesmos botões e o mesmo rodapé, com os sócios e a OAB. As referências se somam: a Legora dá a voz editorial, a linguagem Apple dá o palco e o vídeo, e o padrão Framerate dá o ritmo da Home. A Home abre e fecha no mesmo objeto: o vídeo começa na fachada e termina no monograma, e a página termina com a medalha desse monograma.
