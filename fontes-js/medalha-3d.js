// Medalha 3D da seção final da Home: o monograma da MFV extrudado em ouro sobre um disco de mármore preto
// (o letreiro da fachada: metal dourado sobre mármore), girando devagar.
// Este é o fonte; o arquivo publicado é static/js/medalha-3d.min.js, gerado com `npm run build:medalha`.
// static/js/site.js insere o <script> só quando a seção chega perto da tela. Sem WebGL, ou até a primeira
// imagem sair, fica o monograma plano que está dentro de [data-medalha].
import {
  CanvasTexture,
  CylinderGeometry,
  DirectionalLight,
  ExtrudeGeometry,
  Group,
  Mesh,
  MeshPhysicalMaterial,
  MeshStandardMaterial,
  NeutralToneMapping,
  PMREMGenerator,
  PerspectiveCamera,
  SRGBColorSpace,
  Scene,
  Shape,
  TorusGeometry,
  WebGLRenderer,
} from "three";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";

// Contorno do monograma, traçado de static/img/monograma-mfv.webp (1000 x 804 px, y para baixo).
const CONTORNO = [
  [997, 1], [978, 12], [501, 346], [116, 79], [113, 80], [113, 215], [1, 139], [0, 803], [73, 803],
  [73, 278], [75, 278], [113, 306], [114, 804], [187, 803], [187, 358], [233, 387], [499, 575],
  [773, 383], [813, 358], [813, 803], [886, 804], [886, 218], [501, 486], [329, 368], [192, 270],
  [187, 269], [187, 218], [501, 435], [999, 88], [1000, 2],
];

const OURO = 0xd2ad6b; // entre --ouro-2 e --ouro-3; o metal escurece a cor, por isso o tom mais claro
const FACE_Z = 0.06; // meia espessura do disco

// Suaviza em direção ao alvo independente da taxa de quadros (60 ou 120 Hz).
const amortecer = (atual, alvo, lambda, dt) => atual + (alvo - atual) * (1 - Math.exp(-lambda * dt));

