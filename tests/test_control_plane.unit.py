# SPDX-License-Identifier: MIT
# Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores)
"""Control-plane unit tests for ops-11x-ecosystem (G1-G5, SEC-06, SEC-17, QA-JSON-DUP-01)."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent

_BILINGUAL_DOCS: tuple[str, ...] = (
    "README",
    "ROADMAP",
    "CONTRACTS",
    "CHANGELOG",
    "TESTING",
    "SECURITY",
    "CONTRIBUTING",
    "CODE_OF_CONDUCT",
)

_CANONICAL_GITIGNORE_ENTRIES: tuple[str, ...] = (
    ".agents/ACTIVE_TASK.md",
    ".agents/.qa-evidence.json",
    ".agents/.qa-11x-version",
    ".agents/.cache/",
    ".agents/backups/",
    ".agents/proposals/",
    ".agents/artifacts/",
    ".agents/tmp/",
    ".agents/mcp_config.json",
    "graphify-out/",
    "*.11x-backup",
    "*.11x-incoming",
    ".agents/**/*.bak",
    ".env",
)

_BIDI_OR_TAG_RE = re.compile(r"[\u202a-\u202e\u2066-\u2069\U000e0000-\U000e007f]")
_HOST_PATH_RE = re.compile(r"/(?:home|Users)/[A-Za-z0-9._-]+/")


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, val in pairs:
        if key in out:
            raise ValueError(f"Duplicate JSON key: {key}")
        out[key] = val
    return out


def load_strict_json(path: Path) -> Any:
    """Parse JSON file failing closed on duplicate object keys."""
    return json.loads(
        path.read_text(encoding="utf-8"), object_pairs_hook=_reject_duplicate_keys
    )


def test_qa11x_config_v3_enterprise_contract() -> None:
    """Verify .qa-11x.json schema v3, enterprise tier, living roadmap, and FINOS CALM."""
    cfg = load_strict_json(REPO_ROOT / ".qa-11x.json")
    assert isinstance(cfg, dict)
    assert cfg.get("schemaVersion") == 3
    assert cfg.get("tier") == "enterprise"
    assert cfg.get("roadmapPolicy") == "living"
    assert cfg.get("ruleZeroEphemeralDocker") is True
    gov = cfg.get("governanceDocs", {})
    assert isinstance(gov, dict)
    assert gov.get("architecture/ops-11x-ecosystem.calm.json") == "enabled"

    calm = load_strict_json(REPO_ROOT / "architecture" / "ops-11x-ecosystem.calm.json")
    assert isinstance(calm, dict)
    assert calm.get("unique-id") == "ops-11x-ecosystem-architecture"
    assert len(calm.get("nodes", [])) >= 6
    assert len(calm.get("relationships", [])) >= 6
    assert len(calm.get("controls", {})) >= 5


def test_ai_token_budgets_agents_and_llms() -> None:
    """Verify AGENTS.md (<=8192 B) and llms.txt (<=4096 B) cognitive budgets."""
    agents_bytes = (REPO_ROOT / "AGENTS.md").stat().st_size
    llms_bytes = (REPO_ROOT / "llms.txt").stat().st_size
    assert 0 < agents_bytes <= 8192
    assert 0 < llms_bytes <= 4096


def test_bilingual_parity_living_roadmap_and_changelog_unreleased() -> None:
    """Verify 8/8 EN/ES doc pairs, H2 parity, living ROADMAPs, and G1 Unreleased guard."""
    for base in _BILINGUAL_DOCS:
        en_file = REPO_ROOT / f"{base}.md"
        es_file = REPO_ROOT / f"{base}.es.md"
        assert en_file.is_file(), f"Missing {base}.md"
        assert es_file.is_file(), f"Missing {base}.es.md"
        en_h2 = len(
            re.findall(r"^##\s+", en_file.read_text(encoding="utf-8"), re.MULTILINE)
        )
        es_h2 = len(
            re.findall(r"^##\s+", es_file.read_text(encoding="utf-8"), re.MULTILINE)
        )
        assert en_h2 == es_h2, f"H2 count mismatch in {base}: EN={en_h2} vs ES={es_h2}"

    for roadmap_name in ("ROADMAP.md", "ROADMAP.es.md"):
        text = (REPO_ROOT / roadmap_name).read_text(encoding="utf-8")
        assert not re.search(r"^##\s+✅", text, re.MULTILINE), (
            f"Completed milestone (## ✅) must graduate out of living {roadmap_name}"
        )
        assert not re.search(r"\|\s*100%\s*\|", text), (
            f"100% completed wave must graduate out of living {roadmap_name}"
        )

    for cl_name in ("CHANGELOG.md", "CHANGELOG.es.md"):
        cl_text = (REPO_ROOT / cl_name).read_text(encoding="utf-8")
        assert "## [Unreleased]" in cl_text, (
            f"G1 violation: missing ## [Unreleased] in {cl_name}"
        )


def test_contracts_catalog_and_sec_unicode_and_path_hygiene() -> None:
    """Verify core ecosystem repos/licenses are documented with zero SEC-06/SEC-17 leaks."""
    expected_markers = (
        "ops-11x",
        "HostGrid",
        "mcp-proxmox-rest",
        "mcp-mikrotik-rest",
        "mcp-nginx-proxy-manager",
        "mygit",
        "GPL-3.0-only",
        "GPL-2.0-only",
    )
    for contract_doc in ("CONTRACTS.md", "CONTRACTS.es.md"):
        content = (REPO_ROOT / contract_doc).read_text(encoding="utf-8")
        for marker in expected_markers:
            assert marker in content, f"{marker} missing from {contract_doc}"

    for doc_path in (
        *REPO_ROOT.glob("*.md"),
        *REPO_ROOT.glob("*.json"),
        *(REPO_ROOT / "architecture").glob("*.json"),
        *(REPO_ROOT / "docs" / "specs" / "ecosystem").glob("*.md"),
        REPO_ROOT / "llms.txt",
    ):
        raw = doc_path.read_text(encoding="utf-8")
        assert not _BIDI_OR_TAG_RE.search(raw), (
            f"SEC-17 forbidden char in {doc_path.name}"
        )
        assert not _HOST_PATH_RE.search(raw), (
            f"SEC-06 local host path leaked in {doc_path.name}"
        )


def test_wave3_ecosystem_governance_contracts() -> None:
    """Verify REQ-ECO-007..REQ-ECO-012 Wave 3 contracts, deprecations, DEB822 & AI toolchain."""
    assert not (REPO_ROOT / "specs").exists(), (
        "Temporary specs/ intake folder must be removed after promotion"
    )
    wave3_spec = (
        REPO_ROOT
        / "docs"
        / "specs"
        / "ecosystem"
        / "wave3-simplified-hybrid-delivery-and-agent-ops.spec.md"
    )
    assert wave3_spec.is_file(), (
        "Wave 3 EARS spec must be promoted to docs/specs/ecosystem/"
    )
    spec_text = wave3_spec.read_text(encoding="utf-8")
    for req_id in (
        "REQ-ECO-007",
        "REQ-ECO-008",
        "REQ-ECO-009",
        "REQ-ECO-010",
        "REQ-ECO-011",
        "REQ-ECO-012",
    ):
        assert req_id in spec_text, f"Missing {req_id} in promoted Wave 3 spec"

    # REQ-ECO-007 & REQ-ECO-009: Wave 3 order + legacy deprecation in ROADMAP & CONTRACTS
    for doc in ("ROADMAP.md", "ROADMAP.es.md", "CONTRACTS.md", "CONTRACTS.es.md"):
        txt = (REPO_ROOT / doc).read_text(encoding="utf-8")
        for marker in ("midocker", "myapt", "precicd", "cicd", "2.2.0", "2.0.0"):
            assert marker in txt, f"Missing Wave 3 marker {marker!r} in {doc}"

    # REQ-ECO-008: Ownership & v2.0.0 freeze ledger in CONTRACTS.{md,es.md}
    for doc in ("CONTRACTS.md", "CONTRACTS.es.md"):
        txt = (REPO_ROOT / doc).read_text(encoding="utf-8")
        assert "v2.0.0-freeze.json" in txt
        assert "proxmox_provision_guest" in txt

    # REQ-ECO-010: AI-agent toolchain readiness checklist in AGENTS.md
    agents_txt = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
    for tool in ("mygit", "`gh`", "`glab`", "`tofu`", "QA-GIT-GATE-01", "Safe Mode v2"):
        assert tool in agents_txt, f"Missing agent readiness item {tool!r} in AGENTS.md"

    # REQ-ECO-011: Native DEB822 bootstrap (pinned fingerprint, zero add-apt-repository install)
    for doc in ("README.md", "README.es.md"):
        txt = (REPO_ROOT / doc).read_text(encoding="utf-8")
        assert "6CBDF4AC1D98F36A67068B77AF4A89A7FBBEBFF2" in txt
        assert "sinfallas-stuff.sources" in txt
        assert "apt-get install -y myapt" in txt
        assert "apt-get install -y software-properties-common" not in txt
        assert "add-apt-repository ppa:" not in txt


def test_canonical_gitignore_and_docker_qa_compose_hygiene() -> None:
    """Verify .gitignore includes all canonical 11X entries and docker-compose.qa.yml is pinned."""
    gi_lines = {
        ln.strip()
        for ln in (REPO_ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.strip().startswith("#")
    }
    for required in _CANONICAL_GITIGNORE_ENTRIES:
        assert required in gi_lines, f"Missing canonical .gitignore entry: {required}"

    compose_text = (REPO_ROOT / "docker-compose.qa.yml").read_text(encoding="utf-8")
    assert "@sha256:" in compose_text
    assert "network_mode: none" in compose_text
    assert "read_only: true" in compose_text
    assert "no-new-privileges:true" in compose_text
    assert "/var/run/docker.sock" not in compose_text
