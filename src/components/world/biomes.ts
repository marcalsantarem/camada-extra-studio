/**
 * Catálogo de ambientes (cenários) e escolha automática pelo assunto.
 *
 * Cada ambiente é uma RECEITA de dados: chão, relevo, horizonte, objetos, céu, clima e,
 * nos interiores, a sala (piso, paredes, janelas, luzes). O desenho fica em BiomeSet.tsx.
 * Se o storyboard não escolher, `assignBiomes` decide pela nota da cena, pela fala durante
 * ela, pelas cenas vizinhas, pelo assunto do episódio inteiro e pelos marcos 3D. O campo
 * genérico só entra quando não há pista nenhuma no episódio.
 *
 * Arquivo só de dados/lógica (sem JSX): também é usado pelo schema e pelo validador.
 */

// ── Tipos das receitas ─────────────────────────────────────────────────────────

export type Backdrop =
  | "colinas"
  | "dunas"
  | "piramides"
  | "mesas"
  | "icebergs"
  | "montanhas_neve"
  | "picos"
  | "vulcao"
  | "mar"
  | "copas"
  | "muralha"
  | "casinhas"
  | "skyline"
  | "morro"
  | "arquibancada"
  | "crateras"
  | "picos_vermelhos"
  | "nenhum";

/**
 * Onde espalhar objetos. Ao ar livre: perto/meio/longe/lados (fora do centro, onde ficam os
 * personagens) e centro_fundo (atrás deles). Em salas: parede_fundo, centro_fundo, cantos, paredes_lados.
 */
export type Area = "perto" | "meio" | "longe" | "lados" | "centro_fundo" | "parede_fundo" | "cantos" | "paredes_lados";

/** Objeto da biblioteca espalhado numa área. */
export interface Dress {
  model: string;
  n: number;
  area: Area;
  h: [number, number];
  /** de frente para a câmera em vez de girado ao acaso */
  facing?: boolean;
  /** flutua: altura do chão sorteada nesta faixa (peixes, meteoros) */
  y?: [number, number];
  /** posições exatas [x, y, z, giroY?] (móveis empilhados: tela sobre a mesa etc.) */
  at?: [number, number, number, number?][];
}

/** Peças procedurais (desenhadas em BiomeSet). */
export type Feature =
  | { t: "montes"; n: number; color: string; r: [number, number]; h: [number, number]; stretch?: number }
  | { t: "manchas"; n: number; color: string; r: [number, number]; opacity?: number }
  | { t: "crateras"; n: number; rim: string; floor: string; r: [number, number] }
  | { t: "gelo"; n: number }
  | { t: "pinheiros_neve"; n: number }
  | { t: "agua"; zFrom?: number; color?: string }
  | { t: "espuma"; z: number }
  | { t: "plantacao"; color: string; soil: string }
  | { t: "lajotas"; colors: [string, string, string] }
  | { t: "sacos_areia" }
  | { t: "arame" }
  | { t: "casas"; n: number; colors: string[]; roof: string }
  | { t: "barracos" }
  | { t: "campo_futebol" }
  | { t: "algas"; n: number }
  | { t: "corais"; n: number }
  | { t: "bolhas" }
  | { t: "raios_luz" }
  | { t: "estrelas"; n?: number; via_lactea?: boolean }
  | { t: "planeta"; color: string; ring?: boolean; pos: [number, number, number]; r: number }
  | { t: "lava" }
  | { t: "deque" }
  | { t: "pista" }
  | { t: "biruta" }
  | { t: "plataforma"; color: string }
  | { t: "estrada"; color?: string }
  | { t: "cais" }
  | { t: "lapides"; n: number }
  | { t: "cristais"; n: number }
  | { t: "fogueira" }
  | { t: "paredes_caverna" }
  | { t: "pedestais"; n: number }
  | { t: "quadros"; n: number }
  | { t: "lousa" }
  | { t: "fileiras"; color: string }
  | { t: "balcao"; color: string; top: string; z?: number }
  | { t: "banquetas" }
  | { t: "mesas_rest"; n: number; cloth: string }
  | { t: "prateleiras_produtos" }
  | { t: "maquinas"; n: number }
  | { t: "bancadas_lab" }
  | { t: "macas" }
  | { t: "estantes_livros" }
  | { t: "vitral" }
  | { t: "cabine_carro" }
  | { t: "cabine_aviao" }
  | { t: "cabine_nave" }
  | { t: "cabine_trem" }
  | { t: "estudio_tv" }
  | { t: "letreiro"; text: string; color: string };

export type WindowView = "ceu" | "cidade" | "estrelas" | "noite" | "mar" | "paisagem" | "nuvens";

export interface Room {
  /** largura (x) e distância da parede do fundo (z = -back) */
  w: number;
  back: number;
  h: number;
  floor: { color: string; style: "tabuas" | "ladrilho" | "carpete" | "concreto" | "metal" | "xadrez" };
  wall: { color: string; style: "liso" | "listras" | "tijolo" | "azulejo" | "madeira" | "painel" | "metal" };
  windows?: { view: WindowView; n: number; scroll?: boolean };
  lamps: "pendentes" | "fluorescente" | "spots" | "nenhuma";
}

export interface EnvRecipe {
  label: string;
  group: "natureza" | "historico" | "urbano" | "guerra" | "espaco" | "agua" | "interior" | "veiculo";
  ground: { color: string; style: "speckle" | "water" | "none" };
  /** cor da luz refletida pelo chão (hemisfério) */
  bounce: string;
  backdrop: Backdrop;
  backdropColor: string;
  /** puxa a base do céu e a névoa para esta cor (0–1) */
  tint?: { color: string; amount: number };
  /** céu substituído (espaço, fundo do mar, noite estrelada, caverna) */
  sky?: { top: string; bottom: string; fog: string; fogNear?: number; fogFar?: number; night?: boolean };
  clouds: number;
  weather?: "neve" | "poeira" | "cinzas" | "folhas" | "vagalumes";
  /** HDRI padrão da luz ambiente */
  hdri: string;
  features: Feature[];
  dress: Dress[];
  room?: Room;
  /** palavras (sem acento; casam pelo começo; ≤4 letras casam inteiras) e peso */
  keywords: [string, number][];
}

// ── Atalhos ────────────────────────────────────────────────────────────────────

const d = (model: string, n: number, area: Area, h: [number, number], facing = false): Dress => ({ model, n, area, h, facing });
/** Móvel em posições exatas. Móveis "furn.*" usam a escala fixa da sala (h ignorado); "lp.*" usam h. */
const at = (model: string, list: [number, number, number, number?][], h = 1): Dress => ({ model, n: list.length, area: "centro_fundo", h: [h, h], at: list });

type Req = "label" | "group" | "ground" | "backdrop" | "backdropColor" | "keywords";
const out = (r: Partial<EnvRecipe> & Pick<EnvRecipe, Req>): EnvRecipe => ({ bounce: r.ground.color, clouds: 8, hdri: "park", features: [], dress: [], ...r });
const room = (r: Partial<EnvRecipe> & Pick<EnvRecipe, "label" | "room" | "keywords">): EnvRecipe => ({
  group: "interior",
  ground: { color: r.room!.floor.color, style: "none" },
  bounce: r.room!.floor.color,
  backdrop: "nenhum",
  backdropColor: "#000",
  clouds: 4,
  hdri: "apartment",
  features: [],
  dress: [],
  ...r,
});

// ── Receitas ───────────────────────────────────────────────────────────────────

