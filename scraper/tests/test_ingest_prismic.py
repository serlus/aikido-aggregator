"""Engine prismic do ingest: resolve a ref master e monta a busca."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ingest  # noqa: E402


class FakeFetcher:
    def __init__(self, payload, status=200):
        self.payload, self.status, self.urls = payload, status, []

    def fetch(self, url, **_):
        self.urls.append(url)
        return SimpleNamespace(status=self.status, text=json.dumps(self.payload))


SRC = {
    "id": "bruno_gonzalez_agenda",
    "engine": "prismic",
    "endpoints": {"prismic": "https://repo.cdn.prismic.io/api/v2"},
    "prismic_types": ["stagecustomtype", "stagescustomtype"],
}


def test_resolve_prismic_uses_master_ref():
    f = FakeFetcher({"refs": [{"id": "x", "ref": "PREVIEW", "isMasterRef": False},
                              {"id": "master", "ref": "aw6dl", "isMasterRef": True}]})
    url = ingest.resolve_prismic(f, SRC)
    assert f.urls == ["https://repo.cdn.prismic.io/api/v2"]
    assert url.startswith("https://repo.cdn.prismic.io/api/v2/documents/search?ref=aw6dl&q=")
    assert '[[any(document.type,["stagecustomtype","stagescustomtype"])]]' in unquote(url)
    assert url.endswith("&pageSize=100&lang=*")


def test_resolve_prismic_without_master_fails():
    try:
        ingest.resolve_prismic(FakeFetcher({"refs": []}), SRC)
    except RuntimeError as e:
        assert "master" in str(e)
    else:
        raise AssertionError("deveria falhar sem ref master")
