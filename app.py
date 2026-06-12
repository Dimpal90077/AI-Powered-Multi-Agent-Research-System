"""
Research Pipeline — Streamlit UI
=================================
HOW TO CONNECT YOUR pipeline.py
---------------------------------
1. Uncomment the import at the top of the "── Pipeline Bridge ──" section.
2. Replace the `run_pipeline()` stub with your real call.
3. If your pipeline yields step-by-step updates, adapt `stream_pipeline()`.

Run:  streamlit run app.py
"""

import time
import streamlit as st

# ── Page config (must be first Streamlit call) ────────────────────────────────
st.set_page_config(
    page_title="Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Pipeline Bridge ────────────────────────────────────────────────────────────
# TODO: swap this stub for your real pipeline import & call
# from pipeline import run_pipeline   ← uncomment this line

def run_pipeline(query: str) -> dict:
    """
    STUB — replace with your real pipeline call.

    Expected return shape:
    {
        "report":   str,           # full markdown/text report
        "sources":  list[str],     # list of source URLs or titles
        "steps":    list[str],     # agent steps taken (optional)
        "duration": float,         # seconds taken (optional)
    }
    """
    time.sleep(2)  # simulate latency
    return {
        "report": f"""## Research Report

**Query:** {query}

This is a placeholder report. Connect your `pipeline.py` to replace this output.

### Key Findings
- Finding one relates to the query topic.
- Finding two provides supporting evidence.
- Finding three offers a contrasting perspective.

### Summary
Replace this stub by editing the `run_pipeline()` function in **app.py**.
""",
        "sources": [
            "https://example.com/source-1",
            "https://example.com/source-2",
            "https://example.com/source-3",
        ],
        "steps": [
            "🔍 Query analysed and decomposed",
            "🌐 Web search agent dispatched",
            "📄 Documents retrieved and chunked",
            "🤖 Summarisation agent running",
            "✅ Report compiled",
        ],
        "duration": 2.0,
    }


# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Base ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Space+Grotesk:wght@500;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: #0f1117;
    border-right: 1px solid #1e2130;
}
section[data-testid="stSidebar"] * { color: #c9d1e3 !important; }
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    font-family: 'Space Grotesk', sans-serif;
    color: #e8ecf5 !important;
}

/* ── Main area ── */
.main .block-container {
    padding-top: 2rem;
    max-width: 1100px;
}

/* ── Page header ── */
.page-header {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 0.25rem;
}
.page-header h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2rem;
    font-weight: 700;
    margin: 0;
    background: linear-gradient(135deg, #6c8cf5 0%, #a78bfa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.page-tagline {
    color: #6b7a99;
    font-size: 0.95rem;
    margin-bottom: 2rem;
}

/* ── Metric cards ── */
.metric-row {
    display: flex;
    gap: 16px;
    margin-bottom: 1.5rem;
    flex-wrap: wrap;
}
.metric-card {
    flex: 1;
    min-width: 140px;
    background: #161b2e;
    border: 1px solid #1e2b4a;
    border-radius: 12px;
    padding: 18px 20px;
}
.metric-card .label {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: #5a6a8a;
    margin-bottom: 6px;
}
.metric-card .value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.5rem;
    font-weight: 700;
    color: #e2e8f5;
}
.metric-card .value.accent { color: #6c8cf5; }

/* ── Section headers ── */
.section-label {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: #5a6a8a;
    margin-bottom: 8px;
    margin-top: 1.5rem;
}

/* ── Report box ── */
.report-box {
    background: #0d1120;
    border: 1px solid #1e2b4a;
    border-radius: 14px;
    padding: 28px 32px;
    font-size: 0.95rem;
    line-height: 1.7;
    color: #c9d1e3;
}

/* ── Step pill ── */
.step-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: #131929;
    border: 1px solid #1e2b4a;
    border-radius: 999px;
    padding: 6px 14px;
    font-size: 0.82rem;
    color: #8fa3cc;
    margin: 4px 4px 4px 0;
}

/* ── Source chip ── */
.source-chip {
    display: inline-block;
    background: #161b2e;
    border: 1px solid #2a3760;
    border-radius: 8px;
    padding: 6px 12px;
    font-size: 0.78rem;
    color: #6c8cf5;
    margin: 4px 4px 4px 0;
    word-break: break-all;
}

