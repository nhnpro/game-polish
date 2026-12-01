// game-polish v4.0 Unity 6 / 7 Geometry Gate Adapter (uGUI + UI Toolkit)
//
// Drop into Assets/Tests/PlayMode/GamePolishGeometryGate.cs and call from any
// Unity Test Framework (UTF) PlayMode test. Emits the exact same v4.0 JSON schema
// (schemas/geometry_gate.schema.json) as Web and Godot 4 so Unity builds plug directly
// into scripts/validate_gate_report.py and scripts/check_stage_diff.py.
//
// Optional define: GAME_POLISH_TMP (when TextMeshPro is installed)

using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.UIElements;
#if GAME_POLISH_TMP
using TMPro;
#endif

namespace GamePolish.QA
{
    [Serializable]
    public class ViewportGateRow
    {
        public string viewport;
        public int width;
        public int height;
        public float ratio;
        public string ratioBand;
        public bool stress;
        public int zoomPct = 100;
        public bool ok;
        public List<string> errors = new List<string>();
        public bool overflowX;
        public List<string> overlaps = new List<string>();
        public List<string> spills = new List<string>();
        public List<string> offscreen = new List<string>();
        public float minFontPx;
        public float tabLayoutShiftPx;
        public float chromePct;
        public float heroPct;
        public int maxBtnW;
        public int maxBtnH;
    }

    [Serializable]
    public class GeometryGateEnvelope
    {
        public string schemaVersion = "4.0";
        public string engine = "unity";
        public string stage = "skinned";
        public string target;
        public bool pass;
        public List<ViewportGateRow> viewports = new List<ViewportGateRow>();
    }

    public static class GamePolishGeometryGate
    {
        public static ViewportGateRow AuditUGuiCanvas(Canvas rootCanvas, RectTransform heroRect = null, bool stress = false)
        {
            int vw = Screen.width;
            int vh = Screen.height;
            Rect safe = Screen.safeArea;
            float vpArea = Mathf.Max(1f, vw * vh);
            float ratio = (float)Math.Round(vw / Mathf.Max(1f, (float)vh), 2);
            string band = ratio < 0.75f ? "portrait" : ratio <= 1.25f ? "square" : ratio <= 1.9f ? "landscape" : "ultrawide";

            var row = new ViewportGateRow
            {
                viewport = $"{vw}x{vh}",
                width = vw,
                height = vh,
                ratio = ratio,
                ratioBand = band,
                stress = stress,
                minFontPx = 999f,
            };

            var selectables = rootCanvas.GetComponentsInChildren<Selectable>(false)
                .Where(s => s.gameObject.activeInHierarchy && s.interactable)
                .Select(s => s.GetComponent<RectTransform>())
                .Where(rt => rt != null)
                .ToList();

            var items = selectables.Select(rt => (rt, name: rt.name, rect: GetScreenRect(rt, rootCanvas))).ToList();

            // Sibling overlap sweep (exclude ancestor/descendant pairs)
            for (int i = 0; i < items.Count; i++)
            {
                for (int j = i + 1; j < items.Count; j++)
                {
                    if (items[i].rt.IsChildOf(items[j].rt) || items[j].rt.IsChildOf(items[i].rt)) continue;
                    if (OverlapArea(items[i].rect, items[j].rect) > 4f)
                    {
                        row.overlaps.Add($"{items[i].name} x {items[j].name}");
                        if (row.overlaps.Count >= 6) break;
                    }
                }
                if (row.overlaps.Count >= 6) break;
            }

            // Off-screen & button ceiling checks
            foreach (var item in items)
            {
                Rect r = item.rect;
                if (r.xMin < safe.xMin - 2f || r.yMin < safe.yMin - 2f || r.xMax > safe.xMax + 2f || r.yMax > safe.yMax + 2f)
                {
                    row.offscreen.Add(item.name);
                }
                if (r.xMax > vw + 2f) row.overflowX = true;
                if (item.rt.GetComponent<UnityEngine.UI.Button>() != null)
                {
                    row.maxBtnW = Mathf.Max(row.maxBtnW, Mathf.RoundToInt(r.width));
                    row.maxBtnH = Mathf.Max(row.maxBtnH, Mathf.RoundToInt(r.height));
                }
            }

#if GAME_POLISH_TMP
            foreach (var tmp in rootCanvas.GetComponentsInChildren<TMP_Text>(false))
            {
                if (!tmp.gameObject.activeInHierarchy || string.IsNullOrWhiteSpace(tmp.text)) continue;
                row.minFontPx = Mathf.Min(row.minFontPx, tmp.fontSize);
                tmp.ForceMeshUpdate();
                if (tmp.isTextOverflowing)
                {
                    row.spills.Add($"{tmp.name}(overflow)");
                }
            }
#else
            foreach (var txt in rootCanvas.GetComponentsInChildren<Text>(false))
            {
                if (!txt.gameObject.activeInHierarchy || string.IsNullOrWhiteSpace(txt.text)) continue;
                row.minFontPx = Mathf.Min(row.minFontPx, txt.fontSize);
                if (txt.preferredWidth > txt.rectTransform.rect.width + 2f && txt.horizontalOverflow == HorizontalWrapMode.Overflow)
                {
                    row.spills.Add($"{txt.name}(x:{Mathf.RoundToInt(txt.preferredWidth)}>{Mathf.RoundToInt(txt.rectTransform.rect.width)})");
                }
            }
#endif
            if (row.minFontPx >= 999f) row.minFontPx = 0f;

            if (heroRect != null && heroRect.gameObject.activeInHierarchy)
            {
                Rect hr = GetScreenRect(heroRect, rootCanvas);
                row.heroPct = (float)Math.Round(100f * (hr.width * hr.height) / vpArea, 1);
            }

            row.ok = !row.overflowX && row.overlaps.Count == 0 && row.spills.Count == 0 && row.offscreen.Count == 0;
            return row;
        }

