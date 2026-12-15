#!/usr/bin/env python3
"""Repository checks for agent-dispatch. Run from anywhere: python3 scripts/check.py

1. Frontmatter: each packaged skill has a valid name, description and version.
2. EN/ES parity: every English doc has a Spanish twin with the same structure (headings,
   tables, lists, code blocks). For SKILL.md also the same numbered headings, inline code
   and numbers (in prose and in code blocks) in each section, so a rule changed in one
   language fails until the other follows.
3. Links: every relative link, image, anchor and absolute link into this repository resolves
   (Markdown, HTML and the URLs inside code blocks, such as the install commands).
4. Length: SKILL.md stays under the word limit, so loading it does not eat the context.
5. Distribution: each marketplace entry exposes one named skill under skills/, with matching
   manifest, download, version, install commands and project paths in the README.

Needs Python 3.9+ and PyYAML. Exits 1 on any error.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
REPO = "Octonove/agent-dispatch"

SKILL_EN = "skills/agent-dispatch/SKILL.md"
SKILL_ES = "es/skills/agent-dispatch-es/SKILL.md"
# Whole file, frontmatter included. Measured on the Spanish version, the longer one.
MAX_SKILL_WORDS = 1300
# Agent Skills spec (agentskills.io): name and description limits, allowed keys.
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_NAME = 64
MAX_DESCRIPTION = 1024
ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}


errors: list[str] = []


def error(path: str, msg: str) -> None:
    errors.append(f"{path}: {msg}")


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


# --- Markdown parsing ------------------------------------------------------------------

FENCE_RE = re.compile(r"^(```|~~~)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
TABLE_SEP_RE = re.compile(r"^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
NUMBERED_RE = re.compile(r"^\s*\d+[.)]\s+")
BULLET_RE = re.compile(r"^\s*[-*+]\s+")
INLINE_CODE_RE = re.compile(r"(`+)(.+?)\1")
NUMBER_RE = re.compile(r"\d+(?:[.,]\d+)?")


def split_frontmatter(text: str) -> tuple[str | None, str]:
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    return text[4:end], text[end + 5:]


def sections(body: str) -> list[dict]:
    """Split a Markdown body into sections, one per heading, with a structural summary."""
    out: list[dict] = []
    cur = {"heading": "(top)", "level": 0, "lines": [], "code": [], "code_text": []}
    in_fence = False
    fence_lines = 0
    for line in body.splitlines():
        if FENCE_RE.match(line.strip()):
            if in_fence:
                cur["code"].append(fence_lines)
            in_fence, fence_lines = not in_fence, 0
            continue
        if in_fence:
            fence_lines += 1
            cur["code_text"].append(line)
            continue
        m = HEADING_RE.match(line)
        if m:
            out.append(cur)
            cur = {"heading": m.group(2), "level": len(m.group(1)), "lines": [], "code": [],
                   "code_text": []}
            continue
        cur["lines"].append(line)
    out.append(cur)
    for sec in out:
        sec["summary"] = summarize(sec)
    return out


def summarize(sec: dict) -> dict:
    tables, rows, cols = [], 0, 0
    numbered = bullets = images = 0
    for line in sec["lines"] + [""]:
        s = line.strip()
        if s.startswith("|"):
            if not TABLE_SEP_RE.match(s):
                rows += 1
                cols = max(cols, s.strip("|").count("|") + 1)
            continue
        if rows:
            tables.append((rows, cols))
            rows, cols = 0, 0
        if NUMBERED_RE.match(line):
            numbered += 1
        elif BULLET_RE.match(line):
            bullets += 1
        images += len(re.findall(r"!\[", line)) + len(re.findall(r"<img\s", line))
    number = re.match(r"^(\d+[a-z]?)[.)]?\s", sec["heading"])
    return {
        "level": sec["level"],
        "number": number.group(1) if number else None,
        "tables (rows, columns)": tables,
        "numbered items": numbered,
        "bullets": bullets,
        "images": images,
        "code blocks (lines each)": sec["code"],
    }


def prose(sec: dict) -> str:
    return "\n".join(sec["lines"])


def inline_code(text: str) -> Counter:
    return Counter(m.group(2).strip() for m in INLINE_CODE_RE.finditer(text))


def numbers(text: str) -> Counter:
    # Numbers outside inline code, digits only: "at most 5 findings", "cap: 1 fix round".
    return Counter(NUMBER_RE.findall(INLINE_CODE_RE.sub(" ", text)))


# --- 1. Frontmatter --------------------------------------------------------------------

def check_frontmatter(rel: str) -> dict | None:
    if not (ROOT / rel).is_file():
        error(rel, "missing skill")
        return None
    raw, body = split_frontmatter(read(rel))
    if not body.strip():
        error(rel, "empty skill body")
    if raw is None:
        error(rel, "no YAML frontmatter: the file must start with '---' and close it with '---'")
        return None
    try:
        data = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        error(rel, f"frontmatter is not valid YAML: {exc}")
        return None
    if not isinstance(data, dict):
        error(rel, "frontmatter must be a YAML mapping")
        return None
    unknown = set(map(str, data)) - ALLOWED_KEYS
    if unknown:
        error(rel, f"unknown frontmatter keys {sorted(unknown)}; allowed: {sorted(ALLOWED_KEYS)}")
    name, desc = data.get("name"), data.get("description")
    if not isinstance(name, str) or not NAME_RE.match(name) or len(name) > MAX_NAME:
        error(rel, f"name {name!r} must be lowercase letters, digits and single hyphens, "
                   f"at most {MAX_NAME} characters")
    if not isinstance(desc, str) or not desc.strip():
        error(rel, "description is missing or empty")
    else:
        if len(desc) > MAX_DESCRIPTION:
            error(rel, f"description is {len(desc)} characters; the limit is {MAX_DESCRIPTION}")
        if "<" in desc or ">" in desc:
            error(rel, "description must not contain '<' or '>'")
    return data


# --- 2. EN/ES parity -------------------------------------------------------------------

def doc_pairs() -> list[tuple[str, str]]:
    pairs = [(SKILL_EN, SKILL_ES)]
    english = [ROOT / "README.md"] + sorted((ROOT / "examples").glob("*.md")) \
        + sorted((ROOT / "docs").glob("*.md"))
    for path in english:
        if path.name.endswith(".es.md"):
            continue
        twin = path.with_name(path.name[:-3] + ".es.md")
        rel, rel_twin = path.relative_to(ROOT).as_posix(), twin.relative_to(ROOT).as_posix()
        if twin.exists():
            pairs.append((rel, rel_twin))
        else:
            error(rel, f"no Spanish twin: create {rel_twin}")
    for twin in sorted(ROOT.rglob("*.es.md")):
        if ".git" in twin.parts:
            continue
        en = twin.with_name(twin.name[: -len(".es.md")] + ".md")
        if not en.exists():
            error(twin.relative_to(ROOT).as_posix(), f"no English twin: {en.relative_to(ROOT)}")
    return pairs


def check_parity(en: str, es: str, strict: bool) -> None:
    sec_en = sections(split_frontmatter(read(en))[1])
    sec_es = sections(split_frontmatter(read(es))[1])
    if len(sec_en) != len(sec_es):
        error(es, f"{len(sec_es) - 1} headings vs {len(sec_en) - 1} in {en}: "
                  f"headings EN {[s['heading'] for s in sec_en[1:]]} / "
                  f"ES {[s['heading'] for s in sec_es[1:]]}")
        return
    for a, b in zip(sec_en, sec_es):
        where = f"section '{b['heading']}' (EN '{a['heading']}')"
        for key, val in a["summary"].items():
            if b["summary"][key] != val:
                error(es, f"{where}: {key} is {b['summary'][key]} vs {val} in {en}")
        if not strict:
            continue
        code_a, code_b = inline_code(prose(a)), inline_code(prose(b))
        if code_a != code_b:
            only_en = sorted((code_a - code_b).elements())
            only_es = sorted((code_b - code_a).elements())
            error(es, f"{where}: inline code differs; only in EN {only_en}, only in ES {only_es}")
        # Prose and code blocks apart, so a change in one cannot cancel a change in the other.
        for what, text_a, text_b in (("numbers", prose(a), prose(b)),
                                     ("numbers in code blocks", "\n".join(a["code_text"]),
                                      "\n".join(b["code_text"]))):
            num_a, num_b = numbers(text_a), numbers(text_b)
            if num_a != num_b:
                error(es, f"{where}: {what} differ; only in EN {sorted((num_a - num_b).elements())}, "
                          f"only in ES {sorted((num_b - num_a).elements())}")


# --- 3. Links --------------------------------------------------------------------------

MD_LINK_RE = re.compile(r"!?\[(?:[^\]\[]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
HTML_LINK_RE = re.compile(r"""(?:href|src)\s*=\s*["']([^"']+)["']""")
REF_LINK_RE = re.compile(r"^\s*\[[^\]]+\]:\s*(\S+)", re.M)
OWN_URL_RE = re.compile(
    rf"https://(?:raw\.githubusercontent\.com/{REPO}/(?:main|HEAD)"
    rf"|github\.com/{REPO}/(?:blob|tree|raw)/main)/([^\s)\"'>`]+)", re.I)


def slug(text: str) -> str:
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)  # keep link text only
    text = re.sub(r"[^\w\- ]", "", text.strip().lower())
    return text.replace(" ", "-")


def anchors(rel: str) -> set[str]:
    seen: Counter = Counter()
    out = set()
    for sec in sections(split_frontmatter(read(rel))[1])[1:]:
        base = slug(sec["heading"])
        out.add(base if not seen[base] else f"{base}-{seen[base]}")
        seen[base] += 1
    return out


def check_target(rel: str, target: str) -> None:
    if target.startswith(("http://", "https://", "mailto:")):
        return
    path, _, anchor = target.partition("#")
    dest = (ROOT / rel).parent / path if path else ROOT / rel
    try:
        dest.resolve().relative_to(ROOT)
    except ValueError:
        error(rel, f"link leaves the repository: {target}")
        return
    if not dest.exists():
        error(rel, f"broken link: {target}")
        return
    if anchor and dest.suffix == ".md" and anchor not in anchors(dest.resolve().relative_to(ROOT).as_posix()):
        error(rel, f"broken anchor: {target}")


def check_links(rel: str) -> int:
    text = read(rel)
    count = 0
    for url in OWN_URL_RE.findall(text):  # prose and code blocks: install commands too
        count += 1
        if not (ROOT / url.split("#")[0].split("?")[0]).exists():
            error(rel, f"link into this repository points to a missing file: {url}")
    body = "\n".join(line for sec in sections(text)  # headings can hold links too
                     for line in ([sec["heading"]] if sec["level"] else []) + sec["lines"])
    body = INLINE_CODE_RE.sub(" ", body)
    for target in MD_LINK_RE.findall(body) + HTML_LINK_RE.findall(body) + REF_LINK_RE.findall(body):
        count += 1
        check_target(rel, target)
    return count


# --- 5. Plugin manifests ---------------------------------------------------------------

def load_json(rel: str) -> dict | None:
    try:
        data = json.loads(read(rel))
    except (OSError, json.JSONDecodeError) as exc:
        error(rel, f"not valid JSON: {exc}")
        return None
    if not isinstance(data, dict):
        error(rel, "must be a JSON object")
        return None
    return data


def check_plugins(versions: dict[str, str]) -> int:
    market_rel = ".claude-plugin/marketplace.json"
    market = load_json(market_rel)
    if market is None:
        return 0
    if market.get("name") != "agent-dispatch" or not market.get("owner"):
        error(market_rel, "expected marketplace agent-dispatch with an owner")
    plugins = market.get("plugins")
    if not isinstance(plugins, list):
        error(market_rel, "expected a plugins array")
        return 0

    expected = {"agent-dispatch": ("./", SKILL_EN, "README.md"),
                "agent-dispatch-es": ("./es", SKILL_ES, "README.es.md")}
    for entry in plugins:
        name = entry.get("name") if isinstance(entry, dict) else None
        if not isinstance(name, str) or name not in expected:
            error(market_rel, f"unknown or duplicate plugin {name!r}")
            continue
        source, rel, readme = expected.pop(name)
        if entry.get("source") != source:
            error(market_rel, f"{name} must load from {source}")
        base = ROOT / source
        manifest_rel = (base / ".claude-plugin/plugin.json").relative_to(ROOT).as_posix()
        manifest = load_json(manifest_rel)
        if manifest is None:
            continue
        if manifest.get("name") != name or manifest.get("license") != "MIT":
            error(manifest_rel, f"expected {name} with MIT license")
        if "version" in entry and entry["version"] != versions[rel]:
            error(market_rel, f"version must match {rel}")
        if manifest.get("version") != versions[rel]:
            error(manifest_rel, f"version must match {rel}")
        if "skills" in entry or "skills" in manifest:
            error(manifest_rel, "use the default skills/ scan without overrides")
        shipped = [p.relative_to(ROOT).as_posix() for p in (base / "skills").rglob("SKILL.md")]
        if shipped != [rel] or Path(rel).parent.name != name:
            error(manifest_rel, f"expected only skills/{name}/SKILL.md, found {shipped}")

        download = (base / "SKILL.md").relative_to(ROOT).as_posix()
        if not (ROOT / download).is_file() or read(download) != read(rel):
            error(download, f"single-file download must match {rel}")

        if not (ROOT / readme).is_file():
            error(readme, "missing README")
            continue
        doc = read(readme)
        commands = [line.strip() for sec in sections(doc) for line in sec["code_text"]]
        for cmd in (
            f"$skill-installer install https://github.com/{REPO}/tree/main/{Path(rel).parent.as_posix()}",
            f"codex plugin marketplace add {REPO}", f"codex plugin add {name}@agent-dispatch",
            f"/plugin marketplace add {REPO}", f"/plugin install {name}@agent-dispatch",
        ):
            if cmd not in commands:
                error(readme, f"missing install command: {cmd}")
        required = [
            f"`/{name}:{name} ", f"`${name} ", f"`/{name}`",
            f"https://raw.githubusercontent.com/{REPO}/main/{download}",
        ]
        for client in (".agents", ".claude", ".cursor"):
            for prefix in ("", "~/"):
                required.append(f"`{prefix}{client}/skills/{name}/SKILL.md`")
        for example in required:
            if example not in doc:
                error(readme, f"missing install or invocation example: {example}")

    for name in expected:
        error(market_rel, f"missing plugin {name}")
    return len(plugins)


# --- main ------------------------------------------------------------------------------

def main() -> int:
    versions = {}
    for rel in (SKILL_EN, SKILL_ES):
        fm = check_frontmatter(rel)
        if fm is None:
            for line in errors:
                print(line, file=sys.stderr)
            return 1
        if fm.get("name") != Path(rel).parent.name or fm.get("license") != "MIT":
            error(rel, "name must match its folder and license must be MIT")
        metadata = fm.get("metadata")
        version = metadata.get("version") if isinstance(metadata, dict) else None
        if not isinstance(version, str) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
            error(rel, "metadata.version must be a quoted major.minor.patch")
        versions[rel] = version
    if versions[SKILL_EN] != versions[SKILL_ES]:
        error(SKILL_ES, "both editions must ship the same version")
    print(f"frontmatter  {SKILL_EN}, {SKILL_ES} ({versions[SKILL_EN]})")

    pairs = doc_pairs()
    for en, es in pairs:
        check_parity(en, es, strict=(en == SKILL_EN))
    print(f"parity       {len(pairs)} EN/ES pairs: " + ", ".join(en for en, _ in pairs))

    files = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.md") if ".git" not in p.parts)
    links = sum(check_links(rel) for rel in files)
    print(f"links        {links} links checked in {len(files)} Markdown files")

    for rel in (SKILL_EN, SKILL_ES):
        words = len(read(rel).split())
        if words > MAX_SKILL_WORDS:
            error(rel, f"{words} words; the limit is {MAX_SKILL_WORDS}. Move examples out of the skill.")
        print(f"length       {rel}: {words} words (limit {MAX_SKILL_WORDS})")

    print(f"plugins      {check_plugins(versions)} plugins in .claude-plugin/marketplace.json")

    if errors:
        print(f"\n{len(errors)} error(s):", file=sys.stderr)
        for line in errors:
            print(f"  - {line}", file=sys.stderr)
        return 1
    print("\nAll checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