const R = {
  // ─────────── natureza
  campo: out({
    label: "campo",
    group: "natureza",
    ground: { color: "#6E9E45", style: "speckle" },
    backdrop: "colinas",
    backdropColor: "#5F8F45",
    dress: [d("lp.tree_oak", 12, "longe", [4.2, 7]), d("lp.tree_fat", 8, "longe", [4.2, 6.5]), d("lp.bush", 10, "meio", [0.6, 1]), d("lp.rock_large", 5, "meio", [0.5, 1]), d("lp.flower_red", 10, "perto", [0.3, 0.4]), d("lp.fence", 6, "meio", [0.9, 0.9])],
    keywords: [["prado", 3], ["gramado", 2], ["piquenique", 3], ["primavera", 2], ["borboleta", 2], ["flores", 1]],
  }),
  outono: out({
    label: "bosque de outono",
    group: "natureza",
    ground: { color: "#9C7A3E", style: "speckle" },
    backdrop: "colinas",
    backdropColor: "#9A6A35",
    tint: { color: "#F2D2A2", amount: 0.3 },
    weather: "folhas",
    features: [{ t: "manchas", n: 18, color: "#C2652A", r: [0.8, 2.4], opacity: 0.85 }],
    dress: [d("lp.tree_autumn", 18, "longe", [4.5, 7]), d("lp.tree_autumn", 6, "meio", [4, 6]), d("lp.pumpkin", 4, "perto", [0.4, 0.6]), d("lp.stump", 3, "perto", [0.4, 0.6])],
    keywords: [["outono", 4], ["folhas secas", 4], ["abobora", 3], ["colheita", 1], ["acao de gracas", 4], ["setembro", 1], ["outubro", 1], ["novembro", 1]],
  }),
  fazenda: out({
    label: "fazenda / plantação",
    group: "natureza",
    ground: { color: "#7FA54A", style: "speckle" },
    backdrop: "colinas",
    backdropColor: "#6C9A48",
    features: [{ t: "plantacao", color: "#5E9B2E", soil: "#7A5A3A" }],
    dress: [d("lp.tractor", 1, "meio", [2.2, 2.2]), d("lp.fence", 10, "lados", [0.9, 0.9]), d("lp.tree_oak", 8, "longe", [4.5, 6.5]), d("lp.barrel", 3, "lados", [0.8, 0.9])],
    keywords: [
      ["fazenda", 4], ["sitio", 3], ["plantac", 4], ["colheita", 3], ["agricult", 4], ["lavoura", 4], ["roca", 2], ["vaca", 3], ["vacas", 3], ["boi", 3], ["gado", 3],
      ["milho", 3], ["soja", 3], ["cafezal", 4], ["canavial", 4], ["trator", 3], ["caipira", 2], ["agro", 3], ["fazendeiro", 4], ["semente", 2], ["horta", 3], ["galinha", 3],
      ["porco", 2], ["celeiro", 4], ["arroz", 2], ["trigo", 3], ["algodao", 3], ["fertilizante", 3], ["agrotoxico", 3], ["pasto", 3], ["leite", 1],
    ],
  }),
  deserto: out({
    label: "deserto",
    group: "natureza",
    ground: { color: "#E2C07A", style: "speckle" },
    bounce: "#D9B36A",
    backdrop: "dunas",
    backdropColor: "#D8AE62",
    tint: { color: "#F2D9A2", amount: 0.45 },
    clouds: 2,
    weather: "poeira",
    features: [{ t: "montes", n: 9, color: "#D9B36A", r: [6, 14], h: [1.6, 4], stretch: 2.2 }],
    dress: [d("lp.rock_large", 6, "meio", [0.6, 1.6]), d("lp.rock_small", 8, "perto", [0.25, 0.5]), d("lp.tree_palm", 4, "longe", [5, 7])],
    keywords: [
      ["deserto", 4], ["saara", 4], ["sahara", 4], ["duna", 4], ["dunas", 4], ["areia", 1], ["oasis", 4], ["camelo", 4], ["beduino", 4], ["arabia", 3], ["arabe", 2],
      ["miragem", 4], ["atacama", 4], ["gobi", 4], ["calor", 1], ["seca", 2], ["sede", 1], ["dubai", 2], ["mesopotamia", 3], ["petroleo", 2],
    ],
  }),
  egito: out({
    label: "Egito antigo",
    group: "historico",
    ground: { color: "#E0BD78", style: "speckle" },
    bounce: "#D9B36A",
    backdrop: "piramides",
    backdropColor: "#D7AE66",
    tint: { color: "#F3D9A4", amount: 0.45 },
    clouds: 2,
    weather: "poeira",
    features: [{ t: "montes", n: 6, color: "#D9B36A", r: [6, 12], h: [1.4, 3], stretch: 2.4 }],
    dress: [d("lp.tree_palm", 7, "longe", [5, 7.5]), d("lp.obelisk", 2, "meio", [5, 7]), d("lp.column", 3, "lados", [3.5, 4.5]), d("lp.rock_small", 6, "perto", [0.25, 0.5])],
    keywords: [
      ["piramide", 5], ["egito", 5], ["egipci", 5], ["farao", 5], ["faraos", 5], ["mumia", 5], ["esfinge", 5], ["giza", 5], ["queops", 5], ["nilo", 4],
      ["cleopatra", 5], ["tutancamon", 5], ["hieroglifo", 5], ["papiro", 4], ["sarcofago", 5], ["ramses", 5], ["mumific", 5],
    ],
  }),
  velho_oeste: out({
    label: "cânion / velho oeste",
    group: "natureza",
    ground: { color: "#C98A55", style: "speckle" },
    bounce: "#B9784A",
    backdrop: "mesas",
    backdropColor: "#B5643A",
    tint: { color: "#F0C896", amount: 0.35 },
    clouds: 4,
    weather: "poeira",
    dress: [d("lp.cactus", 9, "meio", [1.6, 3]), d("lp.rock_tall", 5, "longe", [2.5, 4.5]), d("lp.rock_large", 6, "meio", [0.6, 1.4]), d("lp.barrel", 2, "lados", [0.8, 0.9])],
    keywords: [
      ["cowboy", 5], ["caubói", 5], ["velho oeste", 5], ["faroeste", 5], ["xerife", 5], ["canion", 5], ["canyon", 5], ["grand canyon", 5], ["arizona", 4], ["texas", 4],
      ["nevada", 4], ["mexico", 2], ["cacto", 4], ["corrida do ouro", 5], ["pistoleiro", 4], ["diligencia", 5], ["saloon", 5], ["rodeio", 4], ["bisao", 4], ["apache", 4], ["las vegas", 2],
    ],
  }),
  savana: out({
    label: "savana",
    group: "natureza",
    ground: { color: "#C9B25E", style: "speckle" },
    bounce: "#B8A257",
    backdrop: "colinas",
    backdropColor: "#A89A5C",
    tint: { color: "#F2DFA6", amount: 0.3 },
    clouds: 5,
    features: [{ t: "manchas", n: 12, color: "#B39C4E", r: [1.5, 4], opacity: 0.8 }],
    dress: [d("lp.tree_fat", 6, "longe", [4, 5.5]), d("lp.bush", 10, "meio", [0.5, 0.9]), d("lp.rock_large", 4, "meio", [0.6, 1.3])],
    keywords: [
      ["savana", 5], ["africa", 3], ["africano", 3], ["safari", 5], ["leao", 4], ["leoes", 4], ["girafa", 5], ["zebra", 5], ["elefante", 4], ["rinoceronte", 5],
      ["serengeti", 5], ["quenia", 4], ["tanzania", 4], ["hiena", 5], ["antilope", 5], ["gnu", 5], ["leopardo", 4], ["guepardo", 5], ["chita", 3], ["kilimanjaro", 4],
    ],
  }),
  artico: out({
    label: "ártico",
    group: "natureza",
    ground: { color: "#EAF2F7", style: "speckle" },
    bounce: "#DCEBF5",
    backdrop: "icebergs",
    backdropColor: "#E4F1F9",
    tint: { color: "#DDEFFA", amount: 0.5 },
    clouds: 6,
    weather: "neve",
    hdri: "dawn",
    features: [{ t: "montes", n: 10, color: "#F4FAFD", r: [4, 10], h: [1, 2.8], stretch: 1.9 }, { t: "gelo", n: 9 }, { t: "agua", zFrom: -55, color: "#5C9CC4" }],
    dress: [d("lp.husky", 2, "meio", [0.8, 0.9])],
    keywords: [
      ["artico", 5], ["antartida", 5], ["antartic", 5], ["polo norte", 5], ["polo sul", 5], ["gelo", 2], ["gelad", 2], ["geleira", 4], ["iceberg", 5], ["neve", 2],
      ["congelad", 2], ["esquimo", 5], ["inuit", 5], ["pinguim", 5], ["pinguins", 5], ["urso polar", 5], ["polar", 3], ["wrangel", 5], ["groenlandia", 5], ["nevasca", 4],
      ["iglu", 5], ["foca", 4], ["focas", 4], ["morsa", 5], ["expedicao polar", 5], ["shackleton", 5], ["amundsen", 5],
    ],
  }),
  tundra: out({
    label: "tundra / era do gelo",
    group: "natureza",
    ground: { color: "#A6A277", style: "speckle" },
    bounce: "#9C9A74",
    backdrop: "montanhas_neve",
    backdropColor: "#8E9AA6",
    tint: { color: "#D7E4EC", amount: 0.35 },
    weather: "neve",
    hdri: "dawn",
    features: [{ t: "manchas", n: 16, color: "#F1F6F8", r: [1.2, 4], opacity: 0.92 }, { t: "montes", n: 6, color: "#9D9A72", r: [8, 16], h: [2, 5], stretch: 2 }, { t: "pinheiros_neve", n: 9 }],
    dress: [d("lp.rock_large", 8, "meio", [0.6, 1.8]), d("lp.rock_small", 8, "perto", [0.25, 0.5])],
    keywords: [
      ["mamute", 5], ["mamutes", 5], ["lanoso", 5], ["era do gelo", 5], ["glacia", 4], ["pre-histor", 3], ["prehistor", 3], ["neandertal", 5], ["tundra", 5],
      ["estepe", 4], ["rena", 4], ["renas", 4], ["alasca", 4], ["siberia", 4], ["dentes-de-sabre", 5], ["paleolitico", 5], ["permafrost", 5], ["mastodonte", 5],
    ],
  }),
  montanha: out({
    label: "montanha",
    group: "natureza",
    ground: { color: "#8C8F77", style: "speckle" },
    bounce: "#7F8370",
    backdrop: "picos",
    backdropColor: "#7E8894",
    tint: { color: "#D6E2EA", amount: 0.25 },
    hdri: "dawn",
    features: [{ t: "montes", n: 6, color: "#858A73", r: [8, 18], h: [4, 10], stretch: 1.4 }],
    dress: [d("lp.rock_tall", 6, "meio", [2, 4]), d("lp.rock_large", 10, "meio", [0.7, 1.8]), d("lp.tree_pine", 8, "longe", [4, 6]), d("lp.tent", 1, "lados", [1.6, 1.6])],
    keywords: [
      ["montanha", 4], ["montanhas", 4], ["everest", 5], ["alpes", 5], ["andes", 5], ["escalad", 5], ["himalaia", 5], ["cordilheira", 5], ["pico", 2],
      ["alpinista", 5], ["avalanche", 5], ["sherpa", 5], ["cume", 4], ["trilha", 2], ["k2", 5], ["altitude", 3], ["machu picchu", 4], ["tibet", 4], ["suica", 2],
    ],
  }),
  vulcao: out({
    label: "vulcão",
    group: "natureza",
    ground: { color: "#3E3532", style: "speckle" },
    bounce: "#5A2E22",
    backdrop: "vulcao",
    backdropColor: "#3A302C",
    tint: { color: "#E07A4A", amount: 0.45 },
    clouds: 10,
    weather: "cinzas",
    hdri: "sunset",
    features: [{ t: "lava" }, { t: "montes", n: 6, color: "#2E2826", r: [6, 12], h: [2, 5], stretch: 1.6 }],
    dress: [d("lp.rock_large", 10, "meio", [0.7, 1.8]), d("lp.rock_tall", 4, "longe", [2.5, 4]), d("lp.crystal_rock", 3, "meio", [0.8, 1.2])],
    keywords: [
      ["vulcao", 5], ["vulcoes", 5], ["vulcanic", 5], ["lava", 5], ["magma", 5], ["erupcao", 5], ["pompeia", 5], ["pompeii", 5], ["vesuvio", 5], ["cratera", 2],
      ["cinzas", 2], ["krakatoa", 5], ["islandia", 3], ["havai", 2], ["etna", 5], ["fumarola", 5],
    ],
  }),
  floresta: out({
    label: "floresta",
    group: "natureza",
    ground: { color: "#4F7A37", style: "speckle" },
    bounce: "#4E7038",
    backdrop: "copas",
    backdropColor: "#2F5A2A",
    clouds: 7,
    weather: "folhas",
    hdri: "forest",
    dress: [d("lp.tree_pine_tall", 16, "longe", [6, 9]), d("lp.tree_oak", 12, "meio", [4.5, 6.5]), d("lp.tree_dark", 6, "longe", [5, 7]), d("lp.bush_large", 10, "perto", [0.7, 1.1]), d("lp.log", 3, "meio", [0.4, 0.5]), d("lp.stump", 3, "perto", [0.4, 0.6]), d("lp.mushroom_red", 6, "perto", [0.25, 0.4])],
    keywords: [
      ["floresta", 4], ["florestas", 4], ["bosque", 5], ["lenhador", 5], ["cogumelo", 4], ["lobo", 3], ["lobos", 3], ["cervo", 4], ["arvore", 1], ["arvores", 1],
      ["urso", 3], ["canada", 2], ["sequoia", 5], ["chapeuzinho", 5], ["conto de fadas", 4], ["escandinavia", 2], ["robin hood", 5], ["madeireira", 4], ["desmatamento", 3],
    ],
  }),
  selva: out({
    label: "selva",
    group: "natureza",
    ground: { color: "#3E7A2C", style: "speckle" },
    bounce: "#3F6E2C",
    backdrop: "copas",
    backdropColor: "#2C6A2A",
    tint: { color: "#CFE6C2", amount: 0.3 },
    clouds: 9,
    hdri: "forest",
    dress: [d("lp.tree_palm", 12, "longe", [5, 8]), d("lp.tree_fat", 14, "meio", [5, 8]), d("lp.bush_large", 18, "perto", [0.9, 1.5]), d("lp.bush", 12, "perto", [0.5, 0.8])],
    keywords: [
      ["selva", 5], ["amazonia", 5], ["amazonas", 5], ["amazonica", 5], ["tropical", 2], ["indigena", 3], ["indigenas", 3], ["macaco", 3], ["onca", 4], ["maia", 4],
      ["maias", 5], ["asteca", 5], ["astecas", 5], ["inca", 3], ["incas", 4], ["cipo", 4], ["mata atlantica", 5], ["jiboia", 5], ["anaconda", 5], ["arara", 4],
      ["tribo", 2], ["dinossauro", 2], ["dinossauros", 2], ["jurassic", 4], ["tiranossauro", 3], ["borneo", 4], ["el dorado", 5], ["congo", 3],
    ],
  }),
  pantano: out({
    label: "pântano",
    group: "natureza",
    ground: { color: "#4D5A35", style: "speckle" },
    bounce: "#44502F",
    backdrop: "copas",
    backdropColor: "#3A4A30",
    tint: { color: "#B8C2A0", amount: 0.5 },
    clouds: 10,
    weather: "vagalumes",
    hdri: "forest",
    features: [{ t: "manchas", n: 14, color: "#3B5A4A", r: [1.5, 4.5], opacity: 0.95 }],
    dress: [d("lp.tree_dark", 12, "meio", [4, 6.5]), d("lp.stump", 6, "perto", [0.4, 0.7]), d("lp.log", 4, "meio", [0.4, 0.5]), d("lp.frog", 3, "perto", [0.25, 0.3])],
    keywords: [["pantano", 5], ["brejo", 5], ["manguezal", 5], ["mangue", 4], ["jacare", 5], ["crocodilo", 4], ["sapo", 4], ["pantanal", 5], ["lamacal", 4], ["luisiana", 4], ["bayou", 5], ["mosquito", 2]],
  }),
  caverna: out({
    label: "caverna",
    group: "natureza",
    ground: { color: "#4A4440", style: "speckle" },
    bounce: "#3C3632",
    backdrop: "nenhum",
    backdropColor: "#000",
    sky: { top: "#0E0C0B", bottom: "#1E1A17", fog: "#1A1614", fogNear: 10, fogFar: 45, night: true },
    clouds: 0,
    hdri: "night",
    features: [{ t: "paredes_caverna" }, { t: "cristais", n: 10 }, { t: "fogueira" }],
    dress: [d("lp.rock_large", 8, "meio", [0.8, 2]), d("lp.crystal", 4, "lados", [0.6, 1.2])],
    keywords: [
      ["caverna", 5], ["cavernas", 5], ["gruta", 5], ["homem das cavernas", 5], ["pintura rupestre", 5], ["rupestre", 5], ["estalactite", 5], ["subterran", 4],
      ["mina", 3], ["minas", 2], ["minerac", 3], ["mineiro", 3], ["garimpo", 3], ["lascaux", 5], ["cristal", 2], ["morcego", 3], ["tunel", 2],
    ],
  }),
  acampamento: out({
    label: "acampamento",
    group: "natureza",
    ground: { color: "#6F8A45", style: "speckle" },
    bounce: "#617A40",
    backdrop: "copas",
    backdropColor: "#3E5E34",
    hdri: "forest",
    features: [{ t: "fogueira" }],
    dress: [d("lp.tent", 3, "lados", [1.8, 2.4]), d("lp.log", 4, "perto", [0.4, 0.5]), d("lp.tree_pine", 12, "longe", [5, 8]), d("lp.axe", 1, "lados", [0.8, 0.8])],
    keywords: [["acampamento", 5], ["acampar", 5], ["barraca", 4], ["fogueira", 5], ["escoteiro", 5], ["expedic", 3], ["explorador", 2], ["exploradores", 2], ["sobreviv", 3], ["mochileiro", 4]],
  }),
  aerodromo: out({
    label: "campo de aviação",
    group: "natureza",
    ground: { color: "#7FA54A", style: "speckle" },
    backdrop: "colinas",
    backdropColor: "#6C9A48",
    features: [{ t: "pista" }, { t: "biruta" }],
    dress: [{ ...d("lp.hangar", 1, "longe", [7, 7], true), at: [[-9, 0, -24, 0.3]] }, d("lp.tree_oak", 8, "longe", [4.5, 6.5]), d("lp.fence", 6, "lados", [0.9, 0.9]), d("lp.barrel", 2, "lados", [0.8, 0.9])],
    keywords: [
      ["aviador", 5], ["aviadores", 5], ["aviacao", 5], ["aeroplano", 6], ["14-bis", 6], ["14 bis", 6], ["santos dumont", 6], ["irmaos wright", 6], ["wright", 4],
      ["bagatelle", 6], ["dirigivel", 5], ["balao", 4], ["planador", 5], ["pista", 3], ["hangar", 5], ["biplano", 6], ["barao vermelho", 6], ["voo", 2], ["voar", 2],
      ["decolagem", 3], ["decolou", 3], ["pousou", 2], ["helice", 4], ["piloto", 2], ["primeiro voo", 6],
    ],
  }),
  // ─────────── água
  praia: out({
    label: "praia",
    group: "agua",
    ground: { color: "#E8D3A0", style: "speckle" },
    bounce: "#BFD9E6",
    backdrop: "mar",
    backdropColor: "#2F86B8",
    tint: { color: "#BFE3F2", amount: 0.25 },
    features: [{ t: "agua", zFrom: -7 }, { t: "espuma", z: -7 }],
    dress: [d("lp.tree_palm", 6, "lados", [4.5, 6.5]), d("lp.rock_large", 5, "lados", [0.5, 1.4]), d("lp.crab", 2, "perto", [0.3, 0.35])],
    keywords: [
      ["praia", 5], ["praias", 5], ["litoral", 4], ["mar", 2], ["costa", 2], ["onda", 2], ["ondas", 2], ["tsunami", 5], ["maremoto", 5], ["surf", 5], ["surfista", 5],
      ["banhista", 5], ["copacabana", 5], ["guarda-sol", 5], ["verao", 2], ["concha", 4], ["caranguejo", 4], ["salva-vidas", 5], ["protetor solar", 5], ["biquini", 5], ["areia", 1],
    ],
  }),
  ilha: out({
    label: "ilha tropical",
    group: "agua",
    ground: { color: "#E9D6A2", style: "speckle" },
    bounce: "#BFE3F2",
    backdrop: "mar",
    backdropColor: "#2F86B8",
    tint: { color: "#BFEAF2", amount: 0.3 },
    features: [{ t: "agua", zFrom: -9, color: "#2A9BC0" }, { t: "espuma", z: -9 }],
    dress: [d("lp.tree_palm", 8, "lados", [5, 7]), d("lp.chest", 1, "lados", [0.7, 0.7]), d("lp.rock_large", 3, "lados", [0.5, 1])],
    keywords: [
      ["ilha", 3], ["ilhas", 3], ["naufrago", 5], ["robinson", 5], ["deserta", 3], ["caribe", 5], ["havai", 3], ["polinesia", 5], ["tesouro", 2], ["atol", 5],
      ["galapagos", 5], ["ilha de pascoa", 5], ["maldivas", 5], ["fernando de noronha", 5], ["coqueiro", 4],
    ],
  }),
  oceano: out({
    label: "alto-mar (convés)",
    group: "agua",
    ground: { color: "#2A7DB0", style: "water" },
    bounce: "#3A8FC0",
    backdrop: "mar",
    backdropColor: "#2A7DB0",
    tint: { color: "#BFE3F2", amount: 0.3 },
    features: [{ t: "deque" }],
    dress: [d("lp.cargo_ship", 1, "longe", [8, 10]), d("lp.barrel", 2, "lados", [0.8, 0.9]), d("lp.crate", 2, "lados", [0.6, 0.8])],
    keywords: [
      ["oceano", 4], ["oceanos", 4], ["alto-mar", 5], ["alto mar", 5], ["navio", 3], ["navios", 3], ["barco", 3], ["navegac", 4], ["navegador", 4], ["travessia", 3],
      ["caravela", 5], ["pirata", 4], ["piratas", 4], ["marinheiro", 5], ["marinheiros", 5], ["marinha", 3], ["naufrag", 4], ["titanic", 5], ["baleia", 4],
      ["tripulac", 2], ["conves", 5], ["cabral", 4], ["colombo", 4], ["grandes navegacoes", 5], ["vela", 2], ["capitao", 2], ["iate", 4], ["cruzeiro", 3],
    ],
  }),
  fundo_do_mar: out({
    label: "fundo do mar",
    group: "agua",
    ground: { color: "#C9B98A", style: "speckle" },
    bounce: "#2E7FA0",
    backdrop: "nenhum",
    backdropColor: "#000",
    sky: { top: "#0A3A5C", bottom: "#1F7FA8", fog: "#16618A", fogNear: 8, fogFar: 70 },
    clouds: 0,
    hdri: "sky",
    features: [{ t: "algas", n: 18 }, { t: "corais", n: 16 }, { t: "bolhas" }, { t: "raios_luz" }],
    dress: [d("lp.rock_large", 8, "meio", [0.6, 1.6]), d("lp.chest", 1, "lados", [0.8, 0.8]), d("lp.crab", 3, "perto", [0.3, 0.4]), { ...d("lp.fish", 10, "meio", [0.5, 0.9]), y: [0.8, 4] }],
    keywords: [
      ["fundo do mar", 6], ["submarino", 4], ["mergulh", 5], ["subaquatic", 5], ["recife", 5], ["coral", 5], ["corais", 5], ["tubarao", 5], ["tubaroes", 5], ["polvo", 5],
      ["lula gigante", 5], ["abissal", 5], ["atlantida", 5], ["peixe", 3], ["peixes", 3], ["profundezas", 4], ["agua-viva", 5], ["sereia", 5], ["cavalo-marinho", 5],
      ["arraia", 5], ["golfinho", 3], ["fossa das marianas", 6], ["oceanograf", 4], ["destroco", 3],
    ],
  }),
  porto: out({
    label: "porto / cais",
    group: "agua",
    ground: { color: "#8E8A82", style: "speckle" },
    bounce: "#7F8A90",
    backdrop: "mar",
    backdropColor: "#2F7AA8",
    features: [{ t: "agua", zFrom: -6 }, { t: "cais" }],
    dress: [d("lp.cargo_ship", 1, "longe", [10, 12]), d("lp.crate", 6, "lados", [0.7, 1]), d("lp.barrels", 3, "lados", [1, 1.2]), d("lp.truck_flat", 1, "lados", [2, 2])],
    keywords: [
      ["porto", 5], ["cais", 5], ["doca", 5], ["docas", 5], ["estivador", 5], ["container", 4], ["conteiner", 4], ["desembarc", 3], ["embarque", 2], ["exportac", 3],
      ["importac", 3], ["cargueiro", 5], ["farol", 4], ["pescador", 4], ["pescadores", 4], ["pesca", 3], ["contrabando", 3], ["imigrante", 3],
    ],
  }),
  // ─────────── histórico
  ruinas: out({
    label: "Roma / Grécia antiga",
    group: "historico",
    ground: { color: "#CDB98F", style: "speckle" },
    bounce: "#C2AE84",
    backdrop: "colinas",
    backdropColor: "#9FA36E",
    tint: { color: "#F1DFB8", amount: 0.3 },
    clouds: 5,
    features: [{ t: "lajotas", colors: ["#D8CBAA", "#CBBE9C", "#BFB290"] }],
    dress: [d("lp.column", 4, "centro_fundo", [4, 4.4], true), d("lp.column_broken", 3, "lados", [2, 3]), d("lp.obelisk", 1, "longe", [7, 7]), d("lp.tree_pine_tall", 6, "longe", [6, 8]), d("lp.rock_small", 6, "perto", [0.3, 0.5])],
    keywords: [
      ["roma", 5], ["romano", 5], ["romanos", 5], ["romana", 5], ["cesar", 5], ["coliseu", 5], ["grecia", 5], ["grego", 5], ["gregos", 5], ["grega", 5], ["atenas", 5],
      ["esparta", 5], ["espartano", 5], ["gladiador", 5], ["gladiadores", 5], ["templo", 2], ["senado", 3], ["antiguidade", 4], ["olimpo", 5], ["babilonia", 4],
      ["ruina", 4], ["ruinas", 4], ["legiao", 5], ["centuriao", 5], ["imperador", 2], ["filosofo", 3], ["socrates", 5], ["platao", 5], ["aristoteles", 5],
      ["arquimedes", 5], ["pitagoras", 4], ["troia", 5], ["zeus", 5], ["hercules", 4], ["nero", 4], ["augusto", 2], ["latim", 3],
    ],
  }),
  medieval: out({
    label: "castelo medieval",
    group: "historico",
    ground: { color: "#7E8B55", style: "speckle" },
    bounce: "#6F7A4F",
    backdrop: "muralha",
    backdropColor: "#8C8A84",
    clouds: 9,
    features: [{ t: "lajotas", colors: ["#9A958B", "#8E897F", "#A39E94"] }],
    dress: [d("lp.barrel", 4, "lados", [0.8, 0.9]), d("lp.crate", 3, "lados", [0.6, 0.8]), d("lp.tent", 2, "meio", [2, 2.4]), d("lp.sword", 2, "perto", [0.9, 1]), d("lp.tree_oak", 6, "longe", [4.5, 6])],
    keywords: [
      ["medieval", 5], ["idade media", 5], ["castelo", 5], ["castelos", 5], ["cavaleiro", 5], ["cavaleiros", 5], ["rei", 2], ["rainha", 2], ["princesa", 2],
      ["feudal", 5], ["cruzada", 5], ["cruzadas", 5], ["templario", 5], ["armadura", 4], ["espada", 3], ["viking", 4], ["vikings", 4], ["peste negra", 5],
      ["inquisicao", 5], ["dragao", 3], ["catapulta", 2], ["joana d'arc", 5], ["arqueiro", 4], ["muralha", 3], ["fosso", 4], ["trono", 3], ["bobo da corte", 5],
    ],
  }),
  cemiterio: out({
    label: "cemitério / mistério",
    group: "historico",
    ground: { color: "#4A5538", style: "speckle" },
    bounce: "#3D4630",
    backdrop: "copas",
    backdropColor: "#242C26",
    tint: { color: "#8C96A8", amount: 0.55 },
    clouds: 12,
    weather: "vagalumes",
    hdri: "night",
    features: [{ t: "lapides", n: 14 }],
    dress: [d("lp.tree_dark", 10, "meio", [4, 6.5]), d("lp.pumpkin", 3, "perto", [0.4, 0.5]), d("lp.stump", 3, "perto", [0.4, 0.6])],
    keywords: [
      ["cemiterio", 5], ["tumulo", 5], ["fantasma", 5], ["fantasmas", 5], ["assombra", 5], ["maldic", 5], ["maldito", 4], ["bruxa", 5], ["bruxas", 5], ["vampiro", 5],
      ["zumbi", 5], ["zumbis", 5], ["lenda urbana", 5], ["sobrenatural", 5], ["halloween", 5], ["enterrad", 4], ["caveira", 4], ["macabro", 5], ["funeral", 5],
      ["caixao", 5], ["dracula", 5], ["lobisomem", 5], ["exorcismo", 5],
    ],
  }),
  // ─────────── urbano
  cidade_pequena: out({
    label: "cidade pequena",
    group: "urbano",
    ground: { color: "#7FA04E", style: "speckle" },
    bounce: "#8C9672",
    backdrop: "casinhas",
    backdropColor: "#C9A67A",
    features: [{ t: "estrada", color: "#6B6F75" }, { t: "casas", n: 8, colors: ["#F4EFE6", "#F2C46D", "#8ECAE6", "#E9A1A1", "#B8E0A8"], roof: "#B5523B" }],
    dress: [d("lp.tree_oak", 8, "longe", [4, 5.5]), d("lp.sedan", 1, "lados", [1.4, 1.4]), d("lp.bush", 8, "perto", [0.6, 0.9])],
    keywords: [
      ["cidade pequena", 6], ["cidadezinha", 6], ["vilarejo", 6], ["aldeia", 4], ["vila", 3], ["interior de", 3], ["praca", 3], ["bairro", 3], ["vizinho", 3],
      ["vizinhos", 3], ["vizinhanca", 4], ["prefeito", 4], ["municipio", 4], ["povoado", 5], ["rua", 1], ["moradores", 2], ["quintal", 3], ["suburbio", 4],
    ],
  }),
  cidade_grande: out({
    label: "cidade grande",
    group: "urbano",
    ground: { color: "#9AA0A6", style: "speckle" },
    bounce: "#8C9196",
    backdrop: "skyline",
    backdropColor: "#7C8794",
    hdri: "city",
    // desenhado pelo cenário de rua (city_street) já existente + skyline
    keywords: [
      ["cidade", 2], ["metropole", 5], ["arranha-ceu", 5], ["arranha-ceus", 5], ["predio", 3], ["predios", 3], ["metro", 3], ["transito", 4], ["avenida", 4],
      ["nova york", 5], ["nova iorque", 5], ["sao paulo", 4], ["toquio", 5], ["londres", 3], ["paris", 2], ["xangai", 5], ["chicago", 4], ["hong kong", 5],
      ["engarrafamento", 5], ["urbano", 3], ["urbana", 3], ["wall street", 5], ["times square", 5], ["taxi", 3], ["poluicao", 2], ["capital", 1], ["semaforo", 4],
    ],
  }),
  favela: out({
    label: "morro / comunidade",
    group: "urbano",
    ground: { color: "#A08466", style: "speckle" },
    bounce: "#9C8770",
    backdrop: "morro",
    backdropColor: "#C47C5A",
    features: [{ t: "barracos" }],
    dress: [d("lp.tree_palm", 3, "longe", [5, 6]), d("lp.barrel", 2, "lados", [0.8, 0.9])],
    keywords: [["favela", 6], ["comunidade", 2], ["morro", 4], ["rio de janeiro", 3], ["carioca", 3], ["laje", 5], ["baile funk", 5], ["periferia", 4], ["rocinha", 6], ["funk", 3]],
  }),
  estadio: out({
    label: "estádio",
    group: "urbano",
    ground: { color: "#3E9B3A", style: "speckle" },
    bounce: "#4A8F44",
    backdrop: "arquibancada",
    backdropColor: "#3A4B6B",
    hdri: "city",
    features: [{ t: "campo_futebol" }],
    keywords: [
      ["estadio", 5], ["futebol", 5], ["copa do mundo", 6], ["gol", 4], ["gols", 4], ["torcida", 5], ["torcedor", 5], ["torcedores", 5], ["jogador", 3], ["jogadores", 3],
      ["campeonato", 4], ["olimpiada", 4], ["olimpiadas", 4], ["maracana", 6], ["pele", 3], ["selecao", 4], ["artilheiro", 5], ["arbitro", 5], ["partida", 3],
      ["penalti", 5], ["atleta", 3], ["corrida", 2], ["maratona", 4], ["medalha", 3], ["copa", 2], ["final", 1], ["tecnico", 2], ["placar", 3],
    ],
  }),
  // ─────────── guerra
  batalha: out({
    label: "campo de batalha",
    group: "guerra",
    ground: { color: "#6E5D45", style: "speckle" },
    bounce: "#5E5242",
    backdrop: "colinas",
    backdropColor: "#6C6A5C",
    tint: { color: "#A7A9A6", amount: 0.55 },
    clouds: 12,
    weather: "poeira",
    hdri: "dawn",
    features: [{ t: "crateras", n: 10, rim: "#5B4B37", floor: "#4A3D2D", r: [0.9, 2.5] }, { t: "sacos_areia" }, { t: "arame" }],
    dress: [d("lp.tree_dark", 5, "longe", [3.5, 5.5]), d("lp.stump", 6, "meio", [0.5, 0.8]), d("lp.crate", 4, "lados", [0.6, 0.8]), d("lp.tank", 1, "longe", [2.4, 2.4])],
    keywords: [
      ["guerra", 4], ["guerras", 4], ["batalha", 5], ["batalhas", 5], ["trincheira", 5], ["trincheiras", 5], ["soldado", 3], ["soldados", 3], ["exercito", 3],
      ["front", 4], ["artilharia", 5], ["nazista", 5], ["nazistas", 5], ["combate", 4], ["invasao", 3], ["bombardeio", 5], ["canhao", 3], ["1914", 3],
      ["1916", 3], ["1917", 3], ["1918", 3], ["1939", 3], ["1940", 3], ["1941", 3], ["1942", 3], ["1943", 3], ["1944", 3], ["1945", 3], ["primeira guerra", 5],
      ["segunda guerra", 5], ["verdun", 5], ["normandia", 5], ["dia d", 5], ["stalingrado", 5], ["vietna", 4], ["hitler", 4], ["napoleao", 3], ["waterloo", 5],
      ["aliados", 3], ["inimigo", 2], ["tropas", 4], ["granada", 4], ["metralhadora", 4],
    ],
  }),
  base_militar: out({
    label: "base militar",
    group: "guerra",
    ground: { color: "#8A8460", style: "speckle" },
    bounce: "#7B7656",
    backdrop: "colinas",
    backdropColor: "#7A7A5E",
    features: [{ t: "sacos_areia" }],
    dress: [d("lp.tent", 3, "lados", [2.2, 2.6]), d("lp.tank", 1, "meio", [2.4, 2.4]), d("lp.crate", 6, "lados", [0.6, 0.9]), d("lp.barrels", 2, "lados", [1, 1.2]), d("lp.fence", 8, "longe", [1, 1]), d("lp.turret", 1, "longe", [1.6, 1.6]), d("lp.satellite_dish", 1, "longe", [4, 4])],
    keywords: [
      ["base militar", 6], ["quartel", 5], ["militar", 3], ["militares", 3], ["general", 2], ["missil", 4], ["misseis", 4], ["arma secreta", 5], ["projeto secreto", 4],
      ["pentagono", 5], ["guerra fria", 5], ["espiao", 3], ["espionagem", 3], ["tanque", 3], ["tanques", 3], ["blindado", 5], ["recruta", 5], ["sargento", 5],
      ["bomba atomica", 5], ["nuclear", 2], ["area 51", 6], ["projeto manhattan", 6], ["teste militar", 5], ["exercito", 2],
    ],
  }),
  // ─────────── espaço
  lua: out({
    label: "Lua",
    group: "espaco",
    ground: { color: "#A3A3A3", style: "speckle" },
    bounce: "#8A8A8A",
    backdrop: "crateras",
    backdropColor: "#8E8E8E",
    sky: { top: "#02030A", bottom: "#0B0E1A", fog: "#0B0E1A", night: true },
    clouds: 0,
    hdri: "night",
    features: [{ t: "crateras", n: 14, rim: "#B8B8B8", floor: "#8C8C8C", r: [1, 4.5] }, { t: "estrelas" }, { t: "planeta", color: "#3B82C4", pos: [45, 70, -200], r: 12 }],
    dress: [d("lp.rock_large", 8, "meio", [0.5, 1.6]), d("lp.rock_small", 10, "perto", [0.2, 0.45])],
    keywords: [["lua", 5], ["lunar", 5], ["apollo", 5], ["armstrong", 5], ["alunissag", 5], ["pouso na lua", 6], ["aldrin", 5], ["cratera", 1]],
  }),
  marte: out({
    label: "Marte",
    group: "espaco",
    ground: { color: "#B65A33", style: "speckle" },
    bounce: "#9E4B2B",
    backdrop: "picos_vermelhos",
    backdropColor: "#A4522F",
    tint: { color: "#E3A47A", amount: 0.6 },
    clouds: 0,
    weather: "poeira",
    hdri: "sunset",
    features: [{ t: "crateras", n: 12, rim: "#C4683F", floor: "#9E4B2B", r: [1, 4] }],
    dress: [d("lp.rock_large", 8, "meio", [0.5, 1.6]), d("lp.rock_small", 10, "perto", [0.2, 0.45]), d("lp.rover", 1, "lados", [1.4, 1.4])],
    keywords: [["marte", 6], ["marciano", 6], ["marcianos", 6], ["rover", 4], ["planeta vermelho", 6], ["curiosity", 5], ["perseverance", 5], ["colonizar", 2]],
  }),
  espaco: out({
    label: "espaço / órbita",
    group: "espaco",
    ground: { color: "#000000", style: "none" },
    bounce: "#2A3550",
    backdrop: "nenhum",
    backdropColor: "#000",
    sky: { top: "#01020A", bottom: "#070A1C", fog: "#070A1C", fogNear: 300, fogFar: 600, night: true },
    clouds: 0,
    hdri: "night",
    features: [{ t: "plataforma", color: "#9CA3AF" }, { t: "estrelas", n: 420, via_lactea: true }, { t: "planeta", color: "#3B82C4", pos: [10, -105, -200], r: 120 }, { t: "planeta", color: "#D9A15B", ring: true, pos: [-70, 60, -220], r: 16 }],
    dress: [{ ...d("lp.meteor", 4, "longe", [2, 5]), y: [6, 20] }],
    keywords: [
      ["espaco", 4], ["orbita", 5], ["estacao espacial", 6], ["satelite", 4], ["galaxia", 5], ["universo", 4], ["cosmos", 5], ["gravidade zero", 6], ["nasa", 3],
      ["astronauta", 3], ["astronautas", 3], ["cosmonauta", 4], ["sputnik", 5], ["gagarin", 5], ["buraco negro", 6], ["asteroide", 5], ["cometa", 5], ["saturno", 5],
      ["jupiter", 5], ["sistema solar", 5], ["planeta", 2], ["planetas", 2], ["big bang", 5], ["anos-luz", 5], ["laika", 5], ["sol", 1], ["meteorito", 4],
    ],
  }),
  ceu_estrelado: out({
    label: "noite estrelada",
    group: "espaco",
    ground: { color: "#2E3B2A", style: "speckle" },
    bounce: "#1E2A3E",
    backdrop: "colinas",
    backdropColor: "#141C2A",
    sky: { top: "#050816", bottom: "#1A2448", fog: "#121A33", night: true },
    clouds: 0,
    weather: "vagalumes",
    hdri: "night",
    features: [{ t: "estrelas", n: 500, via_lactea: true }, { t: "planeta", color: "#F4F1DE", pos: [40, 70, -210], r: 9 }],
    dress: [d("lp.tree_pine", 8, "longe", [4.5, 7]), d("lp.rock_large", 4, "meio", [0.6, 1.2]), d("lp.tent", 1, "lados", [1.8, 1.8])],
    keywords: [
      ["estrelas", 4], ["estrela", 3], ["ceu", 2], ["noite", 3], ["constelac", 5], ["astronomia", 5], ["astronomo", 5], ["telescopio", 5], ["via lactea", 6],
      ["galileu", 4], ["eclipse", 4], ["aurora boreal", 6], ["meteoro", 4], ["madrugada", 3], ["luar", 4], ["zodiaco", 5], ["estrela cadente", 6], ["observatorio", 5],
    ],
  }),
  // ─────────── interiores
  casa: room({
    label: "sala de estar",
    room: { w: 14, back: 5, h: 5, floor: { color: "#B07D4F", style: "tabuas" }, wall: { color: "#D8C29A", style: "listras" }, windows: { view: "ceu", n: 2 }, lamps: "pendentes" },
    features: [{ t: "quadros", n: 1 }],
    dress: [at("furn.loungeSofa", [[0, 0, -4.45]]), at("furn.tableCoffee", [[0, 0, -3.1]]), at("furn.rugRound", [[0, 0, -3.1]]), at("furn.bookcaseOpen", [[-3.3, 0, -4.65], [3.3, 0, -4.65]]), at("furn.lampRoundFloor", [[-2.1, 0, -4.6]]), at("furn.pottedPlant", [[2.1, 0, -4.55]]), at("furn.loungeChairRelax", [[3.5, 0, -2.4, -0.7]]), at("furn.radio", [[-3.3, 1.05, -4.6]])],
    keywords: [
      ["casa", 2], ["sala de estar", 6], ["familia", 2], ["sofa", 5], ["televisao", 3], ["em casa", 4], ["lar", 3], ["apartamento", 4], ["morador", 2],
      ["natal", 3], ["aluguel", 3], ["mobilia", 4], ["decoracao", 3], ["visita", 1], ["dona de casa", 5], ["tarefas domesticas", 5], ["controle remoto", 5],
    ],
  }),
  cozinha: room({
    label: "cozinha",
    room: { w: 14, back: 5, h: 5, floor: { color: "#E8E2D6", style: "xadrez" }, wall: { color: "#CFE3D8", style: "azulejo" }, windows: { view: "ceu", n: 1 }, lamps: "pendentes" },
    dress: [at("furn.kitchenCabinet", [[-2.08, 0, -4.44], [-0.02, 0, -4.44], [2.04, 0, -4.44]]), at("furn.kitchenStove", [[-1.05, 0, -4.44]]), at("furn.kitchenSink", [[1.01, 0, -4.44]]), at("furn.kitchenFridgeBuiltIn", [[3.08, 0, -4.44]]), at("furn.hoodModern", [[-1.05, 1.95, -4.62]]), at("furn.kitchenCoffeeMachine", [[2.04, 1.08, -4.5]]), at("furn.tableRound", [[1.8, 0, -2.4]]), at("lp.cake", [[1.8, 0.88, -2.4]], 0.4)],
    keywords: [
      ["cozinha", 5], ["receita", 4], ["cozinhar", 5], ["comida", 2], ["geladeira", 5], ["fogao", 5], ["micro-ondas", 5], ["bolo", 3], ["cafe da manha", 4],
      ["almoco", 3], ["ingrediente", 4], ["ingredientes", 4], ["tempero", 3], ["panela", 5], ["forno", 4], ["assar", 3], ["fritar", 3], ["liquidificador", 5],
      ["pao", 2], ["ovo", 2], ["ovos", 2], ["acucar", 2], ["sal", 1], ["leite", 1], ["cafe", 2],
    ],
  }),
  quarto: room({
    label: "quarto",
    room: { w: 14, back: 5, h: 5, floor: { color: "#A9845E", style: "tabuas" }, wall: { color: "#C9D8EC", style: "liso" }, windows: { view: "noite", n: 1 }, lamps: "spots" },
    dress: [at("furn.bedDouble", [[0, 0, -3.62]]), at("furn.cabinetBedDrawerTable", [[-1.6, 0, -4.72], [1.6, 0, -4.72]]), at("furn.lampRoundTable", [[-1.6, 0.63, -4.72], [1.6, 0.63, -4.72]]), at("furn.bookcaseClosedWide", [[3.6, 0, -4.68]]), at("furn.bear", [[0.7, 0.9, -2.9, -0.3]]), at("furn.rugRectangle", [[0, 0, -1.4]])],
    keywords: [
      ["quarto", 5], ["cama", 5], ["dormir", 5], ["dorme", 4], ["sono", 4], ["sonho", 3], ["sonhos", 3], ["insonia", 5], ["travesseiro", 5], ["pesadelo", 4],
      ["acordar", 4], ["despertador", 5], ["colchao", 5], ["cochilo", 5], ["ronco", 5], ["roncar", 5], ["pijama", 5], ["melatonina", 5],
    ],
  }),
  banheiro: room({
    label: "banheiro",
    room: { w: 12, back: 4.5, h: 4.5, floor: { color: "#D8E2E6", style: "ladrilho" }, wall: { color: "#CFE6EE", style: "azulejo" }, windows: { view: "ceu", n: 1 }, lamps: "spots" },
    dress: [at("furn.bathroomSink", [[-1.3, 0, -4.15]]), at("furn.bathroomMirror", [[-1.3, 1.55, -4.45]]), at("furn.toilet", [[0.7, 0, -3.9]]), at("furn.shower", [[2.7, 0, -3.8]]), at("furn.plantSmall1", [[-2.6, 0, -4.3]])],
    keywords: [["banheiro", 6], ["privada", 6], ["vaso sanitario", 6], ["descarga", 5], ["chuveiro", 6], ["banho", 5], ["papel higienico", 6], ["escova de dente", 6], ["sabonete", 5], ["esgoto", 3], ["xixi", 4]],
  }),
  restaurante: room({
    label: "restaurante",
    room: { w: 16, back: 6, h: 5.5, floor: { color: "#7A4E35", style: "tabuas" }, wall: { color: "#7E2F2F", style: "painel" }, windows: { view: "cidade", n: 2 }, lamps: "pendentes" },
    features: [{ t: "mesas_rest", n: 6, cloth: "#F4EFE6" }, { t: "letreiro", text: "RESTAURANTE", color: "#F59E0B" }],
    dress: [d("furn.pottedPlant", 2, "cantos", [1.6, 1.8])],
    keywords: [
      ["restaurante", 6], ["restaurantes", 6], ["garcom", 5], ["garconete", 5], ["cardapio", 5], ["jantar", 3], ["prato", 3], ["chef", 4], ["cozinheiro", 3],
      ["menu", 3], ["gorjeta", 5], ["pizzaria", 6], ["pizza", 4], ["churrascaria", 6], ["gastronomia", 5], ["michelin", 5], ["conta", 1], ["sushi", 4], ["macarrao", 3],
    ],
  }),
  lanchonete: room({
    label: "lanchonete / bar",
    room: { w: 14, back: 5, h: 5, floor: { color: "#D9D4C7", style: "xadrez" }, wall: { color: "#E2554D", style: "azulejo" }, windows: { view: "cidade", n: 2 }, lamps: "fluorescente" },
    features: [{ t: "balcao", color: "#EF4444", top: "#E5E7EB" }, { t: "banquetas" }, { t: "letreiro", text: "LANCHES", color: "#06B6D4" }],
    dress: [at("furn.kitchenCoffeeMachine", [[2.8, 1.1, -3.7]]), at("lp.burger", [[-0.9, 1.1, -3.6]], 0.35), at("lp.fries", [[-0.3, 1.1, -3.6]], 0.3)],
    keywords: [
      ["lanchonete", 6], ["bar", 3], ["boteco", 6], ["hamburguer", 6], ["fast food", 6], ["fast-food", 6], ["lanche", 4], ["batata frita", 6], ["refrigerante", 4],
      ["cerveja", 4], ["balcao", 4], ["sanduiche", 4], ["pastel", 4], ["coxinha", 4], ["cachorro-quente", 5], ["milkshake", 5], ["sorvete", 3], ["padaria", 4], ["cafeteria", 5],
    ],
  }),
  supermercado: room({
    label: "supermercado / loja",
    room: { w: 16, back: 6, h: 5.5, floor: { color: "#BDB6A8", style: "ladrilho" }, wall: { color: "#D9C9A3", style: "liso" }, lamps: "fluorescente" },
    features: [{ t: "prateleiras_produtos" }, { t: "letreiro", text: "MERCADO", color: "#22C55E" }],
    dress: [d("lp.watermelon", 2, "cantos", [0.5, 0.5]), d("lp.crate", 2, "cantos", [0.7, 0.7])],
    keywords: [
      ["supermercado", 6], ["mercado", 3], ["loja", 4], ["lojas", 4], ["compras", 4], ["preco", 3], ["precos", 3], ["prateleira", 5], ["produto", 2], ["produtos", 2],
      ["consumidor", 4], ["consumidores", 4], ["vendedor", 3], ["inflacao", 4], ["shopping", 5], ["embalagem", 4], ["promocao", 4], ["desconto", 3], ["varejo", 5], ["cliente", 2], ["clientes", 2],
    ],
  }),
  escritorio: room({
    label: "escritório",
    room: { w: 16, back: 5.5, h: 5, floor: { color: "#5B6472", style: "carpete" }, wall: { color: "#B9C6D3", style: "painel" }, windows: { view: "cidade", n: 3 }, lamps: "fluorescente" },
    dress: [at("furn.desk", [[-2.4, 0, -4.4], [2.4, 0, -4.4]]), at("furn.computerScreen", [[-2.4, 0.92, -4.6], [2.4, 0.92, -4.6]]), at("furn.computerKeyboard", [[-2.4, 0.92, -4.2], [2.4, 0.92, -4.2]]), at("furn.chairDesk", [[-2.4, 0, -3.5, Math.PI], [2.4, 0, -3.5, Math.PI]]), at("furn.bookcaseClosedWide", [[0, 0, -5.2]]), at("furn.pottedPlant", [[-4.1, 0, -5.1], [4.1, 0, -5.1]])],
    keywords: [
      ["escritorio", 6], ["empresa", 3], ["empresas", 3], ["chefe", 4], ["reuniao", 5], ["trabalho", 2], ["trabalhar", 2], ["funcionario", 4], ["funcionarios", 4],
      ["corporativ", 5], ["computador", 3], ["planilha", 5], ["salario", 4], ["home office", 5], ["startup", 5], ["executivo", 4], ["ceo", 4], ["banco", 2], ["contrato", 3],
      ["burocracia", 5], ["emprego", 4], ["demissao", 5], ["patrao", 5], ["expediente", 5], ["email", 3], ["impostos", 3], ["imposto", 3], ["economia", 2], ["lucro", 3],
    ],
  }),
  sala_de_aula: room({
    label: "sala de aula",
    room: { w: 16, back: 5.5, h: 5, floor: { color: "#C8B08A", style: "tabuas" }, wall: { color: "#F1E7C8", style: "liso" }, windows: { view: "ceu", n: 3 }, lamps: "fluorescente" },
    features: [{ t: "lousa" }, { t: "fileiras", color: "#C7925A" }],
    dress: [at("furn.bookcaseOpen", [[4.3, 0, -5.2]])],
    keywords: [
      ["escola", 5], ["escolas", 5], ["sala de aula", 6], ["professor", 5], ["professora", 5], ["aluno", 5], ["alunos", 5], ["aula", 5], ["prova", 4], ["lousa", 5],
      ["vestibular", 5], ["enem", 5], ["licao", 4], ["estudante", 4], ["estudantes", 4], ["faculdade", 4], ["universidade", 4], ["matematica", 3], ["educacao", 4], ["diploma", 4], ["recreio", 5], ["nota", 1],
    ],
  }),
  laboratorio: room({
    label: "laboratório",
    room: { w: 16, back: 5.5, h: 5, floor: { color: "#A9B4BF", style: "ladrilho" }, wall: { color: "#B7CFDC", style: "azulejo" }, windows: { view: "ceu", n: 1 }, lamps: "fluorescente" },
    features: [{ t: "bancadas_lab" }],
    dress: [at("furn.computerScreen", [[3.3, 1.02, -4.95]]), at("lp.generator", [[-4.2, 0, -4.6]], 1.5)],
    keywords: [
      ["laboratorio", 6], ["cientista", 4], ["cientistas", 4], ["experimento", 5], ["experiencia", 2], ["pesquisa", 3], ["pesquisador", 5], ["pesquisadores", 5],
      ["quimica", 5], ["quimico", 5], ["microscopio", 6], ["vacina", 5], ["virus", 4], ["bacteria", 4], ["bacterias", 4], ["dna", 5], ["gene", 4], ["genetic", 5],
      ["invencao", 3], ["inventor", 3], ["descoberta", 2], ["formula", 3], ["remedio", 4], ["farmac", 4], ["penicilina", 6], ["einstein", 4], ["tesla", 3],
      ["edison", 3], ["curie", 5], ["radioativ", 5], ["celula", 4], ["clonagem", 6], ["ciencia", 2], ["teoria", 1],
    ],
  }),
  hospital: room({
    label: "hospital",
    room: { w: 16, back: 5.5, h: 5, floor: { color: "#A8BEC4", style: "ladrilho" }, wall: { color: "#BFDCE0", style: "painel" }, windows: { view: "ceu", n: 2 }, lamps: "fluorescente" },
    features: [{ t: "macas" }],
    dress: [at("furn.pottedPlant", [[4.2, 0, -5]])],
    keywords: [
      ["hospital", 6], ["hospitais", 6], ["medico", 5], ["medicos", 5], ["medica", 5], ["enfermeir", 5], ["paciente", 5], ["pacientes", 5], ["cirurgia", 6], ["cirurgiao", 6],
      ["doenca", 4], ["doente", 4], ["uti", 5], ["pronto-socorro", 6], ["tratamento", 4], ["epidemia", 4], ["pandemia", 4], ["saude", 3], ["exame", 3], ["anestesia", 6],
      ["internado", 5], ["diagnostico", 5], ["sintoma", 4], ["sintomas", 4], ["coracao", 2], ["cerebro", 2], ["dieta", 2], ["obesidade", 3], ["peso", 1], ["emagrec", 3],
    ],
  }),
  biblioteca: room({
    label: "biblioteca",
    room: { w: 16, back: 5.5, h: 6, floor: { color: "#8A5A3A", style: "tabuas" }, wall: { color: "#6B4A33", style: "madeira" }, windows: { view: "ceu", n: 1 }, lamps: "pendentes" },
    features: [{ t: "estantes_livros" }],
    dress: [at("furn.table", [[0, 0, -2.9]]), at("furn.lampRoundTable", [[0.6, 0.78, -2.9]]), at("furn.books", [[-0.4, 0.78, -2.9]])],
    keywords: [
      ["biblioteca", 6], ["livro", 4], ["livros", 4], ["escritor", 4], ["escritora", 4], ["autor", 3], ["leitura", 4], ["ler", 2], ["romance", 3], ["manuscrito", 5],
      ["enciclopedia", 5], ["dicionario", 5], ["poeta", 4], ["poema", 4], ["literatura", 5], ["machado de assis", 6], ["shakespeare", 5], ["palavra", 2], ["palavras", 2], ["idioma", 3], ["alfabeto", 4],
    ],
  }),
  museu: room({
    label: "museu",
    room: { w: 18, back: 6, h: 6.5, floor: { color: "#A89C88", style: "ladrilho" }, wall: { color: "#8E3B36", style: "liso" }, lamps: "spots" },
    features: [{ t: "pedestais", n: 4 }, { t: "quadros", n: 4 }],
    dress: [d("lp.column", 2, "cantos", [5.5, 6])],
    keywords: [
      ["museu", 6], ["museus", 6], ["quadro", 4], ["pintura", 4], ["pintor", 4], ["obra de arte", 5], ["mona lisa", 6], ["louvre", 6], ["exposicao", 4], ["escultura", 5],
      ["artista", 3], ["galeria", 4], ["leonardo da vinci", 5], ["da vinci", 5], ["van gogh", 5], ["picasso", 5], ["fossil", 4], ["fosseis", 4], ["reliquia", 4],
      ["artefato", 4], ["arqueolog", 4], ["roubo", 2], ["leilao", 4], ["obra-prima", 5],
    ],
  }),
  fabrica: room({
    label: "fábrica / galpão",
    room: { w: 20, back: 7, h: 7, floor: { color: "#8A8D91", style: "concreto" }, wall: { color: "#9AA3AD", style: "metal" }, windows: { view: "ceu", n: 3 }, lamps: "fluorescente" },
    features: [{ t: "maquinas", n: 4 }],
    dress: [d("lp.crate", 6, "paredes_lados", [0.8, 1.1]), d("lp.barrels", 3, "cantos", [1.1, 1.3]), d("lp.generator_large", 1, "cantos", [2, 2])],
    keywords: [
      ["fabrica", 6], ["fabricas", 6], ["industria", 5], ["industrial", 5], ["operario", 5], ["operarios", 5], ["linha de montagem", 6], ["producao", 3],
      ["revolucao industrial", 6], ["maquina", 3], ["maquinas", 3], ["ford", 3], ["galpao", 5], ["montadora", 5], ["fornalha", 4], ["usina", 4], ["robo", 2],
      ["robos", 2], ["fabricar", 4], ["fabricado", 4], ["fabricacao", 5], ["aco", 2], ["plastico", 2], ["patente", 3], ["engrenagem", 4], ["vapor", 2],
    ],
  }),
  igreja: room({
    label: "igreja / templo",
    room: { w: 16, back: 7, h: 8, floor: { color: "#B8A98E", style: "ladrilho" }, wall: { color: "#E6DCC6", style: "tijolo" }, lamps: "pendentes" },
    features: [{ t: "vitral" }, { t: "fileiras", color: "#7A5235" }],
    dress: [d("lp.column", 4, "paredes_lados", [7, 7.5])],
    keywords: [["igreja", 5], ["catedral", 6], ["padre", 5], ["missa", 5], ["papa", 4], ["vaticano", 5], ["monge", 5], ["monges", 5], ["mosteiro", 6], ["freira", 5], ["religios", 3], ["santo", 2], ["capela", 6], ["casamento", 3], ["biblia", 4], ["milagre", 3]],
  }),
  tribunal: room({
    label: "tribunal",
    room: { w: 16, back: 6, h: 6, floor: { color: "#7A5235", style: "tabuas" }, wall: { color: "#8C5E3C", style: "madeira" }, lamps: "pendentes" },
    features: [{ t: "balcao", color: "#5B3A24", top: "#7A5235", z: -4.6 }, { t: "fileiras", color: "#6B4A33" }],
    dress: [at("furn.books", [[-0.8, 1.62, -4.6], [0.9, 1.62, -4.6]])],
    keywords: [
      ["tribunal", 6], ["juiz", 5], ["juiza", 5], ["julgamento", 6], ["advogado", 5], ["advogados", 5], ["reu", 5], ["sentenca", 5], ["processo", 3], ["processou", 4],
      ["condenad", 5], ["juri", 6], ["lei", 3], ["leis", 3], ["crime", 3], ["crimes", 3], ["acusad", 4], ["prisao", 3], ["preso", 3], ["justica", 4], ["promotor", 5], ["absolvido", 5], ["policia", 2],
    ],
  }),
  estudio_tv: room({
    label: "estúdio de TV / palco",
    room: { w: 16, back: 6, h: 7, floor: { color: "#1F2937", style: "metal" }, wall: { color: "#111827", style: "painel" }, lamps: "spots" },
    features: [{ t: "estudio_tv" }],
    hdri: "studio",
    keywords: [
      ["estudio", 4], ["programa de tv", 6], ["apresentador", 5], ["apresentadora", 5], ["jornal nacional", 6], ["telejornal", 6], ["reality", 5], ["auditorio", 5],
      ["show", 3], ["plateia", 5], ["televisao", 2], ["novela", 4], ["comercial", 3], ["propaganda", 4], ["publicidade", 4], ["famoso", 2], ["celebridade", 4], ["entrevista", 3], ["premio", 2], ["oscar", 4], ["cinema", 3], ["filme", 2],
    ],
  }),
  // ─────────── veículos
  carro: room({
    label: "dentro do carro",
    group: "veiculo",
    room: { w: 10, back: 2.6, h: 2.9, floor: { color: "#2B2F36", style: "carpete" }, wall: { color: "#5A606B", style: "liso" }, windows: { view: "paisagem", n: 2, scroll: true }, lamps: "nenhuma" },
    features: [{ t: "cabine_carro" }],
    hdri: "park",
    keywords: [
      ["carro", 4], ["carros", 4], ["dirigir", 5], ["dirigindo", 5], ["motorista", 5], ["motoristas", 5], ["volante", 6], ["viagem de carro", 6], ["rodovia", 3],
      ["gasolina", 3], ["combustivel", 3], ["autoescola", 5], ["auto-escola", 5], ["uber", 5], ["taxista", 5], ["cinto de seguranca", 6], ["airbag", 6], ["freio", 4],
      ["velocidade", 2], ["pedagio", 5], ["carona", 5], ["automovel", 5], ["automoveis", 5], ["fusca", 5], ["placa", 2], ["multa", 3], ["radar", 3],
    ],
  }),
  onibus: room({
    label: "dentro do ônibus",
    group: "veiculo",
    room: { w: 10, back: 3, h: 3, floor: { color: "#4B5563", style: "metal" }, wall: { color: "#D9DEE5", style: "painel" }, windows: { view: "cidade", n: 3, scroll: true }, lamps: "fluorescente" },
    features: [{ t: "cabine_trem" }],
    hdri: "city",
    keywords: [["onibus", 6], ["transporte publico", 6], ["passageiro", 2], ["ponto de onibus", 6], ["cobrador", 6], ["lotado", 4], ["excursao", 4]],
  }),
  trem: room({
    label: "dentro do trem / metrô",
    group: "veiculo",
    room: { w: 10, back: 3, h: 3, floor: { color: "#6B7280", style: "concreto" }, wall: { color: "#D1D5DB", style: "painel" }, windows: { view: "paisagem", n: 3, scroll: true }, lamps: "fluorescente" },
    features: [{ t: "cabine_trem" }],
    hdri: "park",
    keywords: [
      ["trem", 5], ["trens", 5], ["ferrovia", 5], ["ferroviaria", 5], ["locomotiva", 5], ["vagao", 6], ["vagoes", 6], ["estacao de trem", 6], ["maquinista", 5], ["metro", 2],
      ["trilho", 4], ["trilhos", 4], ["trem-bala", 6], ["expresso", 3], ["maria fumaca", 6], ["orient express", 6], ["transiberiana", 6],
    ],
  }),
  aviao: room({
    label: "dentro do avião",
    group: "veiculo",
    room: { w: 10, back: 3, h: 3, floor: { color: "#4B5563", style: "carpete" }, wall: { color: "#E5E7EB", style: "painel" }, windows: { view: "nuvens", n: 4, scroll: true }, lamps: "fluorescente" },
    features: [{ t: "cabine_aviao" }],
    hdri: "sky",
    keywords: [
      ["aviao", 3], ["avioes", 3], ["voo", 2], ["voos", 2], ["piloto", 1], ["aeromoca", 6], ["comissari", 6], ["passageiro", 3], ["passageiros", 3], ["companhia aerea", 6],
      ["decolagem", 1], ["decolar", 1], ["turbulencia", 6], ["aeroporto", 4], ["poltrona", 5], ["jatinho", 5], ["cabine", 2], ["janela do aviao", 6], ["caixa-preta", 5], ["boeing", 5], ["airbus", 5],
    ],
  }),
  nave: room({
    label: "dentro da nave",
    group: "veiculo",
    room: { w: 14, back: 5, h: 4.5, floor: { color: "#374151", style: "metal" }, wall: { color: "#4B5563", style: "metal" }, windows: { view: "estrelas", n: 2, scroll: true }, lamps: "spots" },
    features: [{ t: "cabine_nave" }],
    sky: { top: "#01020A", bottom: "#070A1C", fog: "#070A1C", fogNear: 300, fogFar: 600, night: true },
    hdri: "lab",
    keywords: [
      ["nave", 5], ["naves", 5], ["espaconave", 6], ["foguete", 3], ["capsula", 5], ["tripulante", 3], ["tripulantes", 3], ["ovni", 5], ["ovnis", 5], ["disco voador", 6],
      ["alienigena", 4], ["alienigenas", 4], ["extraterrestre", 4], ["ficcao cientifica", 5], ["star wars", 5], ["star trek", 6], ["lancamento", 2], ["missao", 2], ["abducao", 6], ["teletransporte", 6],
    ],
  }),
} satisfies Record<string, EnvRecipe>;

