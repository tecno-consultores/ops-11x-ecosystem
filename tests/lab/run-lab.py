#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores)
"""QA-LAB-11X-STD offline laboratory runner for ops-11x-ecosystem."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
SCENARIOS_DIR = Path(__file__).resolve().parent / "scenarios"
BILINGUAL_BASES = (
    "README",
    "ROADMAP",
    "CONTRACTS",
    "CHANGELOG",
    "TESTING",
    "SECURITY",
    "CONTRIBUTING",
    "CODE_OF_CONDUCT",
)


def _load_strict_json(raw: str) -> Any:
    def _no_dups(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for k, v in pairs:
            if k in out:
                raise ValueError(f"QA-JSON-DUP-01: duplicate key '{k}'")
            out[k] = v
        return out

    return json.loads(raw, object_pairs_hook=_no_dups)


def _snapshot_tree_sha256(root: Path) -> str:
    h = hashlib.sha256()
    for p in sorted(root.rglob("*")):
        if ".git" in p.parts or "__pycache__" in p.parts:
            continue
        rel = p.relative_to(root).as_posix()
        if p.is_file() and not p.is_symlink():
            h.update(
                rel.encode("utf-8") + b"\0" + hashlib.sha256(p.read_bytes()).digest()
            )
    return h.hexdigest()


def _validate_manifest_schema(doc: dict[str, Any], path: Path) -> None:
    required = {
        "schema_version",
        "scenario_id",
        "mode",
        "reference_date",
        "clock_phase",
        "expected_exit",
        "required_rules",
        "forbidden_rules",
        "runtime_assertions",
        "security_invariants",
    }
    missing = required - set(doc.keys())
    if missing:
        raise AssertionError(f"{path}: missing QA-LAB-11X-STD keys {sorted(missing)}")
    ra = doc["runtime_assertions"]
    if not (
        ra.get("forbid_silent_skip") is True and ra.get("zero_footprint_sha256") is True
    ):
        raise AssertionError(
            f"{path}: runtime_assertions must enable forbid_silent_skip & zero_footprint_sha256"
        )


def _audit_control_plane(target: Path) -> tuple[int, list[str]]:
    rules: list[str] = []
    try:
        cfg = _load_strict_json((target / ".qa-11x.json").read_text(encoding="utf-8"))
        if (
            not isinstance(cfg, dict)
            or cfg.get("schemaVersion") != 3
            or cfg.get("tier") != "enterprise"
        ):
            rules.append("INVALID_CONFIG")
    except ValueError as exc:
        if "QA-JSON-DUP-01" in str(exc):
            rules.append("QA-JSON-DUP-01")
        else:
            rules.append("INVALID_CONFIG")
    except OSError:
        rules.append("INVALID_CONFIG")

    agents = target / "AGENTS.md"
    llms = target / "llms.txt"
    if agents.is_file() and agents.stat().st_size > 8192:
        rules.append("BUDGET_EXCEEDED")
    if llms.is_file() and llms.stat().st_size > 4096:
        rules.append("BUDGET_EXCEEDED")
    if "BUDGET_EXCEEDED" not in rules and agents.is_file() and llms.is_file():
        rules.append("TOKEN_BUDGETS_OK")

    missing_pair = any(
        not (target / f"{b}.md").is_file() or not (target / f"{b}.es.md").is_file()
        for b in BILINGUAL_BASES
    )
    rules.append("MISSING_BILINGUAL_PAIR" if missing_pair else "BILINGUAL_8_PAIRS_OK")

    for rm in ("ROADMAP.md", "ROADMAP.es.md"):
        p = target / rm
        if p.is_file():
            txt = p.read_text(encoding="utf-8")
            if re.search(r"^##\s+✅", txt, re.MULTILINE) or re.search(
                r"\|\s*100%\s*\|", txt
            ):
                rules.append("GRADUATED_MILESTONE_IN_LIVING_ROADMAP")
                break

    for cl in ("CHANGELOG.md", "CHANGELOG.es.md"):
        p = target / cl
        if p.is_file() and "## [Unreleased]" not in p.read_text(encoding="utf-8"):
            rules.append("MISSING_UNRELEASED_CHANGELOG")
            break

    bad = {
        "QA-JSON-DUP-01",
        "INVALID_CONFIG",
        "BUDGET_EXCEEDED",
        "MISSING_BILINGUAL_PAIR",
        "GRADUATED_MILESTONE_IN_LIVING_ROADMAP",
        "MISSING_UNRELEASED_CHANGELOG",
    }
    return (1 if any(r in bad for r in rules) else 0), sorted(set(rules))


def _seed_minimal_cp(root: Path) -> None:
    (root / ".qa-11x.json").write_text(
        json.dumps(
            {"schemaVersion": 3, "tier": "enterprise", "roadmapPolicy": "living"}
        )
        + "\n",
        encoding="utf-8",
    )
    (root / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    (root / "llms.txt").write_text("# LLMs\n", encoding="utf-8")
    for b in BILINGUAL_BASES:
        content = f"# {b}\n\n## [Unreleased]\n" if b == "CHANGELOG" else f"# {b}\n"
        (root / f"{b}.md").write_text(content, encoding="utf-8")
        (root / f"{b}.es.md").write_text(content, encoding="utf-8")


def _run_scenario(sid: str, expected: dict[str, Any]) -> dict[str, Any]:
    with tempfile.TemporaryDirectory(prefix="ops-eco-lab-") as tmp_s:
        tmp = Path(tmp_s)
        if sid == "01-virgin-minimal-control-plane":
            _seed_minimal_cp(tmp)
            rc, rules = _audit_control_plane(tmp)
        elif sid == "02-nominal-bilingual-contracts-parity":
            rc, rules = _audit_control_plane(REPO_ROOT)
        elif sid == "03-degraded-living-roadmap-and-changelog-violation":
            _seed_minimal_cp(tmp)
            (tmp / "ROADMAP.md").write_text(
                "## ✅ Completed Wave\n| W1 | 100% |\n", encoding="utf-8"
            )
            (tmp / "CHANGELOG.md").write_text(
                "# Changelog\n\n## [1.0.0]\n", encoding="utf-8"
            )
            rc, rules = _audit_control_plane(tmp)
        elif sid == "04-trap-duplicate-json-and-oversized-budget":
            _seed_minimal_cp(tmp)
            (tmp / ".qa-11x.json").write_text(
                '{"schemaVersion":3,"tier":"enterprise","tier":"starter"}\n',
                encoding="utf-8",
            )
            (tmp / "AGENTS.md").write_text("x" * 9000, encoding="utf-8")
            rc, rules = _audit_control_plane(tmp)
        else:
            raise AssertionError(f"Unknown scenario_id: {sid}")

    assert rc == expected["expected_exit"], (
        f"{sid}: exit {rc} != {expected['expected_exit']} (rules={rules})"
    )
    for req in expected["required_rules"]:
        assert req in rules, f"{sid}: missing required rule {req} (got {rules})"
    for forb in expected["forbidden_rules"]:
        assert forb not in rules, (
            f"{sid}: forbidden rule triggered {forb} (got {rules})"
        )
    return {
        "scenario_id": sid,
        "mode": expected["mode"],
        "status": "PASS",
        "exit_code": rc,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="QA-LAB-11X-STD runner for ops-11x-ecosystem"
    )
    parser.add_argument("--scenario", default="", help="Run a single scenario_id")
    parser.add_argument(
        "--json", action="store_true", help="Emit minified JSON summary"
    )
    args = parser.parse_args(argv)

    t0 = time.monotonic()
    before_sha = _snapshot_tree_sha256(REPO_ROOT)
    manifests = sorted(SCENARIOS_DIR.glob("*/expected-findings.json"))
    if args.scenario:
        manifests = [m for m in manifests if m.parent.name == args.scenario]
    if not manifests:
        raise SystemExit("forbid_silent_skip: 0 scenarios matched")

    results: list[dict[str, Any]] = []
    for mpath in manifests:
        doc = _load_strict_json(mpath.read_text(encoding="utf-8"))
        _validate_manifest_schema(doc, mpath)
        results.append(_run_scenario(doc["scenario_id"], doc))

    after_sha = _snapshot_tree_sha256(REPO_ROOT)
    assert before_sha == after_sha, "Zero-Footprint SHA-256 violation detected"

    payload = {
        "schema_version": "1.0.0",
        "standard": "QA-LAB-11X-STD",
        "repo": "ops-11x-ecosystem",
        "status": "PASS",
        "scenarios_passed": len(results),
        "zero_footprint_sha256": after_sha[:16],
        "duration_s": round(time.monotonic() - t0, 3),
        "results": results,
    }
    if args.json:
        print(json.dumps(payload, separators=(",", ":")))
    else:
        print(
            f"PASS ops-11x-ecosystem QA-LAB-11X-STD ({len(results)}/{len(results)} scenarios, "
            f"zero-footprint={after_sha[:12]})"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
