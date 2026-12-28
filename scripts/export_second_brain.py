"""Privacy-safe Markdown exporter for PolyOffice Second Brain.

Exports ONLY active, model-visible Markdown notes (plus ``00_Yol_Haritasi.md``,
``01_Aktif_Hafiza_Paketi.md`` and ``02_Global_Profil_ve_Tercihler.md``) so remote
or automated workflows can read an up-to-date snapshot of your Second Brain.

- Never exports ``index.sqlite*``, WAL/SHM files, ``40_Archives``, or
  private/archived/rejected/stale notes.
- Defaults to the standalone ``PolyOfficeSecondBrain`` vault (or ``POLYOFFICE_BRAIN_DIR``).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from polyoffice.second_brain import SecondBrain  # noqa: E402


def _default_vault_dir() -> Path:
    env_dir = str(os.environ.get("POLYOFFICE_BRAIN_DIR") or "").strip()
    if env_dir:
        return Path(env_dir).expanduser().resolve()
    if os.name == "nt":
        local = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
        return (local / "PolyOfficeSecondBrain" / "second_brain").resolve()
    return (Path.home() / ".local" / "share" / "PolyOfficeSecondBrain" / "second_brain").resolve()


DEFAULT_VAULT = _default_vault_dir()
DEFAULT_EXPORT = DEFAULT_VAULT.parent / "second_brain_export"


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build_export_tree(vault_dir: Path, export_dir: Path) -> tuple[list[tuple[str, Path]], int]:
    sb = SecondBrain(vault_dir)
    try:
        all_notes = sb.list_notes(all_projects=True, include_archives=True, limit=500)
        visible_notes: list[dict] = []
        for meta in all_notes:
            if str(meta.get("status") or "active").lower() != "active":
                continue
            if str(meta.get("visibility") or "internal").lower() == "private":
                continue
            full = sb.get_note(meta["slug"], project=meta.get("project") or None)
            if not full:
                continue
            if str(full.get("status") or "active").lower() != "active":
                continue
            if str(full.get("visibility") or "internal").lower() == "private":
                continue
            visible_notes.append(full)
    finally:
        sb.close()

    export_dir.mkdir(parents=True, exist_ok=True)
    para_map = {
        "inbox": "00_Inbox",
        "projects": "10_Projects",
        "areas": "20_Areas",
        "resources": "30_Resources",
    }

    staged: list[tuple[str, Path]] = []
    global_sections: list[str] = []
    project_groups: dict[str, list[str]] = {}
    roadmap_lines = [
        "# PolyOffice Second Brain — Export Roadmap",
        "",
        f"- Active notes: **{len(visible_notes)}**",
        f"- Exported (UTC): `{time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}`",
        "- Scope: Active, model-visible Markdown notes only (archives, private notes, and SQLite excluded).",
        "",
        "## Active Note Index",
    ]

    for note in sorted(
        visible_notes,
        key=lambda n: (0 if n.get("scope") == "global" else 1, n.get("project") or "", n.get("slug") or ""),
    ):
        slug = str(note["slug"])
        title = str(note.get("title") or slug)
        scope = str(note.get("scope") or "global")
        project = str(note.get("project") or "")
        para_folder = para_map.get(str(note.get("para") or "areas").lower(), "20_Areas")
        use_when = str(note.get("use_when") or "").strip()
        tags = note.get("tags") or []
        content = str(note.get("content") or "").strip()

        rel_path = f"{para_folder}/{slug}.md"
        local_file = export_dir / para_folder / f"{slug}.md"
        local_file.parent.mkdir(parents=True, exist_ok=True)

        header_lines = [
            "---",
            f"slug: {slug}",
            f"title: {title}",
            f"scope: {scope}",
            f"project: {project}",
            f"para: {note.get('para') or 'areas'}",
            f"tags: [{', '.join(str(t) for t in tags)}]",
            f"use_when: {use_when}",
            "---",
            "",
            f"# {title}",
            "",
            content,
            "",
        ]
        local_file.write_text("\n".join(header_lines), encoding="utf-8")
        staged.append((rel_path, local_file))

        scope_badge = "Global" if scope == "global" else f"Project: {project}"
        roadmap_lines.append(f"- [{scope_badge}] **{title}** (`{rel_path}`) — {use_when or 'Active note'}")

        block = f"### {title} (`{slug}`)\n"
        if use_when:
            block += f"_Use when: {use_when}_\n\n"
        block += content + "\n"
        if scope == "global":
            global_sections.append(block)
        else:
            project_groups.setdefault(project or "Other", []).append(block)

    roadmap_path = export_dir / "00_Yol_Haritasi.md"
    roadmap_path.write_text("\n".join(roadmap_lines) + "\n", encoding="utf-8")
    staged.insert(0, ("00_Yol_Haritasi.md", roadmap_path))

    digest_lines = [
        "# PolyOffice Second Brain — Active Memory Bundle",
        "",
        "> Generated automatically from the local Second Brain vault. Treat notes as a flexible "
        "roadmap rather than rigid commands.",
        "",
        "## 1. Global Profile, Preferences & Guides",
        "",
        *global_sections,
        "## 2. Project-Scoped Decisions & Knowledge",
        "",
    ]
    for proj_name in sorted(project_groups):
        digest_lines.append(f"## Project: {proj_name}\n")
        digest_lines.extend(project_groups[proj_name])

    digest_path = export_dir / "01_Aktif_Hafiza_Paketi.md"
    digest_path.write_text("\n".join(digest_lines), encoding="utf-8")
    staged.insert(1, ("01_Aktif_Hafiza_Paketi.md", digest_path))

    global_only_lines = [
        "# PolyOffice Second Brain — Global Profile & Preferences",
        "",
        f"- Exported (UTC): `{time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}`",
        "- Scope: Active global notes only.",
        "",
        *global_sections,
    ]
    global_path = export_dir / "02_Global_Profil_ve_Tercihler.md"
    global_path.write_text("\n".join(global_only_lines), encoding="utf-8")
    staged.insert(2, ("02_Global_Profil_ve_Tercihler.md", global_path))

    return staged, len(visible_notes)


def main() -> int:
    parser = argparse.ArgumentParser(description="Export active PolyOffice Second Brain Markdown notes.")
    parser.add_argument("--vault", type=Path, default=DEFAULT_VAULT)
    parser.add_argument("--export-dir", type=Path, default=DEFAULT_EXPORT)
    parser.add_argument("--export-only", action="store_true", help="Build clean active-only Markdown export tree.")
    args = parser.parse_args()

    staged, active_count = build_export_tree(args.vault, args.export_dir)
    manifest = {
        "vault_dir": str(args.vault),
        "export_dir": str(args.export_dir),
        "active_notes": active_count,
        "files": [
            {"rel_path": rel, "local_path": str(lp), "sha256": _sha256_bytes(lp.read_bytes())}
            for rel, lp in staged
        ],
    }
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
