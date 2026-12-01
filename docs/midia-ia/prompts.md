# Imagens e vídeo gerados com IA — prompts usados

Método da aula (Prof. Jefferson, IFPB Sousa): prompts escritos com os 7 princípios — **sujeito, ação, estilo, cenário, cores e luz, enquadramento e atmosfera** —, montados no ChatGPT e gerados no Google Flow (Nano Banana Pro para imagens, Veo 3.1 Quality para vídeo). O vídeo segue o fluxo dos slides: foto real → quadro inicial e final gerados a partir dela → o Veo anima a passagem → a rolagem controla o vídeo (como nas páginas de produto da Apple).

Regras que valem para todos os prompts: nada de pessoas, mãos, texto inventado, balança, martelo ou estátua (Provimento 205/2021 da OAB e regra de integridade do projeto); paleta do site (#0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d, #f5f5f7); o assunto vem das fotos reais do escritório, não do exemplo da aula.

Os prompts A a G foram escritos pelo ChatGPT (conversa "Prompts para vídeo hero") e colados sem alteração no Flow. Os prompts H e I (01/12/2026) foram escritos pelo Claude Code no mesmo formato, com os 7 princípios. A primeira frase de cada prompt ("Generate with Nano Banana Pro, 16:9, 2 outputs…") é a instrução para o agente do Flow; o resto é o prompt da imagem.

## Resumo: uma imagem por página, mais os dois quadros do vídeo (Avaliação 2)

| Página | Arquivo no site (`static/img/`) | Finalidade | Prompt |
|---|---|---|---|
| Início | `inicio-consulta.webp` e `-800.webp`, fundo da chamada final "Fale com a MFV." | Mostrar a sala pronta para receber quem chega, logo antes do botão de contato: um convite, sem pressão | H |
| Áreas de atuação | `pagina-areas.webp` e `-800.webp`, topo | Organização e cuidado com o caso: pastas e papéis em ordem | D |
| O escritório | `pagina-escritorio.webp` e `-800.webp`, topo | A atmosfera da sede: o lustre dourado da sala de reuniões real | I |
| Artigos | `pagina-artigos.webp` e `-800.webp`, topo | Leitura e estudo: livros sobre a mesa | E |
| Contato | `pagina-contato.webp` e `-800.webp`, topo | O lugar onde o visitante vai ser atendido: a sala de reuniões real, vazia | F |
| Quadros do vídeo | `frame-inicial.jpg` e `frame-final.jpg` | Entrada do vídeo da hero | A e B |

São 5 imagens distintas para as 5 páginas, mais os 2 quadros. A Home tem ainda o vídeo controlado pela rolagem (C, e a seção "Vídeo da hero" no fim deste arquivo).

As imagens das páginas são decorativas (`alt=""` e `aria-hidden`). Elas foram baixadas do Flow em "2K Aprimorada" (2752 × 1536) e convertidas para WebP de 1376 px e de 800 px (celular), com 16 a 70 KB cada. Os quadros ficaram em JPEG de 1920 px, só como registro: o site carrega o vídeo e o pôster.

O guia da A2 mostra uma pasta `assets/`. Neste projeto, que é um site Flask, a pasta de mídias publicada é `static/`: as imagens ficam em `static/img/` e os vídeos em `static/video/`. O guia diz que a estrutura é ilustrativa.

## A — quadro inicial do vídeo (16:9)

- Modelo e referência: Nano Banana Pro, referência: foto real da fachada
- Arquivo: `static/img/frame-inicial.jpg` (o quadro como saiu do Flow, 1920 px). No site aparece como pôster do vídeo (`static/img/hero-fachada-poster.webp`) e na prévia de link (`static/img/compartilhar-mfv.jpg`)

```text
Create a photorealistic architectural photograph using the uploaded real office facade as a STRICT visual reference.

SUBJECT: The complete original MFV Advocacia exterior sign, preserving the exact MFV monogram, black marble panel, white natural veins, gold frame and metallic lettering: "MELO FERNANDES & VASCONCELOS" and "ADVOCACIA". Preserve every letter exactly as photographed.

ACTION: No movement. The sign is presented clearly and prominently at dusk.

STYLE: Premium architectural editorial photography, realistic materials, authentic photographic detail, no CGI.

SETTING: The actual building facade in the reference photograph. Front-facing, centered composition. Darken the surroundings naturally, without inventing architectural elements or changing the building.

COLORS AND LIGHT: Exact palette #0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d, #f5f5f7. Warm 3200K architectural lighting from above, softly illuminating the gold lettering and marble. Natural shadows, restrained highlights.

FRAMING: 16:9, straight-on frontal perspective, medium-wide architectural shot, corrected vertical lines, 50mm lens, sharp entire sign. Keep the sign within the central third and preserve a clean dark lower third.

ATMOSPHERE: Serious, trustworthy, sophisticated, institutional, premium without ostentation.

Preserve the original sign lettering as immutable reference content. Do not redraw, reinterpret, replace or deform any character. Maintain authentic marble veins, real metal reflections, subtle surface imperfections and natural light falloff.

Negative prompt: Misspelled text, altered lettering, distorted logo, redesigned monogram, invented architecture, added decorations, people, vehicles, excessive gold glow, CGI, 3D render, artificial marble, oversaturation, lens flare, legal clichés, watermarks, extra signage.
```

## B — quadro final do vídeo (16:9)

- Modelo e referência: Nano Banana Pro, referência: o quadro A escolhido
- Arquivo: `static/img/frame-final.jpg` (o quadro como saiu do Flow, 1920 px). Até 30/11 também era o topo de O escritório; desde 01/12 aquela página tem imagem própria (I)

```text
Create an ultra-photorealistic macro architectural photograph using the uploaded MFV Advocacia facade as the exact material and design reference.

SUBJECT: The original golden MFV monogram mounted on the original black marble facade. Preserve its exact geometry, proportions, edges and brushed-metal finish.

ACTION: Completely static architectural detail, emphasizing the physical craftsmanship of the metal emblem.

STYLE: Luxury editorial macro photography, authentic architectural material study, natural photographic realism.

SETTING: The original black marble panel with its real white mineral veins. No invented patterns or additional objects.

COLORS AND LIGHT: Palette #0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d. Warm 3200K grazing light from the upper-left, revealing brushed gold grain, marble texture and organic shadows. Controlled highlights and realistic reflections.

FRAMING: 16:9, tight macro close-up, straight frontal angle on the same camera axis as the reference, 100mm macro lens, selective focus on the entire monogram. Position the emblem in the upper-central area. Keep the entire lower third dark, clean and exclusively filled with black marble.

ATMOSPHERE: Precise, discreet, authoritative, sophisticated and timeless.

Preserve the actual emblem from the reference. Show authentic micro-scratches on the metal, subtle marble imperfections, natural light falloff and physically accurate reflections. No artificial 3D appearance.

Negative prompt: Redesigned monogram, incorrect geometry, altered gold color, invented lettering, extra logos, plastic metal, chrome, excessive shine, artificial marble veins, CGI, 3D render, glowing edges, people, text overlays, clutter, watermarks.
```

## C — vídeo da hero (16:9, 8 s)

- Modelo e referência: Veo 3.1 Quality, quadro inicial A e final B
- Arquivo no site: `static/video/hero-fachada.mp4`

```text
Create an 8-second continuous cinematic architectural video using reference A as the exact opening frame and reference B as the exact final frame.

SUBJECT: The real MFV Advocacia facade, its original black marble sign, golden frame, exact metallic lettering and golden MFV monogram.

ACTION: A slow, perfectly continuous forward dolly-in, beginning with the complete facade sign and gradually approaching the original MFV monogram until it fills the final composition.

STYLE: Photorealistic premium architectural cinematography, professional commercial camera movement, authentic material detail.

SETTING: The exact building facade from the reference images. Preserve the original architecture, marble, lettering and emblem throughout.

COLORS AND LIGHT: #0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d, #f5f5f7. Constant warm 3200K architectural lighting, soft natural shadows and realistic gold reflections. Absolutely no flickering or exposure changes.

FRAMING: 16:9, frontal perspective, 50mm gradually transitioning to macro-like framing. Keep the monogram centered. The movement must be linear, slow and constant, with no camera rotation or sudden focus changes.

ATMOSPHERE: Institutional, precise, sophisticated, trustworthy and understated.

TIMELINE: 0–2s complete facade; 2–5s gradual forward movement toward the sign; 5–8s close-up of the golden MFV monogram, matching reference B.

CRITICAL: One uninterrupted shot, no cuts, no dissolves, no flashes, no transitions. Constant linear movement from beginning to end. No acceleration, deceleration or sudden stops. Preserve exact lettering without morphing. The video must remain visually coherent when played backward frame by frame for scroll-controlled website playback.

Natural reflections, real marble texture, subtle metal imperfections and organic shadows. No CGI appearance.

Negative prompt: Cuts, transitions, dissolves, flashes, flickering, speed ramps, sudden stops, camera shake, camera rotation, warped architecture, changing lettering, morphing logo, duplicated objects, artificial reflections, CGI, 3D render, people, vehicles, watermarks.
```

## A vertical — quadro inicial (9:16)

- Modelo e referência: Nano Banana Pro, referência: o quadro A
- Arquivo: não baixado; está no Flow ("MFV Advocacia facade sign") e foi o quadro inicial do vídeo em pé

```text
Generate with Nano Banana Pro, 9:16 vertical, 2 outputs. Use the attached image (the MFV Advocacia facade sign at dusk) as the strict reference and recompose it as a vertical frame. SUBJECT: the identical facade sign: same golden MFV monogram, same metal lettering MELO FERNANDES / & VASCONCELOS / ADVOCACIA, same gold frame, same black marble with white veins. Preserve every letter exactly; do not redraw any character. ACTION: completely static. STYLE: the same photorealistic architectural photography, no CGI. SETTING: the same facade; extend it naturally above (white tile wall, hanging plants, the warm ceiling spotlights) and below (more black marble fading into darkness), without inventing new objects or signs. COLORS AND LIGHT: identical warm 3200K spotlights from above, palette #0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d; natural shadows. FRAMING: 9:16 vertical, straight frontal view on the same camera axis, the whole sign visible and centered horizontally with margin on both sides, sign in the middle band of the frame, lower third dark black marble. ATMOSPHERE: sober, trustworthy, precise, premium without ostentation. Negative prompt: misspelled text, altered lettering, distorted logo, redesigned monogram, extra signage, invented architecture, people, vehicles, CGI, 3D render, oversaturation, watermarks.
```

## B vertical — quadro final (9:16)

- Modelo e referência: Nano Banana Pro, referências: A vertical e B
- Arquivo: não baixado; está no Flow ("Golden monogram vertical dolly f…") e foi o quadro final do vídeo em pé

```text
Create the vertical LAST frame of the forward dolly-in: the identical golden MFV monogram from both references, same geometry, brushed-metal finish, black marble with white veins and three warm spotlights above. Completely static. Photorealistic editorial macro photography, no CGI. Same marble panel, nothing added. Warm 3200K spotlights from above, palette #0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d. 9:16 vertical, straight frontal view, whole monogram centered with margin, upper-middle of the frame; the lower 40 percent only dark marble, clean for white headlines. Precise, discreet, authoritative, timeless. Negative prompt: redesigned monogram, cropped monogram, invented lettering, extra logos, chrome, plastic metal, glowing edges, people, CGI, 3D render, watermarks.
```

## C vertical — vídeo da hero no celular (9:16, 8 s)

- Modelo e referência: Veo 3.1 Quality, quadro inicial A vertical e final B vertical
- Arquivo no site: `static/video/hero-fachada-vertical.mp4`

```text
Generate ONE video with Veo 3.1 - Quality, 9:16 vertical, 1 output, 8 seconds, no audio. Frames to video: the first attached image (vertical MFV Advocacia facade sign) is reference A, the exact FIRST frame; the second attached image (vertical golden monogram close-up) is reference B, the exact LAST frame. Use this prompt: Create an 8-second continuous cinematic architectural video using reference A as the exact opening frame and reference B as the exact final frame. SUBJECT: The real MFV Advocacia facade, its original black marble sign, golden frame, exact metallic lettering and golden MFV monogram. ACTION: A slow, perfectly continuous forward dolly-in, beginning with the complete facade sign and gradually approaching the original MFV monogram until it fills the final composition. STYLE: Photorealistic premium architectural cinematography, professional commercial camera movement, authentic material detail. SETTING: The exact building facade from the reference images. Preserve the original architecture, marble, lettering and emblem throughout. COLORS AND LIGHT: #0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d, #f5f5f7. Constant warm 3200K architectural lighting, soft natural shadows and realistic gold reflections. Absolutely no flickering or exposure changes. FRAMING: 9:16 vertical, frontal perspective, 50mm gradually transitioning to macro-like framing. Keep the monogram centered. The movement must be linear, slow and constant, with no camera rotation or sudden focus changes. ATMOSPHERE: Institutional, precise, sophisticated, trustworthy and understated. TIMELINE: 0–2s complete facade; 2–5s gradual forward movement toward the sign; 5–8s close-up of the golden MFV monogram, matching reference B. CRITICAL: One uninterrupted shot, no cuts, no dissolves, no flashes, no transitions. Constant linear movement from beginning to end. No acceleration, deceleration or sudden stops. Preserve exact lettering without morphing. The video must remain visually coherent when played backward frame by frame for scroll-controlled website playback. Natural reflections, real marble texture, subtle metal imperfections and organic shadows. No CGI appearance. Negative prompt: Cuts, transitions, dissolves, flashes, flickering, speed ramps, sudden stops, camera shake, camera rotation, warped architecture, changing lettering, morphing logo, duplicated objects, artificial reflections, CGI, 3D render, people, vehicles, watermarks.
```

## D — topo da página Áreas de atuação (16:9)

- Modelo e referência: Nano Banana Pro, sem referência
- Arquivo no site: `static/img/pagina-areas.webp e -800`

```text
Generate with Nano Banana Pro, 16:9, 2 outputs, no reference image. Use this prompt: Create an ultra-photorealistic editorial still life for the Areas of Practice page of MFV Advocacia. SUBJECT: A carefully arranged collection of premium ivory legal folders and thick documents, stacked with elegant fabric ribbons, representing professional organization and legal expertise. ACTION: Completely static still life, with the folders naturally resting on the desk. STYLE: Sophisticated luxury editorial photography, minimalist institutional art direction, realistic photographic materials. SETTING: A dark graphite marble desk in a discreet contemporary law office. A refined brass desk lamp is positioned to one side. COLORS AND LIGHT: Strict palette #0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d, #f5f5f7. Warm 3200K lateral light from the left, soft organic shadows, restrained brass reflections and realistic ivory paper tones. FRAMING: 16:9, medium close-up, slightly elevated three-quarter angle, 50mm lens, selective focus. Place all objects in the RIGHT third of the frame; keep the left half and the center dark, clean and visually calm, because a left-aligned white page title sits over them. ATMOSPHERE: Organized, serious, precise, trustworthy, premium without ostentation. Show realistic cotton-paper fibers, subtle worn edges, natural fabric texture, authentic marble veins, tiny material imperfections and physically accurate reflections. No artificial 3D appearance. No readable text anywhere. Negative prompt: People, hands, readable documents, text, letters, numbers, logos, excessive folders, clutter, colorful objects, bright center, artificial marble, plastic textures, CGI, 3D render, excessive gold, legal clichés, scales, gavels, statues, watermarks.
```

## E — topo da página Artigos (16:9)

- Modelo e referência: Nano Banana Pro, sem referência
- Arquivo no site: `static/img/pagina-artigos.webp e -800`

```text
Generate with Nano Banana Pro, 16:9, 2 outputs, no reference image. Use this prompt: Create an ultra-photorealistic editorial photograph for the Articles and Insights page of MFV Advocacia. SUBJECT: A small collection of elegant dark-bound hardcover books and one naturally open book, featuring completely blank, texture-only pages without readable content. ACTION: A quiet, static reading arrangement, with the open book resting naturally on the desk. STYLE: Premium literary editorial photography, cinematic still life, minimalist professional art direction. SETTING: A dark natural wood desk in a refined contemporary office. Additional dark books sit subtly in the background. COLORS AND LIGHT: Exact palette #0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d, #f5f5f7. Warm 3000K reading light from the upper-left, soft natural shadows, gentle highlights on the paper and leather-like bindings. FRAMING: 16:9, close-up three-quarter angle, 85mm lens, shallow natural depth of field, softly blurred background. Place all objects in the RIGHT third of the frame; keep the left half and the center dark, clean and visually calm, because a left-aligned white page title sits over them. ATMOSPHERE: Intellectual, discreet, authoritative, contemplative and sophisticated. Authentic wood grain, subtle bookbinding imperfections, realistic paper fibers, natural page curvature, physically accurate shadows and reflections. Real photography, never CGI. No readable text. Negative prompt: Readable text, letters, numbers, typography, logos, people, hands, colorful books, excessive decorations, bright center, artificial bokeh, plastic textures, CGI, 3D render, excessive gold, legal clichés, scales, gavels, statues, watermarks.
```

## F — topo da página Contato (16:9)

- Modelo e referência: Nano Banana Pro, com a foto real da sala de reuniões anexada (`static/img/hero-equipe-desktop.webp`)
- Quem gerou: o Claude AI (claude.ai), no mesmo projeto do Flow, com as instruções de [PROMPT-continuacao-claude-ai.md](PROMPT-continuacao-claude-ai.md)
- Arquivo no site: `static/img/pagina-contato.webp e -800`
- Escolha: das duas saídas, ficou a que deixa a cadeira da frente onde ela está na foto. A outra pôs as cadeiras numa fileira que a sala não tem.
- Correção feita depois, sem prompt novo: o Flow embaralhou o nome na TV ("MEEU FIRROKINORG E VARTONOHOS"). O monograma e o nome foram recolocados a partir da tela da TV na foto original. Na versão de 1376 px a TV tem o mesmo tamanho nas duas imagens, então a troca não amplia nada. O azul da tela foi igualado ao da imagem gerada sem mudar o dourado das letras.

```text
Generate with Nano Banana Pro, 16:9, 2 outputs, using the attached meeting-room photo. Use this prompt exactly: Edit the uploaded real MFV Advocacia meeting-room photograph. Remove all four people completely while preserving the original room with maximum photographic fidelity. SUBJECT: The original empty meeting room, preserving its dark wooden wall, golden ring chandelier, television with the existing MFV logo, light meeting table, black chairs and marble-framed window. ACTION: Remove the four people and naturally reconstruct every previously obscured background area. STYLE: Photorealistic architectural interior photography, seamless professional photo retouching, no visual evidence of editing. SETTING: Exactly the same real meeting room. Do not redesign, rearrange, modernize or replace any furniture, materials, lighting fixtures or architectural elements. COLORS AND LIGHT: Preserve the original warm wood tones, black furniture, golden chandelier, ivory surfaces and natural window light. Maintain the original exposure and realistic soft shadows. FRAMING: Preserve the exact original 16:9 composition, camera angle, perspective, crop, focal length and depth of field. Keep the television, chandelier, table, chairs and window in their original positions. ATMOSPHERE: Professional, welcoming, discreet, trustworthy and sophisticated. CRITICAL EDITING INSTRUCTIONS: Remove all four individuals, including their reflections and shadows. Reconstruct the wooden wall, chairs, table and other occluded surfaces naturally. Preserve the existing television screen and its original logo without changing or inventing its content. Maintain realistic textures, reflections and natural imperfections. The result must look like an authentic photograph taken in the same room when nobody was present. Negative prompt: People, faces, hands, human reflections, human shadows, duplicated chairs, missing furniture, changed chandelier, redesigned room, altered television logo, invented text, distorted architecture, artificial textures, CGI, 3D render, excessive sharpening, inconsistent lighting, watermarks.
```

## H — chamada final da página Início (16:9)

- Modelo e referência: Nano Banana Pro, com a sala de reuniões real já sem as pessoas (resultado de F, "Remove people from meeting room") anexada como referência de materiais
- Arquivo no site: `static/img/inicio-consulta.webp` (1376 px) e `inicio-consulta-800.webp` (celular), atrás de "Fale com a MFV."
- No Flow: "Meeting table ready for consulta…" (baixado em 2K: `Meeting_table_ready_for_consulta…_f2b14f59_2K.jpg`)
- Escolha: das duas saídas, ficou a que mantém o lustre de três anéis, a mesa oval clara e as cadeiras pretas da sala real. A outra inventou um lustre de um anel só.
- Finalidade: o último passo da Home pede o contato. A mesa posta (pasta, caneta, copo d'água e a cadeira virada para quem chega) diz "a sala está pronta para ouvir você" sem prometer resultado.

```text
Generate with Nano Banana Pro, 16:9, 2 outputs, using the attached empty MFV meeting-room image as the material reference. Use this prompt: Create an ultra-photorealistic editorial photograph for the closing call-to-action of the MFV Advocacia home page. SUBJECT: One end of the light ivory meeting table from the reference room, set for a first consultation: a closed black leather folder, a brass fountain pen resting beside it and a clear glass of water, with one black office chair turned slightly toward the viewer, as if inviting someone to sit. ACTION: Completely static; a quiet room ready to listen. STYLE: Premium architectural interior and still-life photography, natural photographic realism, no CGI. SETTING: The same real MFV meeting room: dark walnut wall panelling, light ivory table, black chairs, and the warm glow of the golden ring chandelier softly out of focus at the top. No new furniture, no television in frame. COLORS AND LIGHT: Palette #0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d, #f5f5f7. Warm 3200K light from the chandelier above, soft natural shadows, gentle brass highlights on the pen. FRAMING: 16:9, eye-level three-quarter view from across the table, 50mm lens, shallow depth of field. Place the table end, the objects and the chair in the RIGHT third of the frame; keep the left half and the center dark and calm, because a left-aligned white title and two buttons sit over them. ATMOSPHERE: Welcoming, discreet, trustworthy, serene. Realistic leather grain, polished table surface, physically accurate reflections. No readable text anywhere. Negative prompt: People, hands, faces, readable documents, text, letters, numbers, logos, television, scales, gavels, statues, laptop, phone, cluttered table, bright center, plastic textures, CGI, 3D render, excessive gold, watermarks.
```

## I — topo da página O escritório (16:9)

- Modelo e referência: Nano Banana Pro, com a mesma sala de reuniões sem as pessoas anexada como referência estrita
- Arquivo no site: `static/img/pagina-escritorio.webp` (1376 px) e `pagina-escritorio-800.webp` (celular)
- No Flow: "Chandelier glowing on wooden wall" (baixado em 2K: `Chandelier_glowing_on_wooden_wall_e8c84531_2K.jpg`)
- Escolha: das duas saídas, ficou a que mostra o anel menor inteiro e deixa a metade esquerda mais escura, onde fica o título. As duas mantiveram os três anéis da sala real.
- Finalidade: a página conta a história da sede. O lustre é o detalhe que identifica a sala de reuniões do escritório e passa acolhimento e cuidado, sem mostrar pessoas.

```text
Generate with Nano Banana Pro, 16:9, 2 outputs, using the attached empty MFV meeting-room image as the strict reference. Use this prompt: Create an ultra-photorealistic architectural detail photograph for the About the Firm page of MFV Advocacia. SUBJECT: The real golden ring chandelier of the MFV meeting room, its three concentric brass rings with warm integrated light, seen against the dark vertical wooden wall panels. Preserve its exact design, number of rings and proportions from the reference. ACTION: Completely static; the rings glow softly. STYLE: Luxury interior-design editorial photography, authentic materials, natural photographic realism, no CGI. SETTING: The same real meeting room: dark walnut wall panelling behind the chandelier; nothing else in focus. Do not invent furniture or objects. COLORS AND LIGHT: Palette #0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d, #f5f5f7. Warm 3000K glow coming from the rings themselves, soft falloff on the wood grain, no harsh highlights. FRAMING: 16:9, slight low angle looking up at the chandelier, 85mm lens, shallow depth of field. Place the chandelier in the RIGHT third of the frame; keep the left half and the center dark and calm, because a left-aligned white page title sits over them. ATMOSPHERE: Refined, welcoming, precise, premium without ostentation. Realistic brushed-brass texture, natural wood grain, physically accurate reflections. No readable text. Negative prompt: People, hands, text, letters, logos, television, redesigned chandelier, extra rings, crystal chandelier, bright center, cluttered background, plastic metal, chrome, CGI, 3D render, oversaturation, watermarks.
```

## G — mockup do celular para a apresentação (16:9)

- Modelo e referência: Nano Banana Pro, com a captura da Home no celular anexada (`docs/midia-ia/tela-home-celular.png`)
- Quem gerou: o Claude AI, no mesmo projeto do Flow
- Arquivo: `docs/midia-ia/mockup-celular-home.jpg` (1920 × 1072). Não vai para o site: é para a apresentação.
- Escolha: o celular inclinado sobre o mármore. Na outra saída, com o celular em pé, o texto pequeno do cabeçalho saiu embaralhado.
- Correção feita depois, sem prompt novo: o Flow escreveu "Felar pelo WhatsApp", "Conhacer o escritório" e "eD" no medidor. Cada letra errada foi trocada por uma letra que o próprio Flow desenhou na mesma palavra: o "a" de "Felar" foi copiado para o lugar do "e", e o "e" de "Conhacer" foi copiado para o lugar do "a". Fonte, ângulo e fundo continuam os da imagem. Os dois zeros do medidor foram redesenhados no tamanho e no traço do que estava ali. O texto miúdo ao lado do logotipo, com uns 4 px de altura, ficou como o Flow fez.

```text
Generate with Nano Banana Pro, 16:9, 2 outputs, using the attached website screenshot. Use this prompt exactly: Create a premium photorealistic website presentation mockup using the uploaded MFV Advocacia website screenshot as the EXACT screen-content reference. SUBJECT: A single Apple iPhone 15 Pro in natural titanium, displaying the supplied MFV Advocacia website screenshot. ACTION: The phone floats subtly above a dark marble surface, captured in a refined static product-photography composition. STYLE: High-end commercial product photography, luxury editorial presentation, realistic technology advertising aesthetics. SETTING: Minimalist obsidian-black studio environment with a dark marble surface and discreet natural veins. No additional products or decorations. COLORS AND LIGHT: Exact palette #0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d, #f5f5f7. Warm 3200K studio key light from the upper-left, soft golden rim lighting, natural shadows and subtle titanium reflections. FRAMING: 16:9 horizontal composition, three-quarter front view, 85mm product lens, phone positioned in the central third, entire device visible, realistic perspective and selective focus. ATMOSPHERE: Sophisticated, trustworthy, minimal, premium and professionally designed without ostentation. SCREEN ACCURACY IS CRITICAL: Reproduce the supplied screenshot pixel-faithfully within the phone display. Preserve the exact layout, typography, colors, logo, proportions and all visible interface elements. Do not redesign, rewrite, translate or invent website content. Realistic titanium microtexture, subtle micro-scratches, physically accurate glass reflections, organic contact shadows and natural photographic depth. No CGI appearance. Negative prompt: Wrong phone model, incorrect titanium color, distorted phone, invented interface, altered screenshot, misspelled text, changed logo, duplicated phone, extra devices, hands, people, excessive reflections, floating artifacts, CGI, 3D render appearance, excessive gold, clutter, watermarks.
```

## Vídeo da hero: narrativa, arquivos e parallax

Os prompts do vídeo são C e C vertical, acima; os quadros de entrada são A e B (e os verticais).

### Narrativa visual

O visitante chega ao escritório. O vídeo começa no letreiro inteiro da fachada, ao anoitecer, e se aproxima devagar, numa linha só e sem cortes, até o monograma MFV dourado no mármore preto. A rolagem conduz o movimento: quem desce a página "entra" no escritório; quem sobe, volta para a rua. Enquanto isso, as manchetes da Home trocam por cima do vídeo (empresas, pessoas, atendimento).

| | Quadro inicial (A) | Quadro final (B) |
|---|---|---|
| O que mostra | O letreiro completo da MFV Advocacia na fachada, ao anoitecer, iluminado por três spots quentes | Close do monograma MFV dourado sobre o mármore preto, no mesmo eixo da câmera |
| Arquivo | `static/img/frame-inicial.jpg` | `static/img/frame-final.jpg` |
| No Flow | "Photographed office facade sign" | "Monogram on marble facade" |

### Arquivos resultantes

| Arquivo | Formato | Uso |
|---|---|---|
| `static/video/hero-fachada.mp4` | MP4 H.264, 1280 × 720, 24 quadros/s, 188 quadros (7,8 s), **sem faixa de áudio** | Vídeo da hero no computador e em telas deitadas. É o vídeo gerado no Flow, recodificado com `libx264` e um quadro-chave a cada 4 quadros, para a busca ser rápida nos dois sentidos |
| `static/video/hero-fachada-vertical.mp4` | MP4 H.264, 720 × 1280, 7,8 s, sem áudio | Versão em pé para o celular (`<source media="(orientation: portrait)">`) |
| `static/img/hero-fachada-poster.webp` | WebP 1280 × 720 | Pôster: aparece enquanto o vídeo carrega e quando o movimento está reduzido |

O guia pede o MP4 em `assets/`. Neste projeto em Flask a pasta de mídias publicada é `static/` (veja o resumo no início deste arquivo).

**Pendente:** o guia pede para manter o MP4 original. O arquivo baixado do Flow, antes da recodificação, ainda não está no repositório. Ele está no projeto do Flow como "Architectural video of building …" e, depois de baixado, entra como `static/video/hero-video-original.mp4`, sem ser carregado pelo site.

### Parallax: a rolagem controla o vídeo (etapa 5)

O vídeo **não toca sozinho**. Ele fica pausado, e a rolagem decide qual quadro aparece.

- **Onde:** `templates/publico/inicio.html` (seção `.trilho`, com o `<video data-video>`) e `static/js/site.js` (parte 4, "Trilho cinematográfico da Home").
- **Como:**
  1. O trilho é uma seção alta com o palco fixo (`position: sticky`).
  2. A cada rolagem, o script calcula o progresso `p`, de 0 a 1, da rolagem dentro do trilho.
  3. O script leva `video.currentTime` a `p × duração`: `p = 0` é o quadro inicial, e `p = 1` o final.
  4. As buscas são feitas uma por vez: a próxima espera o evento `seeked`. Assim a imagem não trava nem pula quando a rolagem é rápida.
- **Nos dois sentidos:** descendo, o tempo cresce; subindo, ele diminui pelo mesmo caminho.
- **Celular:** o navegador escolhe o vídeo em pé. No iPhone, o Safari só pinta o quadro buscado depois que o vídeo tocou uma vez, então o primeiro toque na tela toca e pausa o vídeo, sem som.
- **Movimento reduzido e sem JavaScript:** o trilho vira uma seção comum com o pôster parado. O conteúdo continua todo acessível.
- **Junto com o vídeo:** o painel se endireita e cresce até cobrir a tela (ato 1). Depois, três manchetes dividem o progresso (ato 2), e um medidor mostra de 00 a 100.

#### Teste do parallax (01/12/2026)

Chromium 1234 controlado pelo Playwright, rolando até frações do trilho e lendo `currentTime`:

| Progresso do trilho | 0 | 25% | 50% | 75% | 100% | 75% | 50% | 25% | 0 |
|---|---|---|---|---|---|---|---|---|---|
| Computador (1440 px) | 0,00 s | 1,83 s | 3,90 s | 5,86 s | 7,78 s | 5,89 s | 3,92 s | 1,96 s | 0,05 s |
| Celular (390 px) | 0,00 s | 1,95 s | 3,91 s | 5,87 s | 7,77 s | 5,89 s | 3,93 s | 1,98 s | 0,00 s |

Os números confirmam que a sequência avança ao descer e retrocede ao subir. Os demais testes estão no [auditoria.md](../../auditoria.md), ciclos 10 a 12.
