#!/usr/bin/env python3
"""Build telugu-phase-10.html: interview explanations for every resume concept."""
import html
from pathlib import Path

from phase10_data import MODULES

ROOT = Path(__file__).resolve().parent


def load_days():
    days = []
    global_idx = 1
    for day_num, title, te_summary, topics in MODULES:
        day_topics = []
        for local_idx, topic in enumerate(topics, 1):
            day_topics.append({
                "global_idx": global_idx,
                "local_idx": local_idx,
                **topic,
            })
            global_idx += 1
        days.append({
            "day": day_num,
            "title": title,
            "te_summary": te_summary,
            "topics": day_topics,
        })
    return days, global_idx - 1


def render_html():
    days_data, total_topics = load_days()
    p9_text = (ROOT / "telugu-phase-9.html").read_text(encoding="utf-8")
    head_part = p9_text[: p9_text.find("<body>")]
    head_part = head_part.replace(
        "Phase 9 (Principal Engineer & Advanced Architecture)",
        "Phase 10 (Resume Interview — Explain Every Concept)",
    )

    first_day = days_data[0]["day"]
    last_day = days_data[-1]["day"]
    body_header = f"""<body>
<div class="top-nav">
  <div class="top-nav-wrap">
    <div class="nav-left">
      <a href="telugu-index.html" class="nav-back-link" title="అన్ని phases ఇండెక్స్ డాష్‌బోర్డ్‌కి వెళ్లండి">←</a>
      <span class="nav-phase-badge">Phase 10</span>
      <span class="nav-days-text">Days {first_day}–{last_day} · {total_topics} Topics</span>
    </div>
    <div class="nav-center">
      <div class="nav-search-box">
        <span class="nav-search-icon">🔍</span>
        <input id="q" type="search" placeholder="ఈ Phase లోని topics వెతకండి… (/ key)" autocomplete="off">
      </div>
    </div>
    <div class="nav-right">
      <button id="nav-prof-btn" class="nav-prof-pill" title="చదువుతున్న వ్యక్తిని మార్చండి">
        <span id="nav-prof-avatar" class="prof-avatar">👨‍💻</span>
        <span id="nav-prof-name">Naveen</span>
        <span class="prof-arrow">▾</span>
      </button>
      <button id="nav-popup-btn" class="nav-popup-pill" title="సెట్టింగ్స్ & ప్రోగ్రెస్ మెనూ తెరవండి">
        <span class="pill-dot"></span>
        <span id="nav-status-counts">0 / {total_topics}</span>
        <span id="nav-status-pct" style="color:var(--ok);font-weight:700">0%</span>
        <span class="pill-arrow">⚙️</span>
      </button>
    </div>
  </div>
</div>

<div class="wrap">
<div id="header-modal" class="modal-overlay hide">
  <div class="modal-card">
    <div class="modal-header">
      <div>
        <h3 class="modal-title">Phase 10: Resume Interview — Explain Every Concept</h3>
        <span class="modal-phase-meta">Day {first_day}–{last_day} · మొత్తం {total_topics} టాపిక్స్</span>
      </div>
      <button id="close-modal-btn" class="modal-close-btn" title="మూసివేయి (Esc)">✕</button>
    </div>
    <div class="modal-body">
      <div class="modal-section user-section">
        <div class="modal-section-head">చదువుతున్న వ్యక్తి (Active Learner Profile):</div>
        <div class="user-toggle-wrap">
          <button class="user-btn active" data-user="naveen">
            <span class="user-avatar">👨‍💻</span>
            <div class="user-btn-info">
              <span class="user-name">Naveen</span>
              <span id="user-naveen-summary" class="user-summary">0% పూర్తయింది</span>
            </div>
          </button>
          <button class="user-btn" data-user="durga">
            <span class="user-avatar">👩‍💻</span>
            <div class="user-btn-info">
              <span class="user-name">Durga</span>
              <span id="user-durga-summary" class="user-summary">0% పూర్తయింది</span>
            </div>
          </button>
        </div>
      </div>
      <div class="modal-section progress-card">
        <div class="progress-card-top">
          <span class="prog-card-title">అభ్యసన పురోగతి (Progress)</span>
          <span id="prog-pct" class="prog-card-pct">0% పూర్తయింది</span>
        </div>
        <div class="progress-wrap"><div id="prog-bar" class="progress-bar"></div></div>
        <div class="progress-meta">
          <span id="prog-ratio">0 / {total_topics} టాపిక్స్ పూర్తయ్యాయి</span>
          <span id="prog-breakdown">⏳ 0 చదువుతున్నారు · 📦 0 ఆర్కైవ్</span>
        </div>
      </div>
      <div class="modal-section">
        <div class="modal-section-head">టాపిక్స్ ఫిల్టర్ చేయండి (Filter by Status):</div>
        <div class="tabs">
          <button class="tab-btn active" data-tab="all">అన్నీ (All) <span class="tab-badge" id="cnt-all">0</span></button>
          <button class="tab-btn" data-tab="start">ప్రారంభించు (Start) <span class="tab-badge" id="cnt-start">0</span></button>
          <button class="tab-btn" data-tab="progress">చదువుతున్నా (In Progress) ⏳ <span class="tab-badge" id="cnt-progress">0</span></button>
          <button class="tab-btn" data-tab="done">పూర్తయింది (Completed) ✅ <span class="tab-badge" id="cnt-done">0</span></button>
          <button class="tab-btn" data-tab="archive">ఆర్కైవ్ (Archive) 📦 <span class="tab-badge" id="cnt-archive">0</span></button>
        </div>
      </div>
      <div class="modal-section backup-section">
        <div class="modal-section-head">వేరే బ్రౌజర్‌లో వాడుకోవడానికి (Backup & Sync):</div>
        <div class="backup-btns-row">
          <button id="export-backup-btn" class="backup-btn"><span>📥</span> బ్యాకప్ డౌన్‌లోడ్ (Export)</button>
          <label class="backup-btn" style="margin:0;cursor:pointer"><span>📤</span> బ్యాకప్ లోడ్ (Import)
            <input id="import-backup-input" type="file" accept=".json" style="display:none">
          </label>
        </div>
      </div>
      <div class="modal-section">
        <div class="modal-section-head">పేజీ నియంత్రణలు (Page Controls):</div>
        <div class="modal-actions-row">
          <button id="all" class="modal-action-btn"><span>📂</span> అన్నీ తెరువు / మూసివేయి</button>
          <div class="font-ctrl-wrap">
            <span class="font-ctrl-label">ఫాంట్ సైజ్:</span>
            <div class="font-ctrls">
              <button id="font-dec" title="చిన్న ఫాంట్">A-</button>
              <button id="font-reset" title="సాధారణ ఫాంట్">A</button>
              <button id="font-inc" title="పెద్ద ఫాంట్">A+</button>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="modal-footer">
      <a href="telugu-index.html" class="modal-index-link">← అన్ని phases ఇండెక్స్ డాష్‌బోర్డ్</a>
      <button id="done-modal-btn" class="modal-done-btn">పూర్తయింది (Done)</button>
    </div>
  </div>
</div>

<div class="page-title-bar">
  <h1>135-Day AI Engineering Roadmap<br>Phase 10: Resume Interview — Explain Every Concept</h1>
  <p class="sub">రెజ్యూమ్‌లోని ప్రతి కాన్సెప్ట్‌కు ఒక కార్డు. తెలుగులో అర్థం, ఇంగ్లీషులో ఇంటర్వ్యూ వాక్యం. షిప్ చేశాను అని చెప్పేది Sightview, Chotanews, మరియు పేరు పెట్టిన పాత ఉద్యోగాలు మాత్రమే.</p>
</div>
"""

    parts = []
    for day in days_data:
        topics = day["topics"]
        block = [
            f'<details class="day-sec" data-day="{day["day"]}">',
            '  <summary class="day-summary">',
            '    <div class="day-title-wrap">',
            '      <span class="day-chevron">▸</span>',
            f'      <span class="day-heading-text">Day {day["day"]}: {html.escape(day["title"])} ({html.escape(day["te_summary"])})</span>',
            '    </div>',
            '    <div class="day-badge-wrap">',
            f'      <span class="day-progress-badge" id="day-badge-{day["day"]}">0/{len(topics)}</span>',
            '    </div>',
            '  </summary>',
            '  <div class="day-body">',
        ]
        for topic in topics:
            g_idx = topic["global_idx"]
            block.append(
                f"""    <span class="global-search-anchor" id="global-topic-10-{g_idx}"></span><details class="t" id="p10-t{g_idx}"><summary>{topic["local_idx"]}. {html.escape(topic["title"])}<small>{html.escape(topic["subtitle"])}</small></summary><div class="body">
<h4>ఎందుకు అవసరం?</h4>
<p>{html.escape(topic["why"]).replace(chr(10), "<br>")}</p>
<h4>సరళమైన వివరణ</h4>
<p>{html.escape(topic["explanation"]).replace(chr(10), "<br>")}</p>
<h4>ఉదాహరణ</h4>
<pre>{html.escape(topic["example"])}</pre>
<div class="mistake"><b>సాధారణ తప్పు:</b> {html.escape(topic["mistake"])}</div>
</div></details>"""
            )
        block.append("  </div>\n</details>")
        parts.append("\n".join(block))

    js_part = p9_text[p9_text.find("<script>") :]
    js_part = js_part.replace("var PHASE_NUM = 9;", "var PHASE_NUM = 10;")
    js_part = js_part.replace("PHASE_NUM < 9", "PHASE_NUM < 10")
    full = head_part + body_header + "\n\n".join(parts) + "\n</div>\n" + js_part
    return full, total_topics, first_day, last_day


def main():
    content, total, first_day, last_day = render_html()
    out = ROOT / "telugu-phase-10.html"
    out.write_text(content, encoding="utf-8")
    print(f"topics={total} days={first_day}-{last_day} bytes={out.stat().st_size}")


if __name__ == "__main__":
    main()
