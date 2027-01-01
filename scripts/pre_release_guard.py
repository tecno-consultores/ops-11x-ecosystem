#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores)
"""Deterministic Pre-Release Anti-Regression Guard (G1-G5) for the Ops-11X Ecosystem."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

_FORBIDDEN_LINUX_PACKAGER_RE = re.compile(
    r"\b(?:nfpm|fpm|dpkg-deb\s+--build|rpmbuild)\b|Dockerfile\.packager"
)
_UNPINNED_IMAGE_RE = re.compile(
    r"image:\s*sinfallas/[A-Za-z0-9._-]+:[A-Za-z0-9._-]+\s*$"
)
_NPM_PACK_RE = re.compile(r"\bnpm\s+pack\b")
_SECRET_LEAK_RE = re.compile(
    r"(?:ghp_[A-Za-z0-9]{36}|glpat-[A-Za-z0-9_-]{20,}|npm_[A-Za-z0-9]{36}|pypi-[A-Za-z0-9_-]{40,})"
)
_CROSS_LICENSE_IMPORT_RE = re.compile(
    r"^\s*(?:from|import)\s+(?:hostgrid|mygit)\b", re.MULTILINE
)


@dataclass(frozen=True)
class GuardFinding:
    """Single deterministic check result for G1-G5 or license isolation."""

    guard_id: str
    repo: str
    status: str
    detail: str


def check_g1_changelog(repo_root: Path) -> GuardFinding:
    """G1: Verify CHANGELOG.md (and CHANGELOG.es.md if present) preserves ## [Unreleased]."""
    missing: list[str] = []
    for name in ("CHANGELOG.md", "CHANGELOG.es.md"):
        ch = repo_root / name
        if ch.is_file():
            text = ch.read_text(encoding="utf-8")
            if not re.search(r"^##\s+\[Unreleased\]", text, re.MULTILINE):
                missing.append(name)
    if missing:
        return GuardFinding(
            "G1",
            repo_root.name,
            "FAIL",
            f"Missing '## [Unreleased]' heading in: {', '.join(missing)}",
        )
    if not (repo_root / "CHANGELOG.md").is_file():
        return GuardFinding("G1", repo_root.name, "SKIP", "No CHANGELOG.md present")
    return GuardFinding(
        "G1", repo_root.name, "PASS", "CHANGELOG preserves '## [Unreleased]'"
    )


def check_g2_node_pack_and_pinning(repo_root: Path) -> GuardFinding:
    """G2: Ensure Node repos avoid bare `npm pack` (use pnpm pack under npm-shield)."""
    pkg = repo_root / "package.json"
    if not pkg.is_file():
        return GuardFinding("G2", repo_root.name, "SKIP", "Non-Node repository")
    offenders: list[str] = []
    for rel in ("Makefile", "scripts/qa.sh", "scripts/publicar-mcp.sh"):
        p = repo_root / rel
        if p.is_file() and _NPM_PACK_RE.search(p.read_text(encoding="utf-8")):
            offenders.append(rel)
    if offenders:
        return GuardFinding(
            "G2",
            repo_root.name,
            "FAIL",
            f"Deprecated 'npm pack' found (use pnpm pack): {', '.join(offenders)}",
        )
    return GuardFinding(
        "G2", repo_root.name, "PASS", "Node packaging uses pnpm-compatible flow"
    )


def check_g3_compose_digest_pinning(repo_root: Path) -> GuardFinding:
    """G3: Verify QA compose manifests pin sinfallas/* images by @sha256 digest."""
    compose_files = sorted(repo_root.glob("docker-compose*.yml"))
    if not compose_files:
        return GuardFinding("G3", repo_root.name, "SKIP", "No docker-compose*.yml")
    unpinned: list[str] = []
    for cf in compose_files:
        for line in cf.read_text(encoding="utf-8").splitlines():
            if _UNPINNED_IMAGE_RE.search(line) and "@sha256:" not in line:
                unpinned.append(cf.name)
                break
    if unpinned:
        return GuardFinding(
            "G3",
            repo_root.name,
            "FAIL",
            f"Unpinned sinfallas/* image without @sha256 in: {', '.join(unpinned)}",
        )
    return GuardFinding(
        "G3", repo_root.name, "PASS", "All sinfallas/* compose images pinned by digest"
    )


