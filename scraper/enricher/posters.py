"""posters.py — miniaturas de cartazes publicados em PDF.

Fontes como a agenda do Christian Tissier anunciam cada estágio com um
cartaz em PDF. O navegador não exibe PDF como <img>, então este passo:
  1. pega os eventos futuros cujo link é um PDF e que não têm cartaz da
     própria fonte (imagem publicada tem prioridade);
  2. baixa cada PDF uma vez (o mesmo PDF pode anunciar várias datas), pelo
     Fetcher do projeto — blocklist, robots.txt e rate-limit valem aqui;
  3. renderiza a 1ª página em WebP de 480 px (miniatura, não reprodução
     do cartaz) em site/public/cartazes/<hash do PDF>.webp;
  4. grava events.image_url = "cartazes/<arquivo>" (caminho relativo ao
     site; o card resolve contra o BASE_URL);
  5. apaga miniaturas que nenhum evento usa mais (cartaz trocado na fonte).

Um PDF pode estar ligado, na fonte, a estágios em locais diferentes (na
agenda do Tissier, "Belgique" e "Suisse" ficam dentro do link do PDF de
Vincennes). O cartaz vai só para os eventos do local predominante daquele
PDF; os demais ficam sem cartaz.
"""
from __future__ import annotations

import hashlib
from collections import Counter
import io
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "site" / "public" / "cartazes"
PREFIX = "cartazes/"
WIDTH = 480
MAX_BYTES = 20 * 1024 * 1024

_PDF_RE = re.compile(r"\.pdf(#.*)?$", re.I)


def _pdf_base(url: str) -> str:
    return url.split("#", 1)[0]


def render_first_page(pdf: bytes, width: int = WIDTH) -> bytes:
    """1ª página do PDF -> WebP com a largura pedida."""
    import pypdfium2 as pdfium

    doc = pdfium.PdfDocument(pdf)
    try:
        page = doc[0]
        w_pt = page.get_width()
        scale = width / w_pt if w_pt else 1.0
        img = page.render(scale=scale).to_pil().convert("RGB")
    finally:
        doc.close()
    buf = io.BytesIO()
    img.save(buf, format="WEBP", quality=72, method=6)
    return buf.getvalue()


def _place_key(city, country) -> str:
    return (city or country or "").strip().lower()


def pending(conn: sqlite3.Connection) -> dict[str, list[tuple[int, str]]]:
    """PDF -> [(item_id, local)] de eventos futuros sem cartaz da fonte."""
    rows = conn.execute(
        "SELECT e.item_id, i.url, e.image_url, e.city, e.country FROM events e "
        "JOIN items i ON i.id = e.item_id "
        "WHERE COALESCE(e.ends_at, e.starts_at) >= date('now')"
    ).fetchall()
    out: dict[str, list[tuple[int, str]]] = {}
    for item_id, url, image, city, country in rows:
        if not url or not _PDF_RE.search(url):
            continue
        if image and not image.startswith(PREFIX):   # cartaz publicado pela fonte
            continue
        out.setdefault(_pdf_base(url), []).append((item_id, _place_key(city, country)))
    return out


def split_by_place(events: list[tuple[int, str]]) -> tuple[list[int], list[int]]:
    """(recebem o cartaz, ficam sem) — local predominante do PDF ganha;
    empate fica com o local que aparece primeiro."""
    top = Counter(p for _, p in events).most_common(1)[0][0]
    return ([i for i, p in events if p == top], [i for i, p in events if p != top])


def cleanup(conn: sqlite3.Connection, out_dir: Path = OUT_DIR) -> int:
    used = {r[0][len(PREFIX):] for r in conn.execute(
        "SELECT image_url FROM events WHERE image_url LIKE ?", (PREFIX + "%",))}
    removed = 0
    if out_dir.exists():
        for f in out_dir.glob("*.webp"):
            if f.name not in used:
                f.unlink()
                removed += 1
    return removed


def render_pending(conn: sqlite3.Connection, fetcher, out_dir: Path = OUT_DIR) -> dict:
    stats = {"pdfs": 0, "rendered": 0, "reused": 0, "events": 0, "errors": 0, "removed": 0}
    groups = pending(conn)
    stats["pdfs"] = len(groups)
    out_dir.mkdir(parents=True, exist_ok=True)
    for pdf_url, events in groups.items():
        item_ids, others = split_by_place(events)
        if others:   # PDF de outro local: tira cartaz gerado que já estivesse lá
            conn.executemany(
                "UPDATE events SET image_url=NULL WHERE item_id=? AND image_url LIKE ?",
                [(i, PREFIX + "%") for i in others])
        try:
            res = fetcher.fetch(pdf_url)
            body = res.body
            if res.status != 200 or not body.startswith(b"%PDF") or len(body) > MAX_BYTES:
                stats["errors"] += 1
                continue
            name = hashlib.sha256(body).hexdigest()[:16] + ".webp"
            path = out_dir / name
            if path.exists():
                stats["reused"] += 1
            else:
                path.write_bytes(render_first_page(body))
                stats["rendered"] += 1
        except Exception as e:  # um PDF ruim não derruba o enriquecimento
            print(f"[posters] erro em {pdf_url}: {type(e).__name__}: {e}")
            stats["errors"] += 1
            continue
        conn.executemany("UPDATE events SET image_url=? WHERE item_id=?",
                         [(PREFIX + name, i) for i in item_ids])
        stats["events"] += len(item_ids)
    conn.commit()
    stats["removed"] = cleanup(conn, out_dir)
    return stats
