/**
 * Camada de apresentação: transforma linhas do banco no que o card mostra.
 * Nada aqui inventa fato: só reorganiza, traduz rótulos e sinaliza idioma.
 */
import { COUNTRY_NAMES } from './db.js';

const MESES = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun',
               'jul', 'ago', 'set', 'out', 'nov', 'dez'];

export const TYPE_LABEL = { seminar: 'Seminário', event: 'Evento' };

export const LANG_LABEL = { fr: 'FR', en: 'EN', ja: 'JA', es: 'ES', de: 'DE', pt: 'PT' };
/** código BCP-47 para o atributo lang do título original */
export const LANG_ATTR = { fr: 'fr', en: 'en', ja: 'ja', es: 'es', de: 'de', pt: 'pt-BR' };

export const REGION_LABEL = {
  brasil: 'Brasil',
  america_sul: 'América do Sul',
  japao: 'Japão',
  europa: 'Europa',
  outro: 'Outros países',
};
/** sul_br (filtro "perto de mim" do enriquecedor) também é Brasil nas abas. */
export const regionGroup = (r) => (r === 'sul_br' ? 'brasil' : (r ?? ''));
export const REGION_PREP = { brasil: 'no Brasil', america_sul: 'na América do Sul', japao: 'no Japão', europa: 'na Europa', outro: 'em outros países' };
/** ordem das abas de região: o Brasil sempre aparece, mesmo vazio */
export const REGION_ORDER = ['brasil', 'america_sul', 'japao', 'europa', 'outro'];

/**
 * Fontes que são a agenda pessoal de um instrutor: todo evento delas é dele.
 * Só entra aqui fonte cujo nome já declara isso.
 */
const SOURCE_INSTRUCTOR = {
  christian_tissier_agenda: 'Christian Tissier',
  bruno_gonzalez_agenda: 'Bruno Gonzalez',
};

/** Cartaz: URL da fonte, ou miniatura gerada ("cartazes/x.webp") servida
 *  pelo próprio site — resolvida contra o BASE_URL (GitHub Pages em subpasta). */