// Gerador pseudoaleatório com semente: os veios do mármore saem iguais a cada visita.
function sorteador(semente) {
  let a = semente >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// Mármore preto desenhado num canvas: fundo grafite e veios finos e claros, com semente fixa.
function texturaMarmore() {
  const lado = 512;
  const canvas = document.createElement("canvas");
  canvas.width = lado;
  canvas.height = lado;
  const ctx = canvas.getContext("2d");
  const fundo = ctx.createRadialGradient(lado * 0.4, lado * 0.35, 0, lado / 2, lado / 2, lado * 0.7);
  fundo.addColorStop(0, "#17171a");
  fundo.addColorStop(1, "#08080a");
  ctx.fillStyle = fundo;
  ctx.fillRect(0, 0, lado, lado);
  const r = sorteador(1406);
  ctx.lineCap = "round";
  for (let i = 0; i < 14; i += 1) {
    let x = r() * lado;
    let y = r() * lado;
    ctx.beginPath();
    ctx.moveTo(x, y);
    for (let j = 0; j < 4; j += 1) {
      const nx = x + (r() - 0.3) * lado * 0.45;
      const ny = y + (r() - 0.5) * lado * 0.3;
      ctx.quadraticCurveTo(x + (r() - 0.5) * 120, y + (r() - 0.5) * 120, nx, ny);
      x = nx;
      y = ny;
    }
    ctx.strokeStyle = `rgba(220, 214, 204, ${(0.04 + r() * 0.1).toFixed(3)})`;
    ctx.lineWidth = 0.6 + r() * 2.2;
    ctx.stroke();
  }
  const textura = new CanvasTexture(canvas);
  textura.colorSpace = SRGBColorSpace;
  return textura;
}

function geometriaMonograma() {
  const escala = 0.0011; // 1000 px viram 1,1 unidade: cabe na face (raio 0,85) com folga
  const forma = new Shape(CONTORNO.map(([x, y]) => ({ x: (x - 500) * escala, y: (402 - y) * escala })));
  const chanfro = 0.014;
  const geometria = new ExtrudeGeometry(forma, {
    depth: 0.045,
    bevelEnabled: true,
    bevelThickness: chanfro,
    bevelSize: 0.009,
    bevelSegments: 3,
    curveSegments: 1,
  });
  // A extrusão começa em -chanfro; a base do relevo fica rente à face do disco.
  geometria.translate(0, 0, FACE_Z + chanfro - 0.002);
  return geometria;
}

function montarCena() {
  const medalha = new Group();

  const ouro = new MeshStandardMaterial({ color: OURO, metalness: 1, roughness: 0.27 });
  const marmore = new MeshPhysicalMaterial({
    map: texturaMarmore(),
    roughness: 0.5,
    metalness: 0,
    // Verniz fraco e fosco: com verniz cheio, de certos ângulos o painel claro do ambiente virava uma mancha
    // branca sobre o mármore.
    clearcoat: 0.4,
    clearcoatRoughness: 0.34,
  });

  const disco = new Mesh(new CylinderGeometry(0.9, 0.9, FACE_Z * 2, 128, 1), marmore);
  disco.rotation.x = Math.PI / 2;
  medalha.add(disco);

  const aro = new Mesh(new TorusGeometry(0.93, 0.085, 28, 180), ouro);
  medalha.add(aro);

  // Filete gravado perto do aro, nas duas faces.
  const filete = new TorusGeometry(0.8, 0.0065, 8, 180);
  for (const lado of [1, -1]) {
    const anel = new Mesh(filete, ouro);
    anel.position.z = FACE_Z * lado;
    medalha.add(anel);
  }

  // Monograma em relevo nas duas faces; o de trás gira meia volta para ser lido de trás.
  const monograma = geometriaMonograma();
  const frente = new Mesh(monograma, ouro);
  const verso = new Mesh(monograma, ouro);
  verso.rotation.y = Math.PI;
  medalha.add(frente, verso);

  return medalha;
}

function iniciar(el) {
  const anima = document.documentElement.classList.contains("anima");
  const ponteiroFino = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  let renderer;
  try {
    renderer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: "low-power" });
  } catch (_) {
    return; // sem WebGL: o monograma plano continua
  }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.75));
  renderer.setClearColor(0x000000, 0);
  renderer.toneMapping = NeutralToneMapping; // preserva o matiz do ouro melhor que o ACES
  renderer.toneMappingExposure = 1.05;

  const cena = new Scene();
  // Reflexos de um estúdio gerado em código: nenhum arquivo .hdr e nada pedido à rede (CSP connect-src 'self').
  const pmrem = new PMREMGenerator(renderer);
  cena.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  pmrem.dispose();
  // A intensidade do ambiente aplicado em scene.environment vem daqui; o envMapIntensity do material não vale.
  cena.environmentIntensity = 0.85;

  const chave = new DirectionalLight(0xfff1dc, 2.1);
  chave.position.set(-2.5, 3, 4);
  const preenchimento = new DirectionalLight(0xffffff, 0.5);
  preenchimento.position.set(3, -1.5, 2.5);
  const contra = new DirectionalLight(0xffe2b0, 1.6);
  contra.position.set(0.5, 2.5, -4);
  cena.add(chave, preenchimento, contra);

  // FOV baixo de lente de produto; a 5,4 de distância a medalha (diâmetro 2) ocupa ~70% da altura,
  // folga para o balanço e a inclinação.
  const camera = new PerspectiveCamera(30, 1, 0.1, 50);
  camera.position.set(0, 0, 5.4);

  const inclinacao = new Group(); // ponteiro e balanço
  const giro = new Group(); // giro contínuo, separado da inclinação para os eixos não se misturarem
  giro.add(montarCena());
  inclinacao.add(giro);
  cena.add(inclinacao);

  // Pose de repouso: um pouco de lado, para o relevo e o aro aparecerem mesmo parada.
  giro.rotation.y = -0.55;
  inclinacao.rotation.x = 0.12;

  const canvas = renderer.domElement;
  canvas.setAttribute("aria-hidden", "true");
  el.append(canvas);

  const redimensionar = () => {
    const largura = el.clientWidth;
    const altura = el.clientHeight;
    if (!largura || !altura) return;
    renderer.setSize(largura, altura, false);
    camera.aspect = largura / altura;
    camera.updateProjectionMatrix();
  };
  redimensionar();

  const desenhar = () => renderer.render(cena, camera);

  canvas.addEventListener("webglcontextlost", (ev) => {
    ev.preventDefault();
    el.classList.remove("medalha--pronta");
  });
  canvas.addEventListener("webglcontextrestored", () => {
    el.classList.add("medalha--pronta");
    desenhar();
  });

  // Movimento reduzido: uma imagem parada, redesenhada só quando o tamanho muda.
  if (!anima) {
    new ResizeObserver(() => {
      redimensionar();
      desenhar();
    }).observe(el);
    desenhar();
    el.classList.add("medalha--pronta");
    return;
  }

  new ResizeObserver(redimensionar).observe(el);

  // A rolagem dá um impulso ao giro (para trás quando se rola para cima), que se dissipa sozinho.
  let impulso = 0;
  let ultimoY = window.scrollY;
  window.addEventListener(
    "scroll",
    () => {
      const y = window.scrollY;
      impulso = Math.max(-4, Math.min(4, impulso + (y - ultimoY) * 0.006));
      ultimoY = y;
    },
    { passive: true }
  );

  // Com mouse, a medalha se inclina para o lado do ponteiro (amplitude pequena: sentir, não perceber).
  const alvo = { x: 0.12, z: 0 };
  const secao = el.closest("section") || el;
  if (ponteiroFino) {
    secao.addEventListener("pointermove", (ev) => {
      const caixa = el.getBoundingClientRect();
      const nx = Math.max(-1, Math.min(1, (ev.clientX - (caixa.left + caixa.width / 2)) / (window.innerWidth / 2)));
      const ny = Math.max(-1, Math.min(1, (ev.clientY - (caixa.top + caixa.height / 2)) / (window.innerHeight / 2)));
      alvo.x = 0.12 + ny * 0.32;
      alvo.z = -nx * 0.18;
    });
    secao.addEventListener("pointerleave", () => {
      alvo.x = 0.12;
      alvo.z = 0;
    });
  }

  let anterior = 0;
  let decorrido = 0;
  let escala = 0.72; // entrada: cresce até 1 em vez de "pipocar"
  const quadro = (agora) => {
    const dt = anterior ? Math.min((agora - anterior) / 1000, 0.05) : 0;
    anterior = agora;
    decorrido += dt;

    impulso = amortecer(impulso, 0, 1.6, dt);
    giro.rotation.y += (0.5 + impulso) * dt;

    inclinacao.rotation.x = amortecer(inclinacao.rotation.x, alvo.x, 3, dt);
    inclinacao.rotation.z = amortecer(inclinacao.rotation.z, alvo.z, 3, dt);
    inclinacao.position.y = Math.sin(decorrido * 1.1) * 0.05;

    escala = amortecer(escala, 1, 2.4, dt);
    inclinacao.scale.setScalar(escala);

    desenhar();
  };

  // Só anima enquanto a seção está na tela; fora dela, nenhum quadro é desenhado.
  let rodando = false;
  new IntersectionObserver(
    (entradas) => {
      const visivel = entradas.some((e) => e.isIntersecting);
      if (visivel && !rodando) {
        rodando = true;
        anterior = 0;
        renderer.setAnimationLoop(quadro);
      } else if (!visivel && rodando) {
        rodando = false;
        renderer.setAnimationLoop(null);
      }
    },
    { rootMargin: "120px 0px" }
  ).observe(el);

  desenhar();
  el.classList.add("medalha--pronta");
}

const alvoMedalha = document.querySelector("[data-medalha]");
if (alvoMedalha && !alvoMedalha.dataset.medalhaMontada) {
  alvoMedalha.dataset.medalhaMontada = "1";
  iniciar(alvoMedalha);
}
