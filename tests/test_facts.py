import json
from pathlib import Path

import pytest

from reflip.facts import diff, language, lexicon_js, lexicon_language, sentences

CASES = json.loads((Path(__file__).parent / "fixtures" / "facts-cases.json").read_text())


@pytest.mark.parametrize("case", CASES, ids=[c["name"] for c in CASES])
def test_shared_cases(case):
    d = diff(case["a"], case["b"], case["lang"])
    assert d["altered"] == case["altered"], d
    for part in ("numbers", "names", "quantifiers", "negations"):
        if part in case:
            assert d[part] == case[part], (part, d[part])


def test_the_same_text_changes_nothing():
    text = CASES[1]["a"]
    d = diff(text, text, "en")
    assert d["altered"] == 0 and sentences(d) == ["No number, name, quantifier or negation word changed."]


def test_sentences_say_what_changed():
    lines = sentences(diff(CASES[1]["a"], CASES[1]["b"], "en"))
    assert lines[0].startswith("3 facts changed")
    assert "Numbers: gone 18, 412; new 16." in lines


def test_the_browser_reads_the_same_lexicon():
    js = Path(__file__).resolve().parent.parent / "docs" / "app" / "facts-lexicon.js"
    assert js.read_text() == lexicon_js(), "regenerate it with reflip.facts.lexicon_js()"


@pytest.mark.parametrize("lang,text,value", [
    ("en", "We sold half a million loaves.", ["500000"]), ("en", "It took half a dozen people.", []),
    ("it", "Costa mezzo milione di euro.", ["500000"]), ("es", "Cuesta medio millón de euros.", ["500000"]),
    ("it", "Il 7 per cento dei soci.", ["7"]), ("es", "El 7 por ciento de los socios.", ["7"]), ("en", "Some 7 per cent of members.", ["7"])])
def test_halves_and_percentages(lang, text, value):
    d = diff(text, "", lang)
    assert d["numbers"]["missing"] == value


def test_a_lost_not_is_never_called_no_change():
    d = diff("We do not use frozen dough.", "We use frozen dough.", "en")
    head = sentences(d)[0]
    assert d["altered"] == 0 and "negation words did" in head
    assert "negation word changed" in sentences(diff("We use it.", "We use it.", "en"))[0]


def test_one_fact_is_one_fact():
    assert sentences(diff("It has 12 rooms and a garden.", "It has a garden.", "en"))[0].startswith("1 fact changed")


SHORT = json.loads((Path(__file__).parent / "fixtures" / "short-languages.json").read_text())


@pytest.mark.parametrize("text,lang", SHORT)
def test_the_language_of_a_short_sentence(text, lang):
    assert lexicon_language(text) == lang
    assert language(text) == lang
