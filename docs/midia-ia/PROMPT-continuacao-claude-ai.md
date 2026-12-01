Você vai continuar um trabalho que começou em outra conversa, com o Claude Code. Você não viu nada dela, então abaixo está tudo o que importa: o projeto, a aula, o que já foi feito e por quê, e a sua tarefa. Use o Chrome (Claude in Chrome). Não precisa pedir autorização para cada clique no Google Flow nem no ChatGPT.

## 1. O projeto

- É o site da MFV Advocacia (Melo Fernandes & Vasconcelos — Advogados Associados), escritório de advocacia em Sousa, Paraíba, fundado em 2015 pelos sócios Bárbara de Melo Fernandes e Higor Vasconcelos de Almeida. O site é público e já está no ar; o código fica num repositório no GitHub, e quem mexe nele é o Claude Code, não você.
- Visual do site: fundo escuro ("palco" preto obsidiana), dourado do logotipo, títulos em Cormorant Garamond e texto em Inter, estilo sóbrio e premium. Paleta: preto #0b0b0c, grafite #161617, ouro #ac8c54, ouro claro #c8a674, champanhe #e3c79d, marfim #f5f5f7.
- Regra de integridade do site: só entra o que tem fonte real. Por causa do Provimento 205/2021 da OAB, nada de depoimentos, resultados de processos, preços ou comparações, e nenhuma pessoa inventada como se fosse da equipe.
- Fotos reais do escritório que existem no projeto: a fachada (painel de mármore preto com veios brancos, moldura dourada, monograma MFV e o nome em letras de metal dourado: MELO FERNANDES / & VASCONCELOS / ADVOCACIA), a equipe na sala de reuniões (quatro pessoas; parede de madeira escura, lustre de anéis dourados, TV com o logotipo, mesa clara, cadeiras pretas, janela com moldura de mármore) e a foto dos sócios.

## 2. A aula (o que o professor pede)

É a disciplina de Desenvolvimento de Aplicações Web do IFPB Sousa, com o professor Jefferson. A próxima avaliação (2 de dezembro) é "Evolução visual e multimídia de uma aplicação Web publicada". As duas últimas aulas ensinaram:

- **Imagens profissionais com IA.** Todo prompt cobre os 7 princípios, nesta ordem: 1) sujeito, 2) ação, 3) estilo, 4) cenário, 5) cores e luz (temperatura, fonte, direção e qualidade da luz), 6) enquadramento (plano, ângulo, lente, profundidade de campo) e 7) atmosfera. Quanto mais detalhe, menos a IA escolhe sozinha. Os três casos da aula foram: imagem para a hero, foto de produto e mockup de aplicativo no iPhone para mostrar ao cliente.
- **Vídeo generativo para a hero.** O fluxo do professor: foto real do produto → o ChatGPT escreve o prompt → o Google Flow gera o quadro inicial e o quadro final a partir da foto → o ChatGPT escreve o prompt da transição → o Veo 3.1 (dentro do Flow) gera o vídeo entre os dois quadros → no site, a rolagem controla o vídeo, que avança quando se rola para baixo e volta quando se rola para cima, como nas páginas de produto da Apple. No exemplo da aula o produto era uma caneta do IF; **a caneta é só o exemplo do método, não o assunto do nosso site.**

## 3. O que já foi feito (29 e 30 de novembro)

Tudo no projeto do Google Flow "nov. 29 - 12:26": https://flow.google.com/project/3f5273a4-ffcf-406f-bb67-562dc54f1211