export type Biome = keyof typeof R;
export const RECIPES: Record<Biome, EnvRecipe> = R;
export const BIOMES = Object.keys(R) as [Biome, ...Biome[]];
export const isIndoorBiome = (b: Biome) => !!RECIPES[b].room;

// ── Escolha automática ─────────────────────────────────────────────────────────

/** Marcos (landmarks do ShapeKit) que já dizem onde a cena acontece. */
const LANDMARK_BIOME: Record<string, Biome> = {
  piramide: "egito",
  farol: "porto",
  navio_vapor: "oceano",
  torre_eiffel: "cidade_grande",
  big_ben: "cidade_grande",
  predio: "cidade_grande",
  cristo_redentor: "cidade_grande",
  ponte_suspensa: "cidade_grande",
  foguete: "base_militar",
  moinho: "fazenda",
};

const MODEL_HINTS: [RegExp, Biome, number][] = [
  [/tank|soldier|grenade|turret/, "batalha", 2],
  [/cargo_ship/, "oceano", 2],
  [/astronaut|satellite|rocket/, "espaco", 2],
  [/alien|ufo|speeder|racer_ship|miner_ship/, "nave", 1],
  [/rover/, "marte", 2],
  [/cactus/, "velho_oeste", 2],
  [/palm/, "praia", 1],
  [/yeti|husky/, "artico", 2],
  [/furn\.(desk|computer|chairDesk)/, "escritorio", 2],
  [/furn\.(kitchen|hood)/, "cozinha", 2],
  [/furn\.(bed|bear)/, "quarto", 2],
  [/furn\.(toilet|shower|bathroom)/, "banheiro", 3],
  [/furn\.(loungeSofa|television)/, "casa", 2],
  [/tractor/, "fazenda", 2],
  [/trex|raptor|triceratops|dino/, "selva", 1],
  [/skeleton|zombie|ghost/, "cemiterio", 2],
  [/lp\.(fish|crab)/, "fundo_do_mar", 1],
  [/burger|fries|hot_dog|taco|pizza|sushi/, "lanchonete", 1],
];

