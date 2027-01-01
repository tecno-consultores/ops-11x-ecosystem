# SPDX-License-Identifier: MIT
# Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores)
"""Unit & Chained Offline Federation E2E tests for G1-G5 Pre-Release Guard and Wave 2."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "scripts"))

import pre_release_guard as guard


def _write_sha256_sidecar(path: Path) -> Path:
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    sidecar = Path(f"{path}.sha256")
    sidecar.write_text(f"{digest}  {path.name}\n", encoding="utf-8")
    return sidecar


def test_pre_release_guard_g1_through_g5_pass_and_fail_cases(tmp_path: Path) -> None:
    """REQ-ECO-002..REQ-ECO-005: Verify G1-G5 and license isolation catch regressions."""
    good = tmp_path / "good-repo"
    (good / "scripts").mkdir(parents=True)
    (good / "debian").mkdir()
    (good / "src").mkdir()
    (good / "LICENSE").write_text("MIT License\n", encoding="utf-8")
    (good / "CHANGELOG.md").write_text(
        "# Changelog\n\n## [Unreleased]\n", encoding="utf-8"
    )
    (good / "package.json").write_text('{"name":"demo"}\n', encoding="utf-8")
    (good / "Makefile").write_text("pack:\n\tpnpm pack\n", encoding="utf-8")
    (good / "docker-compose.qa.yml").write_text(
        "services:\n  qa:\n    image: sinfallas/base-python-uv:3.15@sha256:"
        + "a" * 64
        + "\n",
        encoding="utf-8",
    )
    (good / "debian" / "changelog").write_text(
        "demo (1.0.0-1) unstable; urgency=medium\n", encoding="utf-8"
    )
    (good / "src" / "app.py").write_text("x = 1\n", encoding="utf-8")

    findings = guard.audit_repository(good)
    assert all(f.status == "PASS" for f in findings)
    assert guard.main(["--repo", str(good), "--json"]) == 0

    bad = tmp_path / "bad-repo"
    (bad / "scripts").mkdir(parents=True)
    (bad / "src").mkdir()
    (bad / "LICENSE").write_text("MIT License\n", encoding="utf-8")
    (bad / "CHANGELOG.md").write_text("# Changelog\n\n## [1.0.0]\n", encoding="utf-8")
    (bad / "package.json").write_text('{"name":"bad"}\n', encoding="utf-8")
    (bad / "Makefile").write_text(
        "pack:\n\tnpm pack\n\tnfpm pkg --packager deb\n", encoding="utf-8"
    )
    (bad / "docker-compose.qa.yml").write_text(
        "services:\n  qa:\n    image: sinfallas/base-python-uv:3.15\n",
        encoding="utf-8",
    )
    (bad / "src" / "bad.py").write_text("import hostgrid\n", encoding="utf-8")

    bad_findings = {f.guard_id: f for f in guard.audit_repository(bad)}
    assert bad_findings["G1"].status == "FAIL"
    assert bad_findings["G2"].status == "FAIL"
    assert bad_findings["G3"].status == "FAIL"
    assert bad_findings["G5"].status == "FAIL"
    assert bad_findings["LIC-ISO"].status == "FAIL"
    assert guard.main(["--repo", str(bad)]) == 1
    assert guard.main(["--repo", str(tmp_path / "nonexistent")]) == 2


def test_chained_offline_federation_e2e_proxmox_hostgrid_ops11x(tmp_path: Path) -> None:
    """REQ-ECO-005 & Wave 2 Step 7: Artifact-only Proxmox -> HostGrid -> Ops-11X E2E."""
    fed_path = tmp_path / "pve-prod.federation.json"
    fed_payload = {
        "schema_version": "1.0",
        "producer": "@sinfallas/mcp-proxmox-rest",
        "producer_version": "3.0.2",
        "target_id": "pve-prod",
        "generated_at_utc": "2026-12-31T00:00:00Z",
        "hostgrid_correlation_hosts": ["pve01.lan.example", "pve02.lan.example"],
        "cis_summary": {
            "total": 30,
            "passed": 29,
            "failed": 1,
            "fail_closed": 0,
            "score_percent": 96.7,
        },
    }
    fed_path.write_text(json.dumps(fed_payload, indent=2), encoding="utf-8")
    fed_sha = _write_sha256_sidecar(fed_path)

    sarif_go_path = tmp_path / "hostgrid-go.sarif"
    sarif_go = {
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {"name": "HostGrid", "version": "0.3.3", "rules": []}
                },
                "results": [
                    {
                        "ruleId": "osv:CVE-2026-0001",
                        "level": "warning",
                        "message": {"text": "Medium advisory on pve01.lan.example"},
                    }
                ],
            }
        ],
    }
    sarif_go_path.write_text(json.dumps(sarif_go, indent=2), encoding="utf-8")
    sarif_go_sha = _write_sha256_sidecar(sarif_go_path)

    res_go = guard.verify_chained_federation_artifacts(
        fed_path, fed_sha, sarif_go_path, sarif_go_sha
    )
    assert res_go["cross_license_imports"] == 0
    assert res_go["correlated_hosts"] == ["pve01.lan.example", "pve02.lan.example"]
    assert res_go["ops_deploy_gate_decision"] == "GO"

    sarif_nogo_path = tmp_path / "hostgrid-nogo.sarif"
    sarif_nogo = {
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {"name": "HostGrid", "version": "0.3.3", "rules": []}
                },
                "results": [
                    {
                        "ruleId": "osv:CVE-2026-9999",
                        "level": "error",
                        "message": {
                            "text": "Critical unpatched kernel on pve02.lan.example"
                        },
                    }
                ],
            }
        ],
    }
    sarif_nogo_path.write_text(json.dumps(sarif_nogo, indent=2), encoding="utf-8")
    sarif_nogo_sha = _write_sha256_sidecar(sarif_nogo_path)

    res_nogo = guard.verify_chained_federation_artifacts(
        fed_path, fed_sha, sarif_nogo_path, sarif_nogo_sha
    )
    assert res_nogo["blocking_errors"] == 1
    assert res_nogo["ops_deploy_gate_decision"] == "NO_GO"

    fed_sha.write_text("0" * 64 + "  pve-prod.federation.json\n", encoding="utf-8")
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        guard.verify_chained_federation_artifacts(
            fed_path, fed_sha, sarif_go_path, sarif_go_sha
        )