const BASE = (import.meta.env?.BASE_URL ?? '/').replace(/\/?$/, '/');
export const posterUrl = (u) => (!u ? null : /^https?:\/\//.test(u) ? u : BASE + u.replace(/^\//, ''));

/** Fontes cujo título é montado pelo parser (não há título na fonte). */
const COMPOSED_TITLE_SOURCES = new Set(['bruno_gonzalez_agenda']);

const LINEAGE_SHORT = {
  tissier_ffaaa: 'Linha Tissier · FFAAA',
  aikikai: 'Aikikai',
};

/** Correções de exibição para "cidades" que na verdade são países. */
const PLACE_AS_COUNTRY = { Suisse: 'CH', Belgique: 'BE', Italie: 'IT', Espagne: 'ES' };
// (o parser do Tissier já corrige isso na coleta; o mapa cobre dados antigos)

/** Preposição + artigo para países ("na Suíça", "no Japão"). */
const COUNTRY_PREP = {
  CH: 'na Suíça', BE: 'na Bélgica', IT: 'na Itália', ES: 'na Espanha', FR: 'na França',
  DE: 'na Alemanha', JP: 'no Japão', BR: 'no Brasil', AR: 'na Argentina', CL: 'no Chile',
  PT: 'em Portugal', GB: 'no Reino Unido', CZ: 'na Tchéquia', FI: 'na Finlândia',
  NL: 'na Holanda', BG: 'na Bulgária', RS: 'na Sérvia', US: 'nos Estados Unidos',
  LV: 'na Letônia', SK: 'na Eslováquia',
};

function parts(iso) {
  const [y, m, d] = iso.slice(0, 10).split('-').map(Number);
  return { y, m, d };
}

/** Bloco de data do card: dia(s) grande, mês e ano pequenos. */
export function dateBlock(start, end) {
  const s = parts(start);
  const e = end ? parts(end) : s;
  const sameDay = s.y === e.y && s.m === e.m && s.d === e.d;
  const sameMonth = s.y === e.y && s.m === e.m;
  return {
    days: sameDay ? String(s.d) : sameMonth ? `${s.d}–${e.d}` : `${s.d}`,
    month: sameMonth ? MESES[s.m - 1] : `${MESES[s.m - 1]} – ${e.d} ${MESES[e.m - 1]}`,
    year: String(s.y),
    iso: start.slice(0, 10),
  };
}

/** "Paris Vincennes, França" — sem repetir país nem chamar país de cidade. */
export function place(city, country) {
  const fixed = city && PLACE_AS_COUNTRY[city];
  const c = fixed ?? country;
  const countryName = COUNTRY_NAMES[c] ?? c;
  if (!city || fixed) return { label: countryName, country: c };
  return { label: [city, countryName].filter(Boolean).join(', '), country: c };
}

/** "Christian Tissier — site oficial (agenda...)" -> "Christian Tissier" */
export const sourceShort = (name) => (name ?? '').split(/\s+[—–]\s+/)[0];

/**
 * O título original diz algo além de data e local? ("Stage de Pâques" sim;
 * "19 décembre > Paris Vincennes" não.) Títulos sem o separador " > " contam.
 */
function addsInfo(orig, city) {
  if (!orig.includes('>')) return true;
  const norm = (t) => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  const c = norm(city ?? '');
  const rest = orig.split('>').map((x) => x.trim()).filter(Boolean)
    .filter((seg, i) => !(i === 0 && /\d/.test(seg)))
    .filter((seg) => { const n = norm(seg); return !(c && (n.includes(c) || c.includes(n.replace(/\s*\(.*\)\s*/, '')))); });
  return rest.length > 0;
}

/** Tudo que o card de evento mostra. */
export function eventView(e) {
  const instructor = e.instructor ?? SOURCE_INSTRUCTOR[e.source_id] ?? null;
  const where = place(e.city, e.country);
  const typeLabel = TYPE_LABEL[e.type] ?? 'Evento';
  // fontes sem título próprio por evento: o título vem sempre dos dados
  const translated = Boolean(e.title_pt) && !COMPOSED_TITLE_SOURCES.has(e.source_id);
  const isCity = e.city && !PLACE_AS_COUNTRY[e.city];
  const em = isCity ? `em ${e.city}` : (COUNTRY_PREP[where.country] ?? `em ${where.label}`);
  // Sem tradução, o título vem dos dados estruturados: quem ensina e onde.
  const title = translated ? e.title_pt : `${(instructor ?? typeLabel).replace(/ /g, '\u00a0')} ${em}`;
  const showOriginal = !translated && e.lang && e.lang !== 'pt' && e.title_orig && addsInfo(e.title_orig, e.city);
  const src = sourceShort(e.source_name);
  return {
    title,
    typeLabel,
    instructor,
    lineage: e.lineage ? (LINEAGE_SHORT[e.lineage] ?? e.lineage_name ?? e.lineage) : null,
    place: where.label,
    region: regionGroup(e.region),
    image: posterUrl(e.image_url),
    online: Boolean(e.online),
    date: dateBlock(e.starts_at, e.ends_at),
    original: showOriginal ? { text: e.title_orig, lang: e.lang } : null,
    url: e.url,
    instructorInTitle: !translated && Boolean(instructor),
    source: src,
    sourceIsInstructor: Boolean(instructor) && src === instructor,
  };
}

/** Notícias institucionais que não interessam ao praticante na home. */
const ADMIN_RE = /extranet|cotisation|licence|assembl[ée]e g[ée]n[ée]rale|data breach|formation (ssbe|des? (cadres|enseignants))|formation sbe|formation ssbe/i;
export const isAdminNews = (n) => ADMIN_RE.test(n.title_orig ?? n.title ?? '');
