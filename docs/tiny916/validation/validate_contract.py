#!/usr/bin/env python3
"""Validate Tiny916 project data. Does not open media, grant authority or render.

Requires Python 3.10+ and jsonschema supporting Draft 2020-12.
Usage: python3 validation/validate_contract.py [project.json] [--self-test]
"""
from __future__ import annotations

import argparse
import copy
import json
import math
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
MAX_JSON_BYTES = 2 * 1024 * 1024
MAX_DURATION_US = 24 * 60 * 60 * 1_000_000
MAX_SAFE_INTEGER = 9_007_199_254_740_991


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"Duplicate JSON key: {key}")
        obj[key] = value
    return obj


def reject_nonfinite(value):
    raise ValueError(f"Non-finite JSON number: {value}")


def read_json(path):
    with Path(path).open("rb") as stream:
        data = stream.read(MAX_JSON_BYTES + 1)
    if len(data) > MAX_JSON_BYTES:
        raise ValueError("Project exceeds the 2 MiB import limit")
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique_object,
                      parse_constant=reject_nonfinite)


SCHEMA = read_json(ROOT / "contracts/project.schema.json")
Draft202012Validator.check_schema(SCHEMA)
VALIDATOR = Draft202012Validator(SCHEMA)


def validate(project):
    """Return structural and semantic errors; availability is checked elsewhere."""
    errors = []
    for error in sorted(VALIDATOR.iter_errors(project), key=lambda e: str(list(e.path))):
        where = ".".join(str(x) for x in error.path) or "$"
        errors.append(f"{where}: {error.message}")
    if errors:
        return errors

    def require(condition, message):
        if not condition:
            errors.append(message)

    sources = {}
    for source in project["sources"]:
        key = source["assetId"]
        require(key not in sources, f"Duplicate assetId: {key}")
        sources[key] = source
        require(source["mimeType"].startswith(source["kind"] + "/"),
                f"{key}: MIME declaration must match asset kind")
        if source["durationUs"] is not None:
            require(source["durationUs"] <= MAX_DURATION_US,
                    f"{key}: declared source duration exceeds 24-hour v1 limit")

    ids, previous_end, total_duration = set(), 0, 0
    for clip in project["timeline"]["clips"]:
        key = clip["clipId"]
        require(key not in ids, f"Duplicate clipId: {key}")
        ids.add(key)
        require(clip["inUs"] < clip["outUs"], f"{key}: outUs must exceed inUs")
        require(clip["startUs"] >= previous_end,
                f"{key}: clips must be ordered and cannot overlap")
        duration = clip["outUs"] - clip["inUs"]
        end = clip["startUs"] + max(duration, 0)
        require(end <= min(MAX_SAFE_INTEGER, MAX_DURATION_US),
                f"{key}: timeline end exceeds 24-hour v1 limit")
        previous_end = end
        total_duration = max(total_duration, end)
        source = sources.get(clip["sourceId"])
        require(source is not None, f"{key}: unknown sourceId")
        if source:
            require(source["kind"] == "video", f"{key}: video track requires a video asset")
            if source["durationUs"] is not None:
                require(clip["outUs"] <= source["durationUs"],
                        f"{key}: source range exceeds declared duration")
        crop = clip.get("crop")
        if crop:
            require(all(math.isfinite(v) for v in crop.values()), f"{key}: non-finite crop")
            require(crop["x"] + crop["width"] <= 1 + 1e-12 and
                    crop["y"] + crop["height"] <= 1 + 1e-12,
                    f"{key}: crop extends outside displayed source")

    previous_end = 0
    for index, cue in enumerate(project["captions"]):
        require(cue["startUs"] < cue["endUs"], f"Caption {index}: empty or reversed interval")
        require(cue["startUs"] >= previous_end, f"Caption {index}: cues unordered or overlapping")
        require(cue["endUs"] <= total_duration, f"Caption {index}: cue outside project duration")
        require(bool(cue["text"].strip()), f"Caption {index}: blank cue")
        previous_end = cue["endUs"]

    narration = project["narration"]
    asset_id = narration["assetId"]
    if narration["kind"] == "none":
        require(asset_id is None and "text" not in narration and "locale" not in narration,
                "No-narration mode cannot contain an asset or TTS request")
    elif narration["kind"] == "tts":
        require(bool(narration.get("text", "").strip()) and "locale" in narration,
                "TTS requires nonblank text and a locale")
    else:
        require(asset_id is not None, "Imported narration requires an audio asset reference")
        require("text" not in narration, "Imported narration text belongs in captions or a separate transcript")
    if asset_id is not None:
        source = sources.get(asset_id)
        require(source is not None and source["kind"] == "audio",
                "Narration must reference an audio asset")
        if source and source["durationUs"] is not None:
            require(0 < source["durationUs"] <= total_duration,
                    "Narration must fit project duration; trim/prepare its asset explicitly")

    output = project["output"]
    required_size = {"portrait-1080p30": (1080, 1920), "portrait-720p30": (720, 1280)}[output["profile"]]
    require((output["width"], output["height"]) == required_size,
            "Output dimensions do not match the selected 9:16 profile")

    if project["status"] == "ready":
        require(bool(project["timeline"]["clips"]), "Ready projects need a nonempty video track")
        require(all(s["sha256"] is not None and s["sizeBytes"] is not None and
                    s["sizeBytes"] > 0 and s["durationUs"] is not None and
                    s["durationUs"] > 0 for s in project["sources"]),
                "Ready projects require resolved positive sizes/durations and content hashes")
        require(narration["kind"] != "tts" or asset_id is not None,
                "Ready projects require TTS to be rendered to an audio asset")
    return errors


