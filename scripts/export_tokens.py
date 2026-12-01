#!/usr/bin/env python3
"""W3C DTCG 2025.10 Design Token & Art-Slot Handoff Exporter for game-polish.

Reads a W3C DTCG 2025.10 tokens JSON file (or an art-handoff.json manifest containing
a 'tokens' block), resolves {group.token} alias references, validates Stage A handoff
contracts, and exports clean token files for:
  - greybox-css  (5-value monochrome Stage A preset preserving layout/size tokens)
  - css          (Stage B CSS custom properties + reduced-motion safety hook)
  - godot-tres   (Godot 4 Theme .tres resource snippet)
  - unity-uss    (Unity UI Toolkit .uss custom properties)
  - unity-cs     (Unity C# static token constants)

Usage:
  python3 scripts/export_tokens.py <tokens-or-handoff.json>
      [--target greybox-css|css|godot-tres|unity-uss|unity-cs]
      [--out FILE] [--validate-handoff]
"""
import argparse
import json
import os
import re
import sys

ALIAS_RE = re.compile(r"^\{([A-Za-z0-9_.-]+)\}$")

# Stage A 5-value monochrome neutral ramp (greybox-workflow §4)
GREYBOX_RAMP = {
    "bg": "#121212",
    "surface": "#1e1e1e",
    "card": "#2c2c2c",
    "border": "#555555",
    "ink": "#f2f2f2",
    "muted": "#a8a8a8",
    "focus": "#ffffff",
    "accent": "#d9d9d9",
}


def flatten_dtcg(tree, prefix="", inherited_type=None):
    """Flatten a W3C DTCG 2025.10 token tree into {dotted.path: (value, type)}."""
    out = {}
    if not isinstance(tree, dict):
        return out
    cur_type = tree.get("$type", inherited_type)
    if "$value" in tree:
        out[prefix] = (tree["$value"], cur_type or "unknown")
        return out
    for k, v in tree.items():
        if k.startswith("$"):
            continue
        key = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict):
            out.update(flatten_dtcg(v, key, cur_type))
    return out


def resolve_aliases(flat):
    resolved = {}

    def _resolve(key, stack):
        if key in resolved:
            return resolved[key]
        if key in stack:
            raise ValueError(f"Circular token alias detected: {' -> '.join(stack + [key])}")
        val, typ = flat[key]
        if isinstance(val, str):
            m = ALIAS_RE.match(val.strip())
            if m:
                ref = m.group(1)
                if ref not in flat:
                    raise ValueError(f"Dangling token alias '{val}' in '{key}'")
                rval, rtyp = _resolve(ref, stack + [key])
                resolved[key] = (rval, typ if typ != "unknown" else rtyp)
                return resolved[key]
        resolved[key] = (val, typ)
        return resolved[key]

    for k in flat:
        _resolve(k, [])
    return resolved


def validate_handoff(data):
    errors = []
    for req in ("schemaVersion", "screen", "archetype", "hero", "budget", "aspectBands", "artSlots", "tokens"):
        if req not in data:
            errors.append(f"Missing required field '{req}'")
    if data.get("schemaVersion") != "4.0":
        errors.append(f"Expected schemaVersion '4.0', got {data.get('schemaVersion')!r}")
    b = data.get("budget", {})
    if isinstance(b, dict):
        total = sum(float(b.get(k, 0)) for k in ("heroPct", "primaryCtaPct", "chromePct", "breathingRoomPct"))
        if abs(total - 100.0) > 0.5:
            errors.append(f"100% space budget sums to {total:.1f}% (must equal 100% ± 0.5%)")
    slots = data.get("artSlots", [])
    if not isinstance(slots, list) or not slots:
        errors.append("artSlots must be a non-empty list")
    else:
        seen = set()
        for s in slots:
            sid = s.get("id")
            if not sid:
                errors.append("artSlot missing 'id'")
            elif sid in seen:
                errors.append(f"Duplicate artSlot id '{sid}'")
            seen.add(sid)
            if float(s.get("widthDp", 0)) <= 0 or float(s.get("heightDp", 0)) <= 0:
                errors.append(f"artSlot '{sid}' must have positive widthDp and heightDp")
    return errors


def to_greybox_color(key):
    kl = key.lower()
    if "focus" in kl:
        return GREYBOX_RAMP["focus"]
    if any(w in kl for w in ("bg", "canvas", "backdrop")):
        return GREYBOX_RAMP["bg"]
    if any(w in kl for w in ("surface", "panel", "well")):
        return GREYBOX_RAMP["surface"]
    if any(w in kl for w in ("card", "slot", "pill")):
        return GREYBOX_RAMP["card"]
    if any(w in kl for w in ("border", "stroke", "divider")):
        return GREYBOX_RAMP["border"]
    if any(w in kl for w in ("muted", "sub", "secondary")):
        return GREYBOX_RAMP["muted"]
    if any(w in kl for w in ("ink", "text", "fg")):
        return GREYBOX_RAMP["ink"]
    return GREYBOX_RAMP["accent"]


def format_css_val(val, typ):
    if isinstance(val, dict) and "value" in val and "unit" in val:
        return f"{val['value']}{val['unit']}"
    return str(val)


