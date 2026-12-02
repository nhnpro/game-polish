# Multi-Engine Geometry Gate Adapters (v4.0)

Every adapter emits the exact same canonical JSON contract ([`schemas/geometry_gate.schema.json`](../../schemas/geometry_gate.schema.json)) so Web, Godot 4, Unity, and Unreal projects share one automated verification pipeline:

```bash
# 1. Validate any engine's Geometry Gate JSON report
python3 scripts/validate_gate_report.py gate_report.json --require-all-bands

# 2. Diff Stage A (greybox) vs Stage B (skinned) to enforce the Non-Regression Invariant
python3 scripts/check_stage_diff.py gate_stage_a.json gate_stage_b.json

# 3. Export W3C DTCG 2025.10 tokens to any engine
python3 scripts/export_tokens.py art-handoff.json --validate-handoff --target godot-tres --out theme.tres
python3 scripts/export_tokens.py art-handoff.json --target unity-cs --out GamePolishTokens.cs
python3 scripts/export_tokens.py art-handoff.json --target unity-uss --out GamePolishTokens.uss
```

## 1. Web / HTML5 (`scripts/check_web_runtime.py` & `.mjs`)

```bash
python3 scripts/check_web_runtime.py build/index.html \
  --hero "#hero-stage" --stage greybox --stress --zoom 200 \
  --audit-focus --audit-motion --shots ./shots --report gate_stage_a.json
```

## 2. Godot 4 Headless (`scripts/adapters/godot/geometry_gate.gd`)

Runs headless without a display server (compatible with CI and `GdUnit4` v7 pipelines):

```bash
godot --headless --script scripts/adapters/godot/geometry_gate.gd -- \
  --scene res://ui/MainMenu.tscn --hero HeroStage --stage greybox --stress --out gate_stage_a.json
python3 scripts/validate_gate_report.py gate_stage_a.json --require-all-bands
```

## 3. Unity 6 / 7 PlayMode (`scripts/adapters/unity/GamePolishGeometryGate.cs`)

1. Copy `GamePolishGeometryGate.cs` into `Assets/Tests/PlayMode/`.
2. Add scripting define `GAME_POLISH_TMP` if using TextMeshPro (enables `TMP_Text.isTextOverflowing`).
3. In your PlayMode NUnit test, loop resolutions (`320x568`, `390x844`, `844x390`, `768x1024`, `1440x900`, `1920x820`) and call:
   - `GamePolishGeometryGate.AuditUGuiCanvas(canvas, heroRect, stress: true)` (for uGUI), or
   - `GamePolishGeometryGate.AuditUIToolkit(uiDocument, heroName: "hero-stage", stress: true)` (for UI Toolkit).
4. Call `GamePolishGeometryGate.WriteReport("gate_stage_a.json", "MainMenu", "greybox", rows)` and verify with `validate_gate_report.py`.

## 4. Unreal Engine 5 Slate / UMG / CommonUI

Choose either the **Python UMG Editor/PIE adapter** (`scripts/adapters/unreal/unreal_geometry_gate.py`) or the **C++ Slate Automation Spec** (`scripts/adapters/unreal/GamePolishSlateGateSpec.h`):

```bash
# Offline CI self-test & schema verification (no Unreal install required)
python3 scripts/adapters/unreal/unreal_geometry_gate.py --self-test --out gate_ue.json
python3 scripts/validate_gate_report.py gate_ue.json --require-all-bands --require-focus --require-motion
```

- **UE5 Python / UMG (`unreal_geometry_gate.py`):** In Unreal Editor or PIE Python, call `run_in_unreal(widget, target_name="WBP_Lobby", stage="greybox", hero_name="HeroStage", out_path="gate_stage_a.json")`.
- **UE5 C++ Slate (`GamePolishSlateGateSpec.h`):** Copy into `Source/<YourGame>/Tests/`, call `FGamePolishSlateGate::WriteViewportAuditJson(Window, TEXT("WBP_Lobby"), TEXT("greybox"), OutPath)`, and verify with `validate_gate_report.py` + `check_stage_diff.py`.

