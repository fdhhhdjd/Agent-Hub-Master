#!/usr/bin/env python3
"""Sinh processes.js cho mục "Quy trình" của Agent Hub từ bản xuất dev_process của LMS.

    python3 build_processes.py <thư-mục-chứa software.json, software-en.json, mcp*.json, rag*.json>

Mỗi file = jsonb {slug,title,subtitle,phases} xuất từ bảng dev_process.
Hub CHỈ nhận khung (tên chặng, tên bước, skill/command/agent được nhắc tới) + link file đầy đủ
trên GitHub — không nhúng mô tả/hướng dẫn/prompt (giữ quy tắc chống sao chép trong README).
"""
import json, re, sys
from pathlib import Path

HUB = Path(__file__).resolve().parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else HUB / "process-src"

PROCESSES = [
    {"key": "project", "slug": "software", "icon": "workflow", "color": "#4f46e5",
     "label": {"vi": "Dự án", "en": "Project"},
     "repo": "master", "file": {"vi": "processes/quy-trinh-du-an-voi-ai.md", "en": "processes/quy-trinh-du-an-voi-ai-en.md"}},
    {"key": "mcp", "slug": "mcp", "icon": "plug", "color": "#059669",
     "label": {"vi": "MCP", "en": "MCP"},
     "repo": "mcp", "file": {"vi": "processes/quy-trinh-mcp.md", "en": "processes/quy-trinh-mcp-en.md"}},
    {"key": "rag", "slug": "rag", "icon": "file-search", "color": "#d97706",
     "label": {"vi": "RAG", "en": "RAG"},
     "repo": "master", "file": {"vi": "processes/quy-trinh-rag.md", "en": "processes/quy-trinh-rag-en.md"}},
]
REPOS = {"master": "https://github.com/fdhhhdjd/AI-Agent-Master", "mcp": "https://github.com/fdhhhdjd/MCP-STARTER-KIT"}
ACCESS = {"master": "private", "mcp": "public"}
LMS = "https://lms-codewebkhongkho.com/student/process"

# Danh sách mục Hub (lấy từ data.js) để nhận ra skill/command/agent được nhắc trong từng chặng.
raw = (HUB / "data.js").read_text(encoding="utf-8")
items = json.loads(raw[raw.index("{"): raw.rindex("}") + 1])["items"]
TYPES = {"skill", "command", "agent", "rule", "reference"}

def matcher(it):
    name = it["slug"].split("/")[-1].removesuffix(".md")
    n = re.escape(name)
    if it["type"] == "command":
        return re.compile(rf"(?<![\w/-])/{n}(?![\w-])", re.I)
    if "-" in name or len(name) >= 9:
        return re.compile(rf"(?<![\w/.-]){n}(?![\w-])", re.I)
    # tên 1 từ ngắn (kafka, seo, docker...) chỉ tính khi được bọc `...`
    return re.compile(rf"`{n}`", re.I)

MATCH = [(it["id"], it["type"], matcher(it)) for it in items if it["type"] in TYPES]
ORDER = {"agent": 0, "command": 1, "skill": 2, "reference": 3, "rule": 4}

