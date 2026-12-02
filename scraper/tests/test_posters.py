"""Miniaturas de cartazes em PDF (enricher/posters.py)."""
import io
import sqlite3
import sys
from pathlib import Path
from types import SimpleNamespace

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from enricher import posters  # noqa: E402


def make_pdf(color: str) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (595, 842), color).save(buf, format="PDF")
    return buf.getvalue()


class FakeFetcher:
    def __init__(self, bodies):
        self.bodies, self.calls = bodies, []

    def fetch(self, url, **_):
        self.calls.append(url)
        body = self.bodies.get(url, b"")
        return SimpleNamespace(status=200 if body else 404, body=body)


def db():
    conn = sqlite3.connect(":memory:")
    conn.executescript("""
      CREATE TABLE items (id INTEGER PRIMARY KEY, url TEXT);
      CREATE TABLE events (item_id INTEGER PRIMARY KEY, starts_at TEXT, ends_at TEXT,
                           image_url TEXT, city TEXT, country TEXT);
    """)
    rows = [
        (1, "https://ex.com/Stage-Vincennes.pdf", None, "Paris Vincennes", "FR"),
        (2, "https://ex.com/Stage-Vincennes.pdf#1", None, "Paris Vincennes", "FR"),  # outra data
        (3, "https://ex.com/Stage-Paques.pdf", "https://ex.com/push.jpg", "Paris", "FR"),  # cartaz da fonte
        (4, "https://ex.com/page.html", None, "Lyon", "FR"),                    # não é PDF
        (5, "https://ex.com/sumiu.pdf", None, "Nice", "FR"),                     # 404
        (6, "https://ex.com/Stage-Vincennes.pdf#2", None, None, "CH"),          # link errado na fonte
    ]
    for i, url, img, city, country in rows:
        conn.execute("INSERT INTO items VALUES (?,?)", (i, url))
        conn.execute("INSERT INTO events VALUES (?, date('now','+10 day'), NULL, ?, ?, ?)",
                     (i, img, city, country))
    return conn


def test_render_first_page_is_small_webp():
    out = posters.render_first_page(make_pdf("navy"))
    img = Image.open(io.BytesIO(out))
    assert img.format == "WEBP" and img.width == 480


def test_render_pending_groups_and_skips(tmp_path):
    conn = db()
    f = FakeFetcher({"https://ex.com/Stage-Vincennes.pdf": make_pdf("olive")})
    stats = posters.render_pending(conn, f, out_dir=tmp_path)
    assert f.calls.count("https://ex.com/Stage-Vincennes.pdf") == 1   # 1 download p/ 2 datas
    assert "https://ex.com/Stage-Paques.pdf" not in f.calls            # imagem da fonte manda
    assert stats["rendered"] == 1 and stats["events"] == 2 and stats["errors"] == 1
    imgs = dict(conn.execute("SELECT item_id, image_url FROM events"))
    assert imgs[1] == imgs[2] and imgs[1].startswith("cartazes/") and imgs[1].endswith(".webp")
    assert (tmp_path / imgs[1].removeprefix("cartazes/")).exists()
    assert imgs[3] == "https://ex.com/push.jpg" and imgs[4] is None and imgs[5] is None
    assert imgs[6] is None                    # Suíça não herda o cartaz de Vincennes


def test_minority_place_loses_previous_generated_poster(tmp_path):
    conn = db()
    conn.execute("UPDATE events SET image_url='cartazes/velho.webp' WHERE item_id=6")
    posters.render_pending(conn, FakeFetcher({"https://ex.com/Stage-Vincennes.pdf": make_pdf("olive")}), out_dir=tmp_path)
    assert conn.execute("SELECT image_url FROM events WHERE item_id=6").fetchone()[0] is None


def test_new_pdf_replaces_and_cleans_old_thumbnail(tmp_path):
    conn = db()
    posters.render_pending(conn, FakeFetcher({"https://ex.com/Stage-Vincennes.pdf": make_pdf("olive")}), out_dir=tmp_path)
    old = conn.execute("SELECT image_url FROM events WHERE item_id=1").fetchone()[0]
    stats = posters.render_pending(conn, FakeFetcher({"https://ex.com/Stage-Vincennes.pdf": make_pdf("maroon")}), out_dir=tmp_path)
    new = conn.execute("SELECT image_url FROM events WHERE item_id=1").fetchone()[0]
    assert new != old and stats["removed"] == 1
    assert not (tmp_path / old.removeprefix("cartazes/")).exists()