export const normalizeText = (s: string) =>
  s
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9\- ]+/g, " ");

const KW_NORM: Record<Biome, [string, number][]> = Object.fromEntries(
  BIOMES.map((b) => [b, RECIPES[b].keywords.map(([k, w]) => [normalizeText(k).trim(), w] as [string, number])]),
) as Record<Biome, [string, number][]>;

/** Pontua cada ambiente num texto (palavras casam pelo começo; expressões com espaço casam no texto). */
export function scoreBiomes(text: string): Partial<Record<Biome, number>> {
  const norm = ` ${normalizeText(text).replace(/\s+/g, " ")} `;
  const words = norm.trim().split(" ");
  const res: Partial<Record<Biome, number>> = {};
  for (const b of BIOMES) {
    let s = 0;
    for (const [kw, w] of KW_NORM[b]) {
      if (kw.includes(" ")) {
        if (norm.includes(` ${kw}`)) s += w;
      } else {
        // palavra curta (≤4) casa inteira ("mar" não casa "marte"; "lua" não casa "luar")
        const hit = kw.length <= 4 ? words.filter((x) => x === kw || x === `${kw}s`).length : words.filter((x) => x.startsWith(kw)).length;
        s += Math.min(hit, 2) * w;
      }
    }
    if (s > 0) res[b] = s;
  }
  return res;
}

