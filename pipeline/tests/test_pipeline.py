"""
Tests unitaires du pipeline (hors réseau) : enrichissement, parsing, build.
Lancer :  cd pipeline && python -m pytest
"""
import enrich
import build
from collectors import iamcryptoki as ic


# ---------------------------------------------------------------- enrichissement
def test_detect_programs_basic():
    assert "PRISM" in enrich.detect_programs("NSA slides explain the PRISM program")
    assert "XKEYSCORE" in enrich.detect_programs("xkeyscore_training_slides")
    assert "BOUNDLESS INFORMANT" in enrich.detect_programs("boundless_informant_faq")


def test_detect_programs_word_boundary():
    # "prismatique" ne doit PAS matcher PRISM
    assert "PRISM" not in enrich.detect_programs("effet prismatique de la lumière")


def test_detect_topics():
    topics = enrich.detect_topics("The NSA worked to track down Bitcoin users")
    assert "Cryptomonnaies" in topics


def test_resolve_outlet_typo():
    # la coquille "derspeigel" présente dans le dépôt doit se résoudre
    name, country = enrich.resolve_outlet("derspeigel")
    assert name == "Der Spiegel" and country == "DE"


def test_enrich_uses_related_article_title():
    e = {"kind": "document", "title": "Tv", "slug": "tv",
         "related_article_title": "How the NSA attacked the Tor network"}
    enrich.enrich(e)
    assert "Anonymat / Tor" in e["topics"]


# --------------------------------------------------------------------- parsing
def test_file_regex():
    m = ic.FILE_RE.search("documents/2013/20130606-thewashingtonpost__prism.pdf")
    assert m and m.groups() == ("2013", "20130606", "thewashingtonpost", "prism")


def test_row_regex():
    line = "06/06/2013 | [NSA slides explain the PRISM program](http://x.y/z) | `The Washington Post`"
    m = ic.ROW_RE.match(line)
    assert m and m.group(4) == "The Washington Post"
    assert m.group(3).startswith("http")


def test_titleize():
    assert ic._titleize("verizon_215_secondary_order") == "Verizon 215 Secondary Order"


# ----------------------------------------------------------------------- build
def test_set_display_titles_prefers_article():
    entries = [
        {"kind": "document", "title": "Prism", "related_article_title": "PRISM explained"},
        {"kind": "document", "title": "Boundless", "related_article_title": None},
    ]
    build.set_display_titles(entries)
    assert entries[0]["display_title"] == "PRISM explained"
    assert entries[0]["doc_label"] == "Prism"          # nom technique conservé
    assert entries[1]["display_title"] == "Boundless"
    assert entries[1]["doc_label"] is None


def test_content_hash_is_deterministic():
    a = [{"id": "1", "x": 2}, {"id": "0", "y": [1, 2]}]
    assert build.content_hash(a) == build.content_hash(list(a))
    assert build.content_hash(a) != build.content_hash(a + [{"id": "2"}])


def test_cross_link_attaches_article():
    entries = [
        {"kind": "revelation", "date": "2013-06-06", "publication_slug": "The Washington Post",
         "source_url": "http://x/y", "title": "PRISM explained"},
        {"kind": "document", "date": "2013-06-06", "publication_slug": "thewashingtonpost",
         "publication": "The Washington Post", "source_url": None},
    ]
    build.cross_link(entries)
    assert entries[1]["source_url"] == "http://x/y"
    assert entries[1]["related_article_title"] == "PRISM explained"