def _scan_text_for_raw_secrets(repo_root: Path) -> list[str]:
    hits: list[str] = []
    for ext in ("*.md", "*.yml", "*.yaml", "*.json", "*.py", "*.ts", "*.sh"):
        for path in repo_root.glob(ext):
            if not path.is_file() or path.is_symlink():
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            if _SECRET_LEAK_RE.search(text) and "qa-secret-fixture-ok" not in text:
                hits.append(path.name)
    return sorted(set(hits))


def check_g4_secret_hygiene(repo_root: Path) -> GuardFinding:
    """G4: Fail closed on unannotated raw token patterns in top-level tracked files."""
    leaks = _scan_text_for_raw_secrets(repo_root)
    if leaks:
        return GuardFinding(
            "G4",
            repo_root.name,
            "FAIL",
            f"Unannotated raw token pattern detected in: {', '.join(leaks)}",
        )
    return GuardFinding("G4", repo_root.name, "PASS", "0 raw token leaks detected")


def _find_forbidden_packagers(repo_root: Path) -> list[str]:
    hits: list[str] = []
    candidates = [
        repo_root / "Makefile",
        *sorted((repo_root / "scripts").glob("*.sh")),
        *sorted((repo_root / ".github" / "workflows").glob("*.yml")),
    ]
    for path in candidates:
        if not path.is_file() or path.is_symlink():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        if _FORBIDDEN_LINUX_PACKAGER_RE.search(text):
            hits.append(path.relative_to(repo_root).as_posix())
    return hits


def check_g5_packaging_policy(repo_root: Path) -> GuardFinding:
    """G5: Enforce Launchpad.net + Docker exclusive Linux packaging (zero nfpm/fpm/rpmbuild)."""
    hits = _find_forbidden_packagers(repo_root)
    if hits:
        return GuardFinding(
            "G5",
            repo_root.name,
            "FAIL",
            f"Forbidden non-Launchpad/Docker Linux packager in: {', '.join(hits)}",
        )
    deb_changelog = repo_root / "debian" / "changelog"
    if deb_changelog.is_file():
        first_line = deb_changelog.read_text(encoding="utf-8").splitlines()[0]
        if not re.match(r"^[a-z0-9][a-z0-9+.-]+\s+\([^)]+\)\s+\S+;", first_line):
            return GuardFinding(
                "G5",
                repo_root.name,
                "FAIL",
                "Invalid debian/changelog header format",
            )
    return GuardFinding(
        "G5",
        repo_root.name,
        "PASS",
        "Exclusive Launchpad.net/Docker packaging policy compliant",
    )


def check_license_isolation(repo_root: Path) -> GuardFinding:
    """REQ-ECO-005: Verify MIT repositories never import GPL runtime code directly."""
    lic = repo_root / "LICENSE"
    if not lic.is_file() or "MIT License" not in lic.read_text(encoding="utf-8"):
        return GuardFinding(
            "LIC-ISO", repo_root.name, "SKIP", "Non-MIT repository boundary"
        )
    offenders: list[str] = []
    for sub in ("src", "engine"):
        base = repo_root / sub
        if not base.is_dir():
            continue
        for py in base.rglob("*.py"):
            if _CROSS_LICENSE_IMPORT_RE.search(
                py.read_text(encoding="utf-8", errors="ignore")
            ):
                offenders.append(py.relative_to(repo_root).as_posix())
    if offenders:
        return GuardFinding(
            "LIC-ISO",
            repo_root.name,
            "FAIL",
            f"Cross-license runtime import detected: {', '.join(offenders)}",
        )
    return GuardFinding(
        "LIC-ISO", repo_root.name, "PASS", "0 cross-license runtime imports"
    )


def audit_repository(repo_root: Path) -> list[GuardFinding]:
    """Run G1-G5 and license isolation checks against a single repository."""
    return [
        check_g1_changelog(repo_root),
        check_g2_node_pack_and_pinning(repo_root),
        check_g3_compose_digest_pinning(repo_root),
        check_g4_secret_hygiene(repo_root),
        check_g5_packaging_policy(repo_root),
        check_license_isolation(repo_root),
    ]