1. **Um erro já corrigido.** A primeira tentativa copiou o exemplo da aula e gerou imagens de uma caneta-tinteiro preta e dourada (quatro imagens no Flow). O usuário corrigiu: o assunto tem que ser o escritório. Ignore essas imagens e não as apague.
2. **Assunto escolhido pelo usuário: a fachada.** A foto real da fachada foi enviada ao ChatGPT, na conversa "Prompts para vídeo hero" (https://chatgpt.com/c/6b0c42ca-a74c-83e9-8708-4901fa7ae07f). Lá o ChatGPT escreveu, com os 7 princípios, os prompts A a G (os de F e G estão na seção 5).
3. **Quadros do vídeo (Nano Banana Pro, 16:9), com a foto real como referência:**
   - A, quadro inicial: o letreiro inteiro ao anoitecer, iluminado por três spots quentes. No Flow: "Photographed office facade sign". As letras foram conferidas com zoom e estão certas.
   - B, quadro final: close do monograma MFV dourado no mármore. No Flow: "Monogram on marble facade".
4. **Vídeo da hero (Veo 3.1 Quality, 8 s, 100 créditos):** aproximação lenta e contínua do letreiro inteiro até o monograma, sem cortes. As letras foram conferidas ao longo de todo o vídeo.
5. **Versão vertical para celular:** quadro A vertical ("MFV Advocacia facade sign"), quadro B vertical ("Golden monogram vertical dolly f…") e o vídeo vertical, também com Veo 3.1 Quality (mais 100 créditos).
6. **Imagens das páginas internas (Nano Banana Pro, 16:9), sem pessoas e sem texto, com os objetos no terço direito e o lado esquerdo escuro, onde fica o título:**
   - Página Áreas de atuação: "Legal folders resting on desk" (pastas marfim amarradas com fita, luminária de latão, mesa de mármore escuro), a que o usuário marcou como favorita.
   - Página Artigos: "Books resting on desk", a versão com o livro aberto à direita.
   - Página O escritório: usa o quadro B (o monograma).
7. **No site (feito pelo Claude Code):**
   - O vídeo entrou no topo da Home, no lugar da foto da equipe, que desceu para a seção da história dos sócios.
   - A rolagem leva o vídeo para a frente e para trás; no celular entra a versão vertical.
   - Áreas, Artigos e O escritório ganharam a imagem de fundo no topo.
   - Os testes do site passaram e a rolagem foi conferida no computador e no celular.
   - Todos os prompts usados estão registrados no repositório, em `docs/midia-ia/prompts.md`, para o professor.
8. **A skill do Gemini.** O usuário tem no Gemini a habilidade "ai-studio-image", feita para fotos realistas de pessoas (estilo influencer ou educacional). Ela não entrou aqui porque nenhuma imagem do site pode ter pessoas; os prompts são todos do ChatGPT.

## 4. Decisões que valem daqui para frente

- **Quem escreve os prompts de imagem é o ChatGPT, como na aula.** Cole o texto dele como está, sem reescrever. Se um resultado sair errado e o prompt precisar mudar, peça a correção ao ChatGPT na mesma conversa ("Prompts para vídeo hero") e use o que ele devolver.
- **O assunto vem das fotos reais do escritório.** Exemplo de aula é método, não conteúdo.
- **Nenhuma pessoa nem mão nas imagens.** Também nada de texto inventado, balança, martelo de juiz ou estátua. Nunca altere ou invente rostos da equipe real.
- **Confira com zoom antes de escolher.** A IA costuma deformar letras e logotipos. Entre as duas versões, escolha a mais fiel à foto real, não a mais bonita.
- **Não gere vídeo.** Cada um custa 100 créditos, e os vídeos já estão prontos. Imagens podem. Antes de começar, veja os créditos em "Detalhes da conta" (eram cerca de 850).

## 5. Sua tarefa: 2 imagens

Os dois arquivos de entrada já estão no projeto do Flow, em "Envios" (e no topo de "Todas as mídias"): `hero-equipe-desktop.webp` (a foto real da sala de reuniões, com as 4 pessoas) e `tela-home-celular.png` (uma captura da Home do site no celular). Não precisa enviar de novo: anexe direto da lista, pelo "+" da caixa de comando → escolher o arquivo → "Incluir no comando".

**F — topo da página Contato.** Envie a foto da sala de reuniões para o Flow e use o prompt do ChatGPT, que pede a mesma sala sem as 4 pessoas. É a sala real do escritório, então nada pode mudar além da remoção. A foto original é mais larga que 16:9: é normal o resultado cortar um pouco das laterais, desde que a TV com o logotipo, o lustre e a mesa fiquem inteiros.

```text
Generate with Nano Banana Pro, 16:9, 2 outputs, using the attached meeting-room photo. Use this prompt exactly: Edit the uploaded real MFV Advocacia meeting-room photograph. Remove all four people completely while preserving the original room with maximum photographic fidelity. SUBJECT: The original empty meeting room, preserving its dark wooden wall, golden ring chandelier, television with the existing MFV logo, light meeting table, black chairs and marble-framed window. ACTION: Remove the four people and naturally reconstruct every previously obscured background area. STYLE: Photorealistic architectural interior photography, seamless professional photo retouching, no visual evidence of editing. SETTING: Exactly the same real meeting room. Do not redesign, rearrange, modernize or replace any furniture, materials, lighting fixtures or architectural elements. COLORS AND LIGHT: Preserve the original warm wood tones, black furniture, golden chandelier, ivory surfaces and natural window light. Maintain the original exposure and realistic soft shadows. FRAMING: Preserve the exact original 16:9 composition, camera angle, perspective, crop, focal length and depth of field. Keep the television, chandelier, table, chairs and window in their original positions. ATMOSPHERE: Professional, welcoming, discreet, trustworthy and sophisticated. CRITICAL EDITING INSTRUCTIONS: Remove all four individuals, including their reflections and shadows. Reconstruct the wooden wall, chairs, table and other occluded surfaces naturally. Preserve the existing television screen and its original logo without changing or inventing its content. Maintain realistic textures, reflections and natural imperfections. The result must look like an authentic photograph taken in the same room when nobody was present. Negative prompt: People, faces, hands, human reflections, human shadows, duplicated chairs, missing furniture, changed chandelier, redesigned room, altered television logo, invented text, distorted architecture, artificial textures, CGI, 3D render, excessive sharpening, inconsistent lighting, watermarks.
```

**G — mockup para a apresentação** (o terceiro caso da aula: mockup de interface para mostrar ao cliente). Envie a captura do site e use o prompt do ChatGPT, que pede o iPhone exibindo exatamente essa tela. Essa imagem não vai para o site: serve para a apresentação ao professor.

```text
Generate with Nano Banana Pro, 16:9, 2 outputs, using the attached website screenshot. Use this prompt exactly: Create a premium photorealistic website presentation mockup using the uploaded MFV Advocacia website screenshot as the EXACT screen-content reference. SUBJECT: A single Apple iPhone 15 Pro in natural titanium, displaying the supplied MFV Advocacia website screenshot. ACTION: The phone floats subtly above a dark marble surface, captured in a refined static product-photography composition. STYLE: High-end commercial product photography, luxury editorial presentation, realistic technology advertising aesthetics. SETTING: Minimalist obsidian-black studio environment with a dark marble surface and discreet natural veins. No additional products or decorations. COLORS AND LIGHT: Exact palette #0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d, #f5f5f7. Warm 3200K studio key light from the upper-left, soft golden rim lighting, natural shadows and subtle titanium reflections. FRAMING: 16:9 horizontal composition, three-quarter front view, 85mm product lens, phone positioned in the central third, entire device visible, realistic perspective and selective focus. ATMOSPHERE: Sophisticated, trustworthy, minimal, premium and professionally designed without ostentation. SCREEN ACCURACY IS CRITICAL: Reproduce the supplied screenshot pixel-faithfully within the phone display. Preserve the exact layout, typography, colors, logo, proportions and all visible interface elements. Do not redesign, rewrite, translate or invent website content. Realistic titanium microtexture, subtle micro-scratches, physically accurate glass reflections, organic contact shadows and natural photographic depth. No CGI appearance. Negative prompt: Wrong phone model, incorrect titanium color, distorted phone, invented interface, altered screenshot, misspelled text, changed logo, duplicated phone, extra devices, hands, people, excessive reflections, floating artifacts, CGI, 3D render appearance, excessive gold, clutter, watermarks.
```

A primeira frase de cada prompt ("Generate with Nano Banana Pro, 16:9, 2 outputs…") é só a instrução para o agente do Flow; o resto é o texto do ChatGPT.

## 6. Como o Flow se comporta (já testado)

1. Para cada pedido, abra uma sessão nova do agente: "Abrir histórico de sessões" → "Criar nova sessão". Com uma geração em andamento, a sessão não aceita outro pedido.
2. As configurações do agente já estão certas: imagens com Nano Banana Pro, 16:9, 2 saídas; "Confirmar antes de gerar: Sempre".
3. Enviar arquivo: "+" do topo → "Enviar" (ou o "+" da caixa de comando → "Fazer upload de mídia"). O Flow pergunta "Direitos de uso desta imagem": pode clicar em "Concordo", porque as duas imagens são do próprio escritório.
4. Anexar ao pedido: "+" da caixa de comando → escolher a imagem na lista → "Incluir no comando". Confira a miniatura na caixa antes de enviar.
5. Colar o prompt numa linha só: uma quebra de linha no fim envia a mensagem sozinha.
6. Baixar: abra a imagem → "Baixar mídia" → "2K Aprimorada". O arquivo vai para a pasta Downloads com o nome que o Flow deu.
7. Antes de escolher, amplie e confira: em F, a sala tem que ser a mesma (lustre, TV com o logotipo, cadeiras, janela) e sem sobra de pessoa; em G, os textos da tela têm que estar legíveis e iguais à captura.

## 7. O que me devolver

Uma lista curta com, para F e G:
- as duas versões geradas;
- qual você escolheu e por quê (uma linha);
- o nome exato do arquivo baixado na pasta Downloads;
- se o ChatGPT corrigiu algum prompt, o texto novo.

Não mexa no código do site nem no GitHub: o Claude Code coloca as imagens no site e atualiza a documentação.