export interface BiomeContext {
  /** texto da própria cena (nota + rótulo + fala durante ela) */
  sceneText: string;
  /** texto das cenas vizinhas (continuidade) */
  nearText?: string;
  /** assunto do episódio: título + narração inteira */
  episodeText?: string;
  landmarks?: string[];
  models?: string[];
  previous?: Biome;
  /** só ambientes abertos (cenário de estrada) */
  outdoorOnly?: boolean;
}

/**
 * Escolhe o ambiente: cena 3×, vizinhas 1×, episódio 0,5×, marcos +8, objetos +1–3, continuidade +1,5.
 * O campo genérico só sai quando nem o episódio inteiro dá pista.
 */
export function inferBiome(ctx: BiomeContext): { biome: Biome; score: number; reason: string } {
  const total: Partial<Record<Biome, number>> = {};
  const add = (src: Partial<Record<Biome, number>>, k: number) => {
    for (const [b, v] of Object.entries(src)) total[b as Biome] = (total[b as Biome] ?? 0) + (v as number) * k;
  };
  add(scoreBiomes(ctx.sceneText), 3);
  if (ctx.nearText) add(scoreBiomes(ctx.nearText), 1);
  if (ctx.episodeText) add(scoreBiomes(ctx.episodeText), 0.5);
  for (const l of ctx.landmarks ?? []) {
    const b = LANDMARK_BIOME[l];
    if (b) total[b] = (total[b] ?? 0) + 8;
  }
  for (const m of ctx.models ?? []) for (const [re, b, w] of MODEL_HINTS) if (re.test(m)) total[b] = (total[b] ?? 0) + w;
  if (ctx.previous) total[ctx.previous] = (total[ctx.previous] ?? 0) + 1.5;
  let ranked = (Object.entries(total) as [Biome, number][]).sort((a, b) => b[1] - a[1]);
  if (ctx.outdoorOnly) ranked = ranked.filter(([b]) => !isIndoorBiome(b));
  if (ranked.length === 0 || ranked[0][1] < 1) return { biome: ctx.previous ?? "campo", score: 0, reason: "nenhuma pista no episódio inteiro (campo genérico)" };
  const [biome, score] = ranked[0];
  return { biome, score, reason: ranked.slice(0, 3).map(([b, s]) => `${b} ${s.toFixed(1)}`).join(", ") };
}