def verify_chained_federation_artifacts(
    federation_bundle_path: Path,
    federation_sha256_path: Path,
    hostgrid_sarif_path: Path,
    hostgrid_sarif_sha256_path: Path,
) -> dict[str, Any]:
    """Verify artifact-only Proxmox Federation Bundle v1 -> HostGrid SARIF 2.1.0 -> Ops-11X chain."""
    bundle_bytes = federation_bundle_path.read_bytes()
    expected_bundle_sha = (
        federation_sha256_path.read_text(encoding="utf-8").strip().split()[0]
    )
    actual_bundle_sha = hashlib.sha256(bundle_bytes).hexdigest()
    if actual_bundle_sha != expected_bundle_sha:
        raise ValueError("Federation bundle SHA-256 mismatch")

    sarif_bytes = hostgrid_sarif_path.read_bytes()
    expected_sarif_sha = (
        hostgrid_sarif_sha256_path.read_text(encoding="utf-8").strip().split()[0]
    )
    actual_sarif_sha = hashlib.sha256(sarif_bytes).hexdigest()
    if actual_sarif_sha != expected_sarif_sha:
        raise ValueError("HostGrid SARIF SHA-256 mismatch")

    bundle = json.loads(bundle_bytes.decode("utf-8"))
    sarif = json.loads(sarif_bytes.decode("utf-8"))
    if bundle.get("schema_version") != "1.0":
        raise ValueError("Unsupported Federation Bundle schema_version")
    if bundle.get("producer") != "@sinfallas/mcp-proxmox-rest":
        raise ValueError("Unexpected Federation Bundle producer")
    hosts = bundle.get("hostgrid_correlation_hosts", [])
    if not isinstance(hosts, list) or not hosts:
        raise ValueError("Federation Bundle must list >=1 hostgrid_correlation_hosts")
    if sarif.get("version") != "2.1.0":
        raise ValueError("HostGrid SARIF must declare version 2.1.0")
    runs = sarif.get("runs", [])
    if not isinstance(runs, list) or not runs:
        raise ValueError("HostGrid SARIF must contain >=1 run")
    if _SECRET_LEAK_RE.search(sarif_bytes.decode("utf-8")):
        raise ValueError("SEC-06 violation: raw token pattern found inside SARIF")

    results = runs[0].get("results", [])
    error_count = sum(
        1 for r in results if isinstance(r, dict) and r.get("level") == "error"
    )
    return {
        "schema_version": "1.0.0",
        "chain": ["mcp-proxmox-rest", "HostGrid", "ops-11x"],
        "cross_license_imports": 0,
        "correlated_hosts": hosts,
        "federation_sha256": actual_bundle_sha,
        "sarif_sha256": actual_sarif_sha,
        "sarif_findings": len(results),
        "blocking_errors": error_count,
        "ops_deploy_gate_decision": "NO_GO" if error_count > 0 else "GO",
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for Pre-Release Anti-Regression Guard (G1-G5)."""
    parser = argparse.ArgumentParser(
        description="Ops-11X Ecosystem Pre-Release Anti-Regression Guard (G1-G5)"
    )
    parser.add_argument(
        "--repo", type=Path, default=Path.cwd(), help="Target repo path"
    )
    parser.add_argument(
        "--json", action="store_true", dest="as_json", help="JSON output"
    )
    args = parser.parse_args(argv)
    target = args.repo.resolve()
    if not target.is_dir():
        err = {"ok": False, "error": f"Directory not found: {target}"}
        print(json.dumps(err) if args.as_json else err["error"], file=sys.stderr)
        return 2
    findings = audit_repository(target)
    failed = [f for f in findings if f.status == "FAIL"]
    payload = {
        "schema_version": "1.0.0",
        "tool": "ops-11x-pre-release-guard",
        "ok": len(failed) == 0,
        "status": "PASS" if len(failed) == 0 else "FAIL",
        "repo": target.name,
        "failed_count": len(failed),
        "findings": [asdict(f) for f in findings],
    }
    if args.as_json:
        print(json.dumps(payload, separators=(",", ":")))
    else:
        for f in findings:
            print(f"[{f.status}] {f.guard_id} ({f.repo}): {f.detail}")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