def self_test(example):
    results = []

    def check(name, mutate=None, valid=False):
        project = copy.deepcopy(example)
        if mutate:
            mutate(project)
        errors = validate(project)
        passed = (not errors) == valid
        results.append({"name": name, "passed": passed, "expected": "accept" if valid else "reject"})
        if not passed:
            results[-1]["errors"] = errors

    def append_clip(project, start):
        project["timeline"]["clips"].append({"clipId": "clip-002", "sourceId": "source-001",
            "startUs": start, "inUs": 0, "outUs": 1_000_000, "fit": "contain"})

    def unknown_narration(project, ready=False):
        project["sources"].append({"assetId":"narration-001", "kind":"audio",
            "displayName":"Uninspected narration", "mimeType":"audio/wav",
            "sizeBytes":None, "sha256":None, "durationUs":None})
        project["narration"] = {"kind":"imported_audio", "assetId":"narration-001"}
        if ready:
            project["status"] = "ready"
            for source in project["sources"]:
                source["sha256"] = "0" * 64
                source["sizeBytes"] = 1000

    check("illustrative missing-media draft", valid=True)
    check("contiguous hard cut", lambda p: append_clip(p, 12_000_000), valid=True)
    check("gap with defined black/silent interval", lambda p: append_clip(p, 13_000_000), valid=True)
    check("720p output profile", lambda p: p["output"].update(profile="portrait-720p30", width=720, height=1280), valid=True)
    check("unresolved TTS remains draft", lambda p: p.update(narration={"kind":"tts", "assetId":None, "text":"Open sourceware", "locale":"en-US"}), valid=True)
    check("unknown source size and duration stay nullable in draft", lambda p: (p.update(status="draft"), p["sources"][0].update(sizeBytes=None, durationUs=None)), valid=True)
    check("unknown source metadata in missing-media draft", lambda p: p["sources"][0].update(sizeBytes=None, durationUs=None), valid=True)
    check("ready rejects unknown size despite declared hash", lambda p: (p.update(status="ready"), p["sources"][0].update(sha256="0"*64, sizeBytes=None)))
    check("ready rejects unknown duration despite declared hash", lambda p: (p.update(status="ready"), p["sources"][0].update(sha256="0"*64, durationUs=None)))
    check("source metadata cannot be fractional", lambda p: p["sources"][0].update(sizeBytes=1.5))
    check("source duration cannot be a string", lambda p: p["sources"][0].update(durationUs="unknown"))
    check("uninspected narration can be saved as draft", unknown_narration, valid=True)
    check("ready rejects narration with unresolved duration", lambda p: unknown_narration(p, ready=True))
    check("reverse source interval", lambda p: p["timeline"]["clips"][0].update(inUs=13_000_000))
    check("source overrun", lambda p: p["timeline"]["clips"][0].update(outUs=12_000_001))
    check("unknown asset", lambda p: p["timeline"]["clips"][0].update(sourceId="absent"))
    check("video overlap", lambda p: append_clip(p, 11_999_999))
    check("approval injection", lambda p: p.update(approval={"approved": True}))
    check("absolute path property", lambda p: p["sources"][0].update(path="/private/source.mp4"))
    check("path used as asset identifier", lambda p: p["sources"][0].update(assetId="/private/source.mp4"))
    check("unsafe integer", lambda p: p["timeline"]["clips"][0].update(startUs=MAX_SAFE_INTEGER + 1))
    check("fractional source timestamp", lambda p: p["timeline"]["clips"][0].update(inUs=0.5))
    check("malformed digest", lambda p: p["sources"][0].update(sha256="verified"))
    check("ready without hashes", lambda p: p.update(status="ready"))
    check("wrong aspect ratio", lambda p: p["output"].update(height=1280))
    check("out-of-bounds crop", lambda p: p["timeline"]["clips"][0].update(fit="cover", crop={"x":0.9,"y":0,"width":0.2,"height":1}))
    check("crop attached to contain", lambda p: p["timeline"]["clips"][0].update(crop={"x":0,"y":0,"width":1,"height":1}))
    check("caption outside timeline", lambda p: p["captions"][0].update(endUs=12_000_001))
    check("duplicate source id", lambda p: p["sources"].append(copy.deepcopy(p["sources"][0])))
    check("MIME kind mismatch", lambda p: p["sources"][0].update(mimeType="audio/mp4"))
    check("duration budget", lambda p: p["sources"][0].update(durationUs=MAX_DURATION_US + 1))
    check("fake Chimera narration provider", lambda p: p["narration"].update(provider="tinyChimera916"))
    for name, text in [("duplicate JSON key", '{"schema":"a","schema":"b"}'), ("NaN JSON number", '{"x":NaN}')]:
        try:
            json.loads(text, object_pairs_hook=unique_object, parse_constant=reject_nonfinite)
            passed = False
        except ValueError:
            passed = True
        results.append({"name":name, "passed":passed, "expected":"reject"})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?", default=str(ROOT / "contracts/example-opensourceware.tiny916.json"))
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        project = read_json(args.project)
        errors = validate(project)
    except (ValueError, OSError, UnicodeError, RecursionError) as error:
        errors = [str(error)]
    result = {"contract":"tae.motion.v1", "valid":not errors, "errors":errors,
        "scope":"JSON structure and declared cross-field invariants only; no media availability, authorization, native playback, rendering or APK tested."}
    if args.self_test:
        fixtures = read_json(ROOT / "contracts/example-opensourceware.tiny916.json")
        tests = self_test(fixtures)
        result["tests"] = tests
        result["passed"] = sum(x["passed"] for x in tests)
        result["total"] = len(tests)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if not errors and all(x["passed"] for x in result.get("tests", [])) else 1


if __name__ == "__main__":
    raise SystemExit(main())