def to_kebab(key):
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", key)
    return re.sub(r"[._]+", "-", s).lower()


def export_css(resolved, greybox=False):
    header = "Stage A Monochrome Greybox Tokens (auto-generated from W3C DTCG 2025.10)" if greybox else "Stage B Game Tokens (auto-generated from W3C DTCG 2025.10)"
    lines = [f"/* {header} */", ":root {"]
    for k, (val, typ) in sorted(resolved.items()):
        css_name = "--gp-" + to_kebab(k)
        out_val = to_greybox_color(k) if (greybox and typ == "color") else format_css_val(val, typ)
        lines.append(f"  {css_name}: {out_val};")
    lines.append("}")
    lines.append("@media (prefers-reduced-motion: reduce) { :root { --gp-motion-scale: 0; } }")
    return "\n".join(lines) + "\n"


def hex_to_rgba_floats(h):
    h = str(h).strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        return (1.0, 1.0, 1.0, 1.0)
    return (
        round(int(h[0:2], 16) / 255.0, 4),
        round(int(h[2:4], 16) / 255.0, 4),
        round(int(h[4:6], 16) / 255.0, 4),
        1.0,
    )


def export_godot_tres(resolved):
    lines = [
        "[gd_resource type=\"Theme\" format=3]",
        "; Auto-generated by game-polish export_tokens.py from W3C DTCG 2025.10",
        "[resource]",
    ]
    for k, (val, typ) in sorted(resolved.items()):
        name = to_kebab(k).replace("-", "_")
        if typ == "color" and str(val).startswith("#"):
            r, g, b, a = hex_to_rgba_floats(val)
            lines.append(f"Control/colors/{name} = Color({r}, {g}, {b}, {a})")
        elif typ in ("dimension", "number"):
            num = int(round(float(re.sub(r"[^0-9.-]", "", format_css_val(val, typ)) or 0)))
            lines.append(f"Control/constants/{name} = {num}")
    return "\n".join(lines) + "\n"


def export_unity_uss(resolved):
    lines = ["/* Unity UI Toolkit Tokens (auto-generated from W3C DTCG 2025.10) */", ":root {"]
    for k, (val, typ) in sorted(resolved.items()):
        uss_name = "--gp-" + to_kebab(k)
        lines.append(f"    {uss_name}: {format_css_val(val, typ)};")
    lines.append("}")
    return "\n".join(lines) + "\n"


def export_unity_cs(resolved):
    lines = [
        "// Auto-generated by game-polish export_tokens.py from W3C DTCG 2025.10",
        "using UnityEngine;",
        "",
        "namespace GamePolish.Tokens",
        "{",
        "    public static class GamePolishTokens",
        "    {",
    ]
    for k, (val, typ) in sorted(resolved.items()):
        ident = "".join(part.capitalize() for part in re.split(r"[._-]+", k) if part)
        if typ == "color" and str(val).startswith("#"):
            r, g, b, a = hex_to_rgba_floats(val)
            lines.append(f"        public static readonly Color {ident} = new Color({r}f, {g}f, {b}f, {a}f);")
        elif typ in ("dimension", "number", "duration"):
            num = float(re.sub(r"[^0-9.-]", "", format_css_val(val, typ)) or 0)
            lines.append(f"        public const float {ident} = {num}f;")
        else:
            safe = str(val).replace('"', '\\"')
            lines.append(f"        public const string {ident} = \"{safe}\";")
    lines += ["    }", "}"]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Export W3C DTCG 2025.10 tokens & validate Stage A Art-Slot Handoff")
    ap.add_argument("source", help="Path to tokens.json or art-handoff.json")
    ap.add_argument("--target", choices=("greybox-css", "css", "godot-tres", "unity-uss", "unity-cs"), default="css")
    ap.add_argument("--out", default=None, help="Output file path (prints to stdout if omitted)")
    ap.add_argument("--validate-handoff", action="store_true", help="Validate full Stage A art-handoff.json contract")
    args = ap.parse_args()

    data = json.load(open(args.source, encoding="utf-8"))
    if args.validate_handoff:
        errs = validate_handoff(data)
        if errs:
            for e in errs:
                sys.stderr.write(f"HANDOFF ERROR: {e}\n")
            return 1

    token_tree = data["tokens"] if ("tokens" in data and isinstance(data["tokens"], dict)) else data
    flat = flatten_dtcg(token_tree)
    if not flat:
        sys.stderr.write("ERROR: No W3C DTCG tokens ($value) found.\n")
        return 1
    try:
        resolved = resolve_aliases(flat)
    except ValueError as exc:
        sys.stderr.write(f"TOKEN ERROR: {exc}\n")
        return 1

    exporters = {
        "greybox-css": lambda r: export_css(r, greybox=True),
        "css": lambda r: export_css(r, greybox=False),
        "godot-tres": export_godot_tres,
        "unity-uss": export_unity_uss,
        "unity-cs": export_unity_cs,
    }
    output = exporters[args.target](resolved)
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(output)
        print(f"Wrote {args.out} ({len(resolved)} tokens -> {args.target})")
    else:
        sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
