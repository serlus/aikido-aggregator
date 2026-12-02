"""bruno_gonzalez_agenda.py — agenda de seminários de Bruno Gonzalez (6º dan,
Cercle Tissier) via API pública do Prismic, o CMS que monta o site
aikido-brunogonzalez.com (a página de seminários é renderizada por JS).

O fetch é feito pelo engine `prismic` do ingest: ele lê a ref "master" em
/api/v2 e baixa /documents/search com os tipos de seminário. Este parser só
recebe o JSON de resultados (contrato offline dos parsers).

O schema dos documentos não é público, então o parser reconhece os tipos de
campo padrão do Prismic em vez de nomes de campo:
  - Date "AAAA-MM-DD" e Timestamp ISO → datas do seminário (mín. = início,
    máx. = fim);
  - Image {url, dimensions, alt} ou Link para mídia {link_type: "Media",
    kind: "image", url} → cartaz (miniatura servida pela CDN do Prismic,
    com ?w=640). No site real o cartaz é o campo `affiche`, um Link;
  - Boolean `canceled: true` → seminário cancelado, ignorado.
Schema real observado em 2026-12-02 (stagecustomtype): datedebut, datefin,
lieu, affiche, canceled.
  - Key Text (str) e Rich Text ([{type, text}]) → local, ex.:
    "Helsinki Finland 🇫🇮", "Campinas Brazil 🇧🇷".
Um "seminário" é qualquer objeto (documento ou item de grupo) com ao menos
uma data direta. País vem da bandeira (emoji) ou do nome do país no texto.
Versões fr/en do mesmo seminário são deduplicadas por data + local.
"""
from __future__ import annotations

import json
import re
import unicodedata
from urllib.parse import urlsplit, urlunsplit

from .base import Item

PAGE_URL = "https://aikido-brunogonzalez.com/stages-aikido-france-internationnal"
INSTRUCTOR = "Bruno Gonzalez"

_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_TS_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}")
_FLAG_RE = re.compile(r"[\U0001F1E6-\U0001F1FF]{2}")
_TAG_FLAG_RE = re.compile(r"\U0001F3F4[\U000E0061-\U000E007A]+\U000E007F")  # 🏴 + tags (Escócia...)
_NOISE_RE = re.compile(r"[\U0001F000-\U0001FFFF\U000E0000-\U000E007F☀-➿️]")

# nome de país (en/fr, minúsculo) → ISO-3166 alfa-2
COUNTRY_NAMES = {
    "france": "FR", "germany": "DE", "allemagne": "DE", "deutschland": "DE",
    "italy": "IT", "italie": "IT", "spain": "ES", "espagne": "ES",
    "finland": "FI", "finlande": "FI", "latvia": "LV", "lettonie": "LV",
    "slovakia": "SK", "slovaquie": "SK", "belgium": "BE", "belgique": "BE",
    "switzerland": "CH", "suisse": "CH", "netherlands": "NL", "pays-bas": "NL",
    "brazil": "BR", "brasil": "BR", "brésil": "BR", "argentina": "AR",
    "argentine": "AR", "chile": "CL", "chili": "CL", "usa": "US",
    "united states": "US", "états-unis": "US", "etats-unis": "US",
    "scotland": "GB", "écosse": "GB", "ecosse": "GB", "england": "GB",
    "angleterre": "GB", "united kingdom": "GB", "royaume-uni": "GB",
    "portugal": "PT", "poland": "PL", "pologne": "PL", "czech republic": "CZ",
    "czechia": "CZ", "tchéquie": "CZ", "japan": "JP", "japon": "JP",
    "russia": "RU", "russie": "RU", "israel": "IL", "israël": "IL",
}
_SUBDIVISION_FLAGS = {"gbsct": "GB", "gbeng": "GB", "gbwls": "GB"}


def _flag_country(text: str) -> str | None:
    m = _FLAG_RE.search(text)
    if m:
        return "".join(chr(ord(c) - 0x1F1E6 + ord("A")) for c in m.group(0))
    m = _TAG_FLAG_RE.search(text)
    if m:
        tag = "".join(chr(ord(c) - 0xE0000) for c in m.group(0)[1:-1])
        return _SUBDIVISION_FLAGS.get(tag)
    return None