        public static ViewportGateRow AuditUIToolkit(UIDocument doc, string heroName = null, bool stress = false)
        {
            var root = doc.rootVisualElement;
            int vw = Mathf.RoundToInt(root.worldBound.width > 0 ? root.worldBound.width : Screen.width);
            int vh = Mathf.RoundToInt(root.worldBound.height > 0 ? root.worldBound.height : Screen.height);
            float vpArea = Mathf.Max(1f, vw * vh);
            float ratio = (float)Math.Round(vw / Mathf.Max(1f, (float)vh), 2);
            string band = ratio < 0.75f ? "portrait" : ratio <= 1.25f ? "square" : ratio <= 1.9f ? "landscape" : "ultrawide";

            var row = new ViewportGateRow
            {
                viewport = $"{vw}x{vh}",
                width = vw,
                height = vh,
                ratio = ratio,
                ratioBand = band,
                stress = stress,
            };

            var buttons = root.Query<UnityEngine.UIElements.Button>().Where(b => b.resolvedStyle.display != DisplayStyle.None && b.worldBound.width > 1f).ToList();
            for (int i = 0; i < buttons.Count; i++)
            {
                var bi = buttons[i];
                var ri = bi.worldBound;
                row.maxBtnW = Mathf.Max(row.maxBtnW, Mathf.RoundToInt(ri.width));
                row.maxBtnH = Mathf.Max(row.maxBtnH, Mathf.RoundToInt(ri.height));
                if (ri.xMin < -2f || ri.yMin < -2f || ri.xMax > vw + 2f || ri.yMax > vh + 2f)
                    row.offscreen.Add(string.IsNullOrEmpty(bi.name) ? $"Button#{i}" : bi.name);
                for (int j = i + 1; j < buttons.Count; j++)
                {
                    if (OverlapArea(ri, buttons[j].worldBound) > 4f)
                        row.overlaps.Add($"{bi.name} x {buttons[j].name}");
                }
            }

            if (!string.IsNullOrEmpty(heroName))
            {
                var h = root.Q(heroName);
                if (h != null) row.heroPct = (float)Math.Round(100f * (h.worldBound.width * h.worldBound.height) / vpArea, 1);
            }

            row.ok = !row.overflowX && row.overlaps.Count == 0 && row.spills.Count == 0 && row.offscreen.Count == 0;
            return row;
        }

        public static void WriteReport(string path, string targetName, string stage, List<ViewportGateRow> rows)
        {
            var env = new GeometryGateEnvelope
            {
                stage = stage,
                target = targetName,
                pass = rows.All(r => r.ok),
                viewports = rows,
            };
            File.WriteAllText(path, JsonUtility.ToJson(env, true));
        }

        private static Rect GetScreenRect(RectTransform rt, Canvas canvas)
        {
            var corners = new Vector3[4];
            rt.GetWorldCorners(corners);
            Camera cam = canvas.renderMode == RenderMode.ScreenSpaceOverlay ? null : canvas.worldCamera;
            Vector2 bl = RectTransformUtility.WorldToScreenPoint(cam, corners[0]);
            Vector2 tr = RectTransformUtility.WorldToScreenPoint(cam, corners[2]);
            return Rect.MinMaxRect(Mathf.Min(bl.x, tr.x), Mathf.Min(bl.y, tr.y), Mathf.Max(bl.x, tr.x), Mathf.Max(bl.y, tr.y));
        }

        private static float OverlapArea(Rect a, Rect b)
        {
            float ox = Mathf.Min(a.xMax, b.xMax) - Mathf.Max(a.xMin, b.xMin);
            float oy = Mathf.Min(a.yMax, b.yMax) - Mathf.Max(a.yMin, b.yMin);
            return (ox > 2f && oy > 2f) ? ox * oy : 0f;
        }
    }
}