/* ── Run button override ── */
.stButton > button {
    background: linear-gradient(135deg, #3b5bdb, #7950f2) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.55rem 1.8rem !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    transition: opacity 0.2s !important;
}
.stButton > button:hover { opacity: 0.88 !important; }

/* ── History item ── */
.history-item {
    background: #0f1422;
    border-left: 3px solid #3b5bdb;
    padding: 8px 12px;
    border-radius: 0 8px 8px 0;
    margin-bottom: 8px;
    font-size: 0.83rem;
    color: #8fa3cc;
    cursor: pointer;
}
</style>
""", unsafe_allow_html=True)


# ── Session state ─────────────────────────────────────────────────────────────
if "history" not in st.session_state:
    st.session_state.history = []   # list of {"query", "result"}
if "result" not in st.session_state:
    st.session_state.result = None
if "running" not in st.session_state:
    st.session_state.running = False


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🔬 Research Agent")
    st.markdown("---")

    st.markdown("### ⚙️ Settings")
    depth = st.selectbox("Research depth", ["Quick (1–2 agents)", "Standard (3–4 agents)", "Deep (5+ agents)"])
    language = st.selectbox("Output language", ["English", "Bengali", "Hindi", "Spanish", "French"])
    show_steps = st.toggle("Show agent steps", value=True)
    show_sources = st.toggle("Show sources", value=True)

    st.markdown("---")
    st.markdown("### 🕑 Recent queries")
    if st.session_state.history:
        for i, h in enumerate(reversed(st.session_state.history[-6:])):
            if st.button(f"↩ {h['query'][:40]}…" if len(h["query"]) > 40 else f"↩ {h['query']}", key=f"hist_{i}"):
                st.session_state.result = h["result"]
    else:
        st.caption("No history yet.")

    st.markdown("---")
    if st.button("🗑 Clear history"):
        st.session_state.history = []
        st.session_state.result = None
        st.rerun()


# ── Main page ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="page-header">
  <span style="font-size:2.2rem">🔬</span>
  <h1>Research Agent Dashboard</h1>
</div>
<p class="page-tagline">Enter a topic or question — the multi-agent pipeline researches, synthesises, and reports back.</p>
""", unsafe_allow_html=True)

# Query input
col_input, col_btn = st.columns([5, 1])
with col_input:
    query = st.text_input(
        label="Research query",
        placeholder="e.g. What are the latest advances in quantum computing?",
        label_visibility="collapsed",
    )
with col_btn:
    run = st.button("Run →", use_container_width=True)

st.markdown("")

# ── Run pipeline ──────────────────────────────────────────────────────────────
if run and query.strip():
    st.session_state.running = True

    with st.spinner(""):
        progress_placeholder = st.empty()
        progress_placeholder.info("⚡ Agents initialising…")

        t0 = time.time()
        result = run_pipeline(query.strip())
        result["duration"] = result.get("duration") or round(time.time() - t0, 1)

        progress_placeholder.empty()

    st.session_state.result = result
    st.session_state.history.append({"query": query.strip(), "result": result})
    st.session_state.running = False

elif run and not query.strip():
    st.warning("Please enter a research query first.")

# ── Display result ────────────────────────────────────────────────────────────
result = st.session_state.result

if result:
    steps   = result.get("steps", [])
    sources = result.get("sources", [])
    report  = result.get("report", "")
    dur     = result.get("duration", "—")

    # Metric strip
    st.markdown(f"""
    <div class="metric-row">
      <div class="metric-card">
        <div class="label">Agent steps</div>
        <div class="value accent">{len(steps)}</div>
      </div>
      <div class="metric-card">
        <div class="label">Sources found</div>
        <div class="value accent">{len(sources)}</div>
      </div>
      <div class="metric-card">
        <div class="label">Time taken</div>
        <div class="value">{dur}s</div>
      </div>
      <div class="metric-card">
        <div class="label">Report length</div>
        <div class="value">{len(report.split())} words</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # Three-column layout
    col_report, col_meta = st.columns([3, 1.1])

    with col_report:
        st.markdown('<div class="section-label">📄 Report</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="report-box">', unsafe_allow_html=True)
        st.markdown(report)
        st.markdown("</div>", unsafe_allow_html=True)

        # Download button
        st.download_button(
            label="⬇ Download report (.md)",
            data=report,
            file_name="research_report.md",
            mime="text/markdown",
        )

    with col_meta:
        if show_steps and steps:
            st.markdown('<div class="section-label">🤖 Agent steps</div>', unsafe_allow_html=True)
            pills = "".join(f'<div class="step-pill">{s}</div>' for s in steps)
            st.markdown(pills, unsafe_allow_html=True)

        if show_sources and sources:
            st.markdown('<div class="section-label">🔗 Sources</div>', unsafe_allow_html=True)
            chips = "".join(f'<div class="source-chip"><a href="{s}" target="_blank">{s}</a></div>' for s in sources)
            st.markdown(chips, unsafe_allow_html=True)

else:
    # Empty state
    st.markdown("""
    <div style="text-align:center; padding: 5rem 2rem; color: #3a4a6a;">
      <div style="font-size: 3.5rem; margin-bottom: 1rem;">🧠</div>
      <div style="font-family: 'Space Grotesk', sans-serif; font-size: 1.2rem; color: #4a5a80; margin-bottom: 0.5rem;">
        Ready to research
      </div>
      <div style="font-size: 0.9rem; color: #3a4a6a;">
        Type a question above and press <strong>Run →</strong>
      </div>
    </div>
    """, unsafe_allow_html=True)