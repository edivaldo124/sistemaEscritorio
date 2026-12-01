# Vídeo da hero da A2

> **Etapa 3 do guia da A2.** O vídeo foi gerado no Google Flow com o Veo 3.1 Quality, a partir de dois quadros gerados com IA (Nano Banana Pro) com a foto real da fachada como referência. Os prompts dos quadros estão em [imagens-a2.md](imagens-a2.md), seções A e B.

## Narrativa visual

O visitante chega ao escritório. O vídeo começa no letreiro inteiro da fachada, ao anoitecer, e se aproxima devagar, numa linha só e sem cortes, até o monograma MFV dourado no mármore preto. A rolagem conduz o movimento: quem desce a página "entra" no escritório; quem sobe, volta para a rua. Enquanto isso, as manchetes da Home trocam por cima do vídeo (empresas, pessoas, atendimento).

| | Quadro inicial (A) | Quadro final (B) |
|---|---|---|
| O que mostra | O letreiro completo da MFV Advocacia na fachada, ao anoitecer, iluminado por três spots quentes | Close do monograma MFV dourado sobre o mármore preto, no mesmo eixo da câmera |
| Arquivo | `static/img/frame-inicial.jpg` | `static/img/frame-final.jpg` |
| No Flow | "Photographed office facade sign" | "Monogram on marble facade" |

## Arquivos resultantes

| Arquivo | Formato | Uso |
|---|---|---|
| `static/video/hero-fachada.mp4` | MP4 H.264, 1280 × 720, 24 quadros/s, 188 quadros (7,8 s), **sem faixa de áudio** | Vídeo da hero no computador e em telas deitadas. É o vídeo gerado no Flow, recodificado com `libx264` e um quadro-chave a cada 4 quadros, para a busca ser rápida nos dois sentidos |
| `static/video/hero-fachada-vertical.mp4` | MP4 H.264, 720 × 1280, 7,8 s, sem áudio | Versão em pé para o celular (`<source media="(orientation: portrait)">`) |
| `static/img/hero-fachada-poster.webp` | WebP 1280 × 720 | Pôster: aparece enquanto o vídeo carrega e quando o movimento está reduzido |

O guia pede o MP4 em `assets/`. Neste projeto em Flask a pasta de mídias publicada é `static/` (veja [imagens-a2.md](imagens-a2.md), "Onde ficam os arquivos").

**Pendente:** o guia pede para manter o MP4 original. O arquivo baixado do Flow, antes da recodificação, ainda não está no repositório. Ele está no projeto do Flow como "Architectural video of building …" e, depois de baixado, entra como `static/video/hero-video-original.mp4`, sem ser carregado pelo site.

## Prompts do vídeo

### C — vídeo da hero (16:9, 8 s)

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

### C vertical — vídeo da hero no celular (9:16, 8 s)

- Modelo e referência: Veo 3.1 Quality, quadro inicial A vertical e final B vertical
- Arquivo no site: `static/video/hero-fachada-vertical.mp4`

```text
Generate ONE video with Veo 3.1 - Quality, 9:16 vertical, 1 output, 8 seconds, no audio. Frames to video: the first attached image (vertical MFV Advocacia facade sign) is reference A, the exact FIRST frame; the second attached image (vertical golden monogram close-up) is reference B, the exact LAST frame. Use this prompt: Create an 8-second continuous cinematic architectural video using reference A as the exact opening frame and reference B as the exact final frame. SUBJECT: The real MFV Advocacia facade, its original black marble sign, golden frame, exact metallic lettering and golden MFV monogram. ACTION: A slow, perfectly continuous forward dolly-in, beginning with the complete facade sign and gradually approaching the original MFV monogram until it fills the final composition. STYLE: Photorealistic premium architectural cinematography, professional commercial camera movement, authentic material detail. SETTING: The exact building facade from the reference images. Preserve the original architecture, marble, lettering and emblem throughout. COLORS AND LIGHT: #0b0b0c, #161617, #ac8c54, #c8a674, #e3c79d, #f5f5f7. Constant warm 3200K architectural lighting, soft natural shadows and realistic gold reflections. Absolutely no flickering or exposure changes. FRAMING: 9:16 vertical, frontal perspective, 50mm gradually transitioning to macro-like framing. Keep the monogram centered. The movement must be linear, slow and constant, with no camera rotation or sudden focus changes. ATMOSPHERE: Institutional, precise, sophisticated, trustworthy and understated. TIMELINE: 0–2s complete facade; 2–5s gradual forward movement toward the sign; 5–8s close-up of the golden MFV monogram, matching reference B. CRITICAL: One uninterrupted shot, no cuts, no dissolves, no flashes, no transitions. Constant linear movement from beginning to end. No acceleration, deceleration or sudden stops. Preserve exact lettering without morphing. The video must remain visually coherent when played backward frame by frame for scroll-controlled website playback. Natural reflections, real marble texture, subtle metal imperfections and organic shadows. No CGI appearance. Negative prompt: Cuts, transitions, dissolves, flashes, flickering, speed ramps, sudden stops, camera shake, camera rotation, warped architecture, changing lettering, morphing logo, duplicated objects, artificial reflections, CGI, 3D render, people, vehicles, watermarks.
```

## Parallax: a rolagem controla o vídeo (etapa 5)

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

### Teste do parallax (01/12/2026)

Chromium 1234 controlado pelo Playwright, rolando até frações do trilho e lendo `currentTime`:

| Progresso do trilho | 0 | 25% | 50% | 75% | 100% | 75% | 50% | 25% | 0 |
|---|---|---|---|---|---|---|---|---|---|
| Computador (1440 px) | 0,00 s | 1,83 s | 3,90 s | 5,86 s | 7,78 s | 5,89 s | 3,92 s | 1,96 s | 0,05 s |
| Celular (390 px) | 0,00 s | 1,95 s | 3,91 s | 5,87 s | 7,77 s | 5,89 s | 3,93 s | 1,98 s | 0,00 s |

Os números confirmam que a sequência avança ao descer e retrocede ao subir. Os demais testes estão no [auditoria-a2.md](auditoria-a2.md).