# Chọn tay theo nội dung từng chặng (đợt) — thứ tự = thứ tự nên dùng. Tên = "<type>:<tên cuối slug>".
CURATED = {
    "software": [
        ["agent:project-manager", "command:business-flow", "command:oss-blueprint", "rule:docs-placement", "rule:folder-structure", "rule:naming-conventions"],
        ["agent:ui-ux-designer", "skill:impeccable", "rule:design-system-first", "rule:ui-sat-thuc-te", "reference:quy-trinh-giao-dien-sat-thuc-te", "skill:agent-harness", "rule:agent-harness", "skill:git-github-workflow", "skill:diagram-design", "command:repo-scan", "rule:seo-geo"],
        ["agent:systems-architect", "agent:software-engineer", "command:build", "skill:impeccable", "rule:design-system-first", "rule:ui-sat-thuc-te", "rule:module-boundaries", "rule:excalidraw-sync", "skill:ripple-guard", "skill:project-blueprint", "skill:cloudflare-edge-shield", "command:achitecture-plan", "rule:agent-harness", "rule:multi-agent", "rule:scope-guard", "rule:roadmap-sync", "rule:architecture-sync", "reference:auth-flow", "reference:RBAC"],
        ["agent:qa-test-engineer", "agent:security-engineer", "agent:performance-engineer", "skill:qa-testing", "skill:e2e-testing", "skill:pentest-suite", "skill:trufflehog", "skill:osv-scanner", "skill:wstg", "skill:cloudflare-edge-shield", "skill:breakscale", "rule:ui-sat-thuc-te"],
        ["agent:devops-engineer", "agent:sre-ops-engineer", "command:cicd-ai", "skill:agent-harness", "command:observability", "command:logging-observability", "skill:project-blueprint", "skill:monitoring", "skill:osv-scanner", "skill:cloudflare-edge-shield", "skill:ripple-guard", "rule:ui-sat-thuc-te", "rule:seo-geo", "reference:docker", "reference:domain-ssl-checklist"],
        ["skill:handover-kit", "agent:project-manager", "rule:docs-placement"],
    ],
    "mcp": [
        ["agent:systems-architect", "agent:security-engineer", "skill:mcp", "command:business-flow", "skill:mcp-server-security", "skill:threat-modeling"],
        ["agent:software-engineer", "skill:mcp", "command:build", "reference:auth-flow", "reference:RBAC"],
        ["agent:software-engineer", "skill:mcp", "skill:mcp-server-security", "skill:git-github-workflow"],
        ["agent:security-engineer", "agent:qa-test-engineer", "skill:mcp", "skill:qa-testing", "skill:pentest-ai-redteam", "skill:trufflehog", "skill:mcp-server-security"],
        ["agent:devops-engineer", "agent:sre-ops-engineer", "skill:mcp", "command:cicd-ai", "command:logging-observability", "skill:monitoring", "reference:docker", "reference:domain-ssl-checklist"],
    ],
    "rag": [
        ["agent:project-manager", "command:business-flow", "skill:postgresql", "rule:docs-placement"],
        ["agent:software-engineer", "skill:postgresql", "skill:elasticsearch"],
        ["agent:software-engineer", "agent:systems-architect", "reference:auth-flow"],
        ["agent:security-engineer", "skill:pentest-ai-redteam", "skill:trufflehog"],
        ["agent:qa-test-engineer", "skill:qa-testing", "command:observability", "command:logging-observability", "skill:monitoring"],
    ],
}
BY_NAME = {}
for it in items:
    BY_NAME.setdefault(f'{it["type"]}:{it["slug"].split("/")[-1].removesuffix(".md")}', it["id"])

def curated(slug, idx):
    rows = CURATED.get(slug, [])
    ids = []
    for name in (rows[idx] if idx < len(rows) else []):
        iid = BY_NAME.get(name)
        if not iid: raise SystemExit(f"Không thấy mục Hub: {name}")
        ids.append(iid)
    return ids

def phase_items(phase):
    text = "\n".join((s.get("desc") or "") + "\n" + (s.get("details") or "") for s in phase.get("steps", []))
    hits = []
    for iid, typ, rx in MATCH:
        n = len(rx.findall(text))
        if n: hits.append((ORDER[typ], -n, iid))
    hits.sort()
    return [h[2] for h in hits[:10]]

def load(slug):
    return json.loads((SRC / f"{slug}.json").read_text(encoding="utf-8"))

out = []
for p in PROCESSES:
    vi, en = load(p["slug"]), load(p["slug"] + "-en")
    phases = []
    for idx, (pv, pe) in enumerate(zip(vi["phases"], en["phases"])):
        assert pv["id"] == pe["id"], (p["slug"], pv["id"], pe["id"])
        phases.append({
            "id": pv["id"],
            "eyebrow": {"vi": pv.get("eyebrow", ""), "en": pe.get("eyebrow", "")},
            "title": {"vi": pv["title"], "en": pe["title"]},
            "hint": {"vi": pv.get("hint", ""), "en": pe.get("hint", "")},
            "steps": [{"id": sv["id"], "badge": {"vi": sv.get("badge", ""), "en": se.get("badge", "")},
                       "title": {"vi": sv["title"], "en": se["title"]}} for sv, se in zip(pv["steps"], pe["steps"])],
            "items": list(dict.fromkeys(curated(p["slug"], idx) + [i for i in phase_items(pv) if not i.startswith("master-rule-")]))[:16],
        })
    repo = REPOS[p["repo"]]
    out.append({
        "key": p["key"], "icon": p["icon"], "color": p["color"], "label": p["label"],
        "title": {"vi": vi["title"], "en": en["title"]},
        "subtitle": {"vi": vi["subtitle"], "en": en["subtitle"]},
        "repo": repo, "access": ACCESS[p["repo"]],
        "file": {k: f"{repo}/blob/main/{v}" for k, v in p["file"].items()},
        "path": p["file"],
        "lms": f"{LMS}?tab={p['key']}",
        "phases": phases,
    })

(HUB / "processes.js").write_text("window.HUB_PROCESSES = " + json.dumps(out, ensure_ascii=False) + ";\n", encoding="utf-8")
for p in out:
    print(p["key"], len(p["phases"]), "chặng", sum(len(x["steps"]) for x in p["phases"]), "bước")
    for ph in p["phases"]:
        print("  ", ph["title"]["vi"], "->", ", ".join(i.split("-", 2)[-1] for i in ph["items"]))