// ── Aplicação no storyboard ────────────────────────────────────────────────────

interface SceneLike {
  id: string;
  sceneType: string;
  startMs: number;
  endMs: number;
  note?: string;
  setting?: string;
  biome?: Biome;
  label?: string;
  props?: { type: string; kind?: string }[];
  models?: { model: string }[];
}

/** Cenários em que o motor troca o ambiente sozinho (os específicos — palco, oficina, posto... — ficam como estão). */
export const BIOME_SETTINGS = new Set(["field", "road"]);

/**
 * Preenche `biome` nas cenas 3D abertas (field/road) que não escolheram um.
 * Usa a nota, o rótulo, a fala durante a cena, as cenas vizinhas (inclusive o rótulo das
 * fotos de B-roll), o título + narração inteira e os marcos 3D.
 */
export function assignBiomes<T extends { title?: string; slug?: string; scenes: SceneLike[] }>(
  sb: T,
  captions: { text: string; startMs: number; endMs: number }[] = [],
): { storyboard: T; report: { sceneId: string; biome: Biome; auto: boolean; reason: string }[] } {
  const spoken = (a: number, b: number) =>
    captions
      .filter((c) => c.startMs < b && c.endMs > a)
      .map((c) => c.text)
      .join(" ");
  const sceneText = (s: SceneLike) => [s.note ?? "", s.label ?? "", spoken(s.startMs, s.endMs)].join(" ");
  const episodeText = [sb.title ?? "", (sb.slug ?? "").replace(/-/g, " "), captions.map((c) => c.text).join(" ")].join(" ");
  const report: { sceneId: string; biome: Biome; auto: boolean; reason: string }[] = [];
  let previous: Biome | undefined;
  const scenes = sb.scenes.map((s, i) => {
    if (s.sceneType !== "three_3d") return s;
    if (s.biome) {
      previous = s.biome;
      report.push({ sceneId: s.id, biome: s.biome, auto: false, reason: "definido no storyboard" });
      return s;
    }
    if (!BIOME_SETTINGS.has(s.setting ?? "")) return s;
    const nb = [sb.scenes[i - 1], sb.scenes[i + 1]].filter(Boolean) as SceneLike[];
    const landmarks = (s.props ?? []).filter((p) => p.type === "landmark" && p.kind).map((p) => p.kind!);
    const res = inferBiome({
      sceneText: sceneText(s),
      nearText: nb.map(sceneText).join(" "),
      episodeText,
      landmarks,
      models: (s.models ?? []).map((m) => m.model),
      previous,
      // estrada ou marco gigante (pirâmide, torre, foguete): só ambientes abertos
      outdoorOnly: s.setting === "road" || landmarks.length > 0,
    });
    previous = res.biome;
    report.push({ sceneId: s.id, biome: res.biome, auto: true, reason: res.reason });
    return { ...s, biome: res.biome };
  });
  return { storyboard: { ...sb, scenes } as T, report };
}