def _strip_country(text: str) -> tuple[str, str | None]:
    """'Helsinki Finland' -> ('Helsinki', 'FI'). Só remove nome no fim."""
    low = text.lower()
    for name in sorted(COUNTRY_NAMES, key=len, reverse=True):
        if low == name:
            return "", COUNTRY_NAMES[name]
        if low.endswith(" " + name):
            return text[: -len(name)].strip(" ,-–"), COUNTRY_NAMES[name]
    return text, None


def _rich_text(value) -> str | None:
    if isinstance(value, list) and value and all(
        isinstance(b, dict) and "type" in b for b in value
    ):
        txt = " ".join((b.get("text") or "").strip() for b in value).strip()
        return txt or None
    return None


def _is_image(v) -> bool:
    if not isinstance(v, dict) or not isinstance(v.get("url"), str):
        return False
    return "dimensions" in v or (v.get("link_type") == "Media" and v.get("kind") == "image")


def _poster(url: str) -> str:
    """CDN do Prismic (imgix): miniatura de 640px em formato automático."""
    parts = urlsplit(url)
    return urlunsplit((parts.scheme, parts.netloc, parts.path, "auto=format,compress&w=640", ""))


def _direct_dates(obj: dict) -> list[str]:
    out = []
    for v in obj.values():
        if isinstance(v, str) and (_DATE_RE.match(v) or _TS_RE.match(v)):
            out.append(v[:10])
    return sorted(out)


def _find_image(value) -> str | None:
    if _is_image(value):
        return value["url"]
    if isinstance(value, dict):
        for v in value.values():
            found = _find_image(v)
            if found:
                return found
    if isinstance(value, list):
        for v in value:
            found = _find_image(v)
            if found:
                return found
    return None


def _texts(obj: dict) -> list[str]:
    """Textos curtos diretos do objeto (Key Text e Rich Text), na ordem."""
    out = []
    for v in obj.values():
        t = v if isinstance(v, str) else _rich_text(v)
        if not t or _DATE_RE.match(t) or _TS_RE.match(t) or t.startswith("http"):
            continue
        t = t.strip()
        if 1 < len(t) <= 120:
            out.append(t)
    return out


def _stage_objects(value):
    """Percorre o JSON e devolve todo dict com data direta (um seminário)."""
    if isinstance(value, dict):
        if _direct_dates(value):
            yield value
            return
        for v in value.values():
            yield from _stage_objects(v)
    elif isinstance(value, list):
        for v in value:
            yield from _stage_objects(v)


def _slug(text: str) -> str:
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:40]


def _place(texts: list[str]) -> tuple[str | None, str | None]:
    """(cidade/local, país) a partir dos textos do seminário."""
    joined = " ".join(texts)
    country = _flag_country(joined)
    city = None
    for t in texts:
        clean = re.sub(r"\s+", " ", _NOISE_RE.sub(" ", t)).strip()
        if not clean:
            continue
        rest, named = _strip_country(clean)
        country = country or named
        if rest and city is None:
            city = rest
    return city, country


def parse(result, source: dict) -> list[Item]:
    data = json.loads(result.text)
    docs = data.get("results") or []
    # fr primeiro: é a versão de origem do site
    docs = sorted(docs, key=lambda d: 0 if str(d.get("lang", "")).startswith("fr") else 1)
    items: list[Item] = []
    seen: set[tuple[str, str]] = set()
    for doc in docs:
        for obj in _stage_objects(doc.get("data") or {}):
            if obj.get("canceled") is True:
                continue
            dates = _direct_dates(obj)
            city, country = _place(_texts(obj))
            if not city and not country:
                continue
            # sem bandeira nem nome de país: seminário no país da fonte (FR)
            country = country or source.get("country")
            key = (dates[0], _slug(city or country or ""))
            if key in seen:
                continue
            seen.add(key)
            image = _find_image(obj)
            label = city or country
            items.append(
                Item(
                    url=f"{PAGE_URL}#{dates[0]}-{_slug(label)}",
                    type="seminar",
                    # título montado em português a partir dos dados; a fonte
                    # não tem título próprio por seminário
                    title=f"Seminário de {INSTRUCTOR} — {label}",
                    external_id=doc.get("id"),
                    lang="pt",
                    starts_at=dates[0],
                    ends_at=dates[-1],
                    tz="Europe/Paris" if country == "FR" else None,
                    city=city,
                    country=country,
                    instructor=INSTRUCTOR,
                    image_url=_poster(image) if image else None,
                    updated_at=doc.get("last_publication_date"),
                )
            )
    return items
