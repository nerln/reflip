"""What the user is told, from a calibration written by hand so every answer is predictable."""
import json

import pytest

from reflip import detect_assess as da

LONG_EN = ("The council met on Tuesday to discuss the new bike lanes. " * 20).strip()
SHORT_EN = "The council met on Tuesday and the plan was approved by most of the members there."


def calib(allowed=True):
    bucket = {"threshold": -0.92, "human_scores": sorted([-1.1 + i * 0.0018 for i in range(100)])}
    cell = {"allowed": allowed, "why": "AUROC lower bound 0.70, under 0.85" if not allowed else "fine",
            "auroc": 0.95, "auroc_low": 0.9 if allowed else 0.7, "tpr": 0.8, "fpr": 0.003,
            "fpr_upper": 0.016, "n_human": 300}
    return {"v": 1, "pair": "qwen2.5-0.5b", "detector": "binoculars", "fpr": 0.01,
            "words": {"short": [40, 99], "medium": [100, 300], "long": [301, 600]},
            "buckets": {b: bucket for b in ("short", "medium", "long")},
            "cells": {f"{l}/{b}": cell for l in ("en", "it", "es") for b in ("short", "medium", "long")},
            "logistic": None}


def feats(binoculars):
    return {"binoculars": binoculars, "nll_obs": 2.0, "fdg_oo": 1.0, "fdg_po": 1.0, "burstiness": 0.5}


def test_too_short_is_refused_with_the_measured_floor():
    a = da.assess("Only a few words here.", None, calib())
    assert a["verdict"] is None and "40" in a["refused"]


def test_unknown_language_is_refused():
    a = da.assess("Der Rat hat am Dienstag die neuen Radwege beschlossen und alle waren dafür " * 5, None, calib())
    assert a["refused"] and "Italian, Spanish or English" in a["refused"]


def test_machine_like_text_crosses_the_threshold():
    a = da.assess(LONG_EN, feats(0.85), calib())
    assert a["verdict"] == "machine-like"
    assert a["human_tail"]["count"] == 0 and a["human_tail"]["of"] == 100
    assert a["human_tail"]["high"] < 0.05                      # Wilson upper bound on 0 of 100
    assert "p_machine_at_even_odds" not in a                   # no probability (PREREG amendment)
    assert any("1.6%" in line for line in da.sentences(a))


def test_human_like_text_is_no_evidence_not_proof():
    a = da.assess(LONG_EN, feats(1.05), calib())
    assert a["verdict"] == "no evidence"
    assert a["human_tail"]["share"] > 0.5
    assert any("not proof" in s for s in da.sentences(a))


def test_disallowed_cell_refuses_but_still_reports_the_tail():
    a = da.assess(LONG_EN, feats(0.85), calib(allowed=False))
    assert a["verdict"] is None and "0.85" in a["refused"]
    assert a["human_tail"] is not None


def test_every_answer_carries_the_vendor_watermark_note():
    for text, f in ((SHORT_EN, None), (LONG_EN, feats(0.9)), ("x", None)):
        a = da.assess(text, f, calib())
        assert "Anthropic" in a["note"] and "secrets" in a["note"]
        assert da.sentences(a)[-1] == da.VENDOR_NOTE


def test_longer_than_measured_is_filed_as_long():
    assert da.bucket_for(2000, calib()) == "long"
    assert da.bucket_for(30, calib()) is None


def test_the_answer_is_json_without_the_text():
    a = da.assess(LONG_EN, feats(0.9), calib())
    blob = json.dumps(a)
    assert "council met" not in blob                           # numbers only, never the text


def test_no_evidence_says_how_much_the_threshold_misses():
    a = da.assess(LONG_EN, feats(1.05), calib())
    assert any("caught 80% of the machine texts" in line for line in da.sentences(a))


def test_a_handful_of_learner_essays_is_not_reported_as_a_rate():
    c = calib()
    c["learners"] = {"human_l2/en/medium": {"n": 1, "fp": 1, "fpr": 1.0, "fpr_upper": 1.0}}
    said = " ".join(da.sentences(da.assess(LONG_EN, feats(1.05), c)))
    assert "only 1 of this length" in said and "100" not in said.split("second language")[1]


def test_the_shipped_calibrations_are_the_second_round_and_match_its_published_summary():
    from pathlib import Path
    root = Path(da.__file__).resolve().parent.parent
    summary = json.loads((root / "data/results/detect-v2/summary.json").read_text())
    for path, pair, given in ((root / "reflip/detect_calibration.json", "qwen2.5-1.5b", {"en/long", "it/long", "es/long"}),
                              (root / "docs/app/calibration-browser.json", "qwen2.5-0.5b-q4f16", {"it/long", "es/long"})):
        c = json.loads(path.read_text())
        assert c["v"] == 2 and c["pair"] == pair and c["fpr"] == 0.005
        assert {k for k, v in c["cells"].items() if v["allowed"]} == given
        for k, cell in c["cells"].items():
            assert cell["tpr"] == summary[pair]["cells"][k]["tpr"] and cell["fpr"] == summary[pair]["cells"][k]["fpr"]
        for b, x in c["buckets"].items():
            assert len(x["human_scores"]) == 750 and x["threshold"] == summary[pair]["thresholds"][b]["main"]


def test_the_table_of_the_readme_is_the_one_that_was_measured():
    from pathlib import Path
    root = Path(da.__file__).resolve().parent.parent
    cells = json.loads((root / "data/results/detect-v2/summary.json").read_text())["qwen2.5-1.5b"]["cells"]
    for page in ("README.md", "docs/index.html"):
        text = (root / page).read_text()
        for lang in ("en", "it", "es"):
            c = cells[f"{lang}/long"]
            assert f"{c['auroc']:.2f}, verdict given" in text
            assert f"catches {c['tpr']:.0%}, flagged {c['fp']} of {c['n_human']}" in text, (page, lang)
