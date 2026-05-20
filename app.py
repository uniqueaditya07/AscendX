import streamlit as st
import pandas as pd
import plotly.express as px
from database import insert_log, fetch_logs
from datetime import date

# Page config MUST be first Streamlit call
st.set_page_config(page_title="AscendX", page_icon="A", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,700;0,900;1,400;1,700&family=Jost:wght@200;300;400;500&family=Space+Mono:wght@400;700&display=swap');

:root {
  --ink:         #07060A;
  --void:        #0D0B0F;
  --surface:     #141119;
  --surface-2:   #1B1820;
  --surface-3:   #221F28;
  --gold:        #C8996A;
  --gold-bright: #DEB887;
  --gold-dim:    #8A6240;
  --gold-deep:   #5C3E22;
  --gold-hair:   rgba(200,153,106,0.18);
  --gold-glow:   rgba(200,153,106,0.07);
  --cream:       #F2E8D5;
  --parchment:   #C4A882;
  --tan:         #7D6545;
  --radius:      2px;
  --radius-lg:   4px;
}

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] > .main,
.main {
    background-color: var(--ink) !important;
    font-family: 'Jost', sans-serif !important;
    color: var(--cream) !important;
}

[data-testid="stAppViewContainer"]::before {
    content: '';
    position: fixed;
    inset: 0;
    background: radial-gradient(ellipse 120% 80% at 50% 0%,
        rgba(90,55,25,0.12) 0%, transparent 65%);
    pointer-events: none;
    z-index: 0;
}

.block-container {
    padding: 2.8rem 3rem 4rem !important;
    max-width: 1280px !important;
    position: relative;
    z-index: 2;
}

section[data-testid="stSidebar"] {
    background-color: var(--void) !important;
    border-right: 1px solid var(--gold-hair) !important;
}
section[data-testid="stSidebar"] > div { padding-top: 2.5rem !important; }
section[data-testid="stSidebar"] * { color: var(--cream) !important; }
section[data-testid="stSidebar"] hr {
    border: none !important;
    border-top: 1px solid var(--gold-hair) !important;
    margin: 1.4rem 0 !important;
}

h1, h2, h3, h4, h5, h6 {
    font-family: 'Playfair Display', Georgia, serif !important;
    color: var(--cream) !important;
    letter-spacing: 0.01em !important;
}

div[data-testid="stExpander"] {
    background-color: var(--surface) !important;
    border: 1px solid var(--gold-hair) !important;
    border-radius: var(--radius-lg) !important;
    margin-bottom: 1.2rem !important;
    overflow: hidden;
    transition: border-color 0.3s ease, box-shadow 0.3s ease;
}
div[data-testid="stExpander"]:hover {
    border-color: rgba(200,153,106,0.32) !important;
    box-shadow: 0 4px 40px rgba(0,0,0,0.35), 0 0 0 1px rgba(200,153,106,0.06) !important;
}
div[data-testid="stExpander"] summary {
    font-family: 'Jost', sans-serif !important;
    font-size: 0.72rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.22em !important;
    text-transform: uppercase !important;
    color: var(--parchment) !important;
    padding: 18px 24px !important;
}
div[data-testid="stExpander"] summary:hover { color: var(--gold-bright) !important; }
div[data-testid="stExpander"] > div:last-child { padding: 0 24px 24px !important; }

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, var(--surface-2), var(--surface)) !important;
    border: 1px solid var(--gold-hair) !important;
    border-radius: var(--radius-lg) !important;
    padding: 28px 28px 22px !important;
    position: relative;
    overflow: hidden;
    transition: border-color 0.25s, box-shadow 0.25s;
}
div[data-testid="stMetric"]:hover {
    border-color: rgba(200,153,106,0.3) !important;
    box-shadow: 0 0 30px rgba(200,153,106,0.08), 0 8px 32px rgba(0,0,0,0.4) !important;
}
div[data-testid="stMetric"]::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--gold-dim), transparent);
}
div[data-testid="stMetricLabel"] > div,
div[data-testid="stMetricLabel"] p {
    font-family: 'Jost', sans-serif !important;
    font-size: 0.62rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.22em !important;
    text-transform: uppercase !important;
    color: var(--tan) !important;
}
div[data-testid="stMetricValue"] > div,
div[data-testid="stMetricValue"] p {
    font-family: 'Space Mono', monospace !important;
    font-size: 2.1rem !important;
    font-weight: 700 !important;
    color: var(--cream) !important;
    line-height: 1.1 !important;
}

.stButton > button,
.stFormSubmitButton > button {
    background-color: transparent !important;
    color: var(--gold-bright) !important;
    border: 1px solid var(--gold-dim) !important;
    border-radius: var(--radius) !important;
    padding: 11px 36px !important;
    font-family: 'Jost', sans-serif !important;
    font-size: 0.68rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.22em !important;
    text-transform: uppercase !important;
    transition: all 0.25s ease !important;
}
.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: var(--gold-glow) !important;
    border-color: var(--gold) !important;
    color: var(--cream) !important;
    box-shadow: 0 0 24px rgba(200,153,106,0.18) !important;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
input[type="number"] {
    background-color: var(--surface-2) !important;
    border-color: var(--gold-hair) !important;
    color: var(--cream) !important;
    border-radius: var(--radius) !important;
    font-family: 'Jost', sans-serif !important;
}

div[data-testid="stSlider"] [role="slider"] {
    background-color: var(--gold) !important;
    border-color: var(--gold-bright) !important;
    box-shadow: 0 0 8px rgba(200,153,106,0.5) !important;
}
div[data-testid="stSlider"] p {
    font-family: 'Space Mono', monospace !important;
    color: var(--parchment) !important;
    font-size: 0.8rem !important;
}

.stDataFrame, div[data-testid="stDataFrame"] {
    border: 1px solid var(--gold-hair) !important;
    border-radius: var(--radius-lg) !important;
    overflow: hidden;
}

div[data-testid="stAlert"] {
    border-radius: var(--radius) !important;
    font-family: 'Jost', sans-serif !important;
    font-size: 0.88rem !important;
    font-weight: 300 !important;
    letter-spacing: 0.02em !important;
}

div[data-testid="stProgressBar"] > div {
    background-color: var(--surface-2) !important;
    border: 1px solid var(--gold-hair) !important;
    border-radius: 1px !important;
    height: 3px !important;
}
div[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, var(--gold-deep), var(--gold), var(--gold-bright)) !important;
    border-radius: 1px !important;
}

hr {
    border: none !important;
    border-top: 1px solid var(--gold-hair) !important;
    margin: 2.2rem 0 !important;
}

label[data-testid="stWidgetLabel"] p {
    font-family: 'Jost', sans-serif !important;
    font-size: 0.65rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.18em !important;
    text-transform: uppercase !important;
    color: var(--tan) !important;
}

::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: var(--ink); }
::-webkit-scrollbar-thumb { background: var(--gold-deep); border-radius: 2px; }
::-webkit-scrollbar-thumb:hover { background: var(--gold-dim); }

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(14px); }
    to   { opacity: 1; transform: translateY(0); }
}

p, span, li, div { font-family: 'Jost', sans-serif; color: var(--cream); }
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# Helper: premium section header
def section_header(index_label, title, subtitle=""):
    sub_html = (
        f"<p style='font-family:Jost,sans-serif;font-size:0.78rem;"
        f"color:var(--tan);font-weight:300;margin:0;letter-spacing:0.04em;'>"
        f"{subtitle}</p>"
        if subtitle else ""
    )
    st.markdown(f"""
    <div style="margin:2.4rem 0 1.6rem;animation:fadeUp 0.5s ease both;">
      <p style="font-family:'Jost',sans-serif;font-size:0.58rem;
         letter-spacing:0.3em;text-transform:uppercase;
         color:#6A4B28;margin:0 0 6px;">{index_label}</p>
      <h2 style="font-family:'Playfair Display',serif;font-size:2rem;
         font-weight:700;color:#F2E8D5;margin:0 0 8px;line-height:1.15;">{title}</h2>
      <div style="display:flex;align-items:center;gap:12px;margin-top:10px;">
        <div style="width:36px;height:1px;
             background:linear-gradient(90deg,var(--gold),transparent);"></div>
        {sub_html}
      </div>
    </div>
    """, unsafe_allow_html=True)


# SIDEBAR
st.sidebar.markdown("""
<div style="padding:0 0.5rem;">
  <p style="font-family:'Jost',sans-serif;font-size:0.55rem;letter-spacing:0.4em;
     text-transform:uppercase;color:#5C3E22;margin:0 0 4px;">Intelligence Platform</p>
  <p style="font-family:'Playfair Display',serif;font-size:1.9rem;font-weight:900;
     color:#F2E8D5;margin:0;letter-spacing:-0.01em;line-height:1;">
     Ascend<span style="color:#C8996A;">X</span></p>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.markdown("""
<div style="padding:0 0.5rem;">
<p style="font-family:'Jost',sans-serif;font-size:0.55rem;letter-spacing:0.3em;
   text-transform:uppercase;color:#5C3E22;margin:0 0 14px;">Modules</p>
<table style="width:100%;border-collapse:collapse;font-family:'Jost',sans-serif;
   font-size:0.8rem;font-weight:300;color:#C4A882;">
  <tr><td style="padding:7px 0;border-bottom:1px solid rgba(200,153,106,0.07);">
      <span style="color:#5C3E22;margin-right:10px;font-size:0.65rem;">01</span>Productivity Logging</td></tr>
  <tr><td style="padding:7px 0;border-bottom:1px solid rgba(200,153,106,0.07);">
      <span style="color:#5C3E22;margin-right:10px;font-size:0.65rem;">02</span>Analytics Dashboard</td></tr>
  <tr><td style="padding:7px 0;border-bottom:1px solid rgba(200,153,106,0.07);">
      <span style="color:#5C3E22;margin-right:10px;font-size:0.65rem;">03</span>Burnout Detection</td></tr>
  <tr><td style="padding:7px 0;border-bottom:1px solid rgba(200,153,106,0.07);">
      <span style="color:#5C3E22;margin-right:10px;font-size:0.65rem;">04</span>Performance Scoring</td></tr>
  <tr><td style="padding:7px 0;border-bottom:1px solid rgba(200,153,106,0.07);">
      <span style="color:#5C3E22;margin-right:10px;font-size:0.65rem;">05</span>AI Recommendations</td></tr>
  <tr><td style="padding:7px 0;">
      <span style="color:#5C3E22;margin-right:10px;font-size:0.65rem;">06</span>Consistency Tracking</td></tr>
</table>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.markdown("""
<div style="padding:12px 14px;border:1px solid rgba(200,153,106,0.15);
    border-radius:3px;background:rgba(200,153,106,0.04);margin:0 0.5rem;
    display:flex;align-items:center;gap:10px;">
  <div style="width:6px;height:6px;border-radius:50%;background:#7AB648;
      box-shadow:0 0 8px #7AB648,0 0 16px rgba(122,182,72,0.4);flex-shrink:0;"></div>
  <div>
    <p style="font-family:'Jost',sans-serif;font-size:0.62rem;letter-spacing:0.15em;
       text-transform:uppercase;color:#C4A882;margin:0;font-weight:500;">System Online</p>
    <p style="font-family:'Jost',sans-serif;font-size:0.68rem;
       color:#7D6545;margin:2px 0 0;font-weight:300;">All services operational</p>
  </div>
</div>
""", unsafe_allow_html=True)


# HERO HEADER
st.markdown("""
<div style="padding:52px 56px 48px;
    background:linear-gradient(160deg,#141119 0%,#0D0B0F 55%,#0A0809 100%);
    border:1px solid rgba(200,153,106,0.2);border-radius:4px;
    margin-bottom:32px;position:relative;overflow:hidden;
    animation:fadeUp 0.6s cubic-bezier(0.22,1,0.36,1) both;">
  <div style="position:absolute;top:-80px;right:-80px;width:380px;height:380px;
      border-radius:50%;
      background:radial-gradient(circle,rgba(90,55,20,0.14) 0%,transparent 70%);"></div>
  <div style="position:absolute;bottom:-40px;right:80px;width:1px;height:200px;
      background:linear-gradient(180deg,transparent,rgba(200,153,106,0.2),transparent);"></div>
  <p style="font-family:'Jost',sans-serif;font-size:0.58rem;letter-spacing:0.42em;
     text-transform:uppercase;color:#5C3E22;margin:0 0 18px;">
     AI-Powered Productivity Intelligence</p>
  <h1 style="font-family:'Playfair Display',serif;font-size:4.8rem;font-weight:900;
     color:#F2E8D5;margin:0;letter-spacing:-0.02em;line-height:1;">
     Ascend<span style="color:#C8996A;">X</span></h1>
  <div style="display:flex;align-items:center;gap:16px;margin:22px 0;">
    <div style="width:56px;height:1px;
         background:linear-gradient(90deg,#5C3E22,#C8996A);"></div>
    <div style="width:4px;height:4px;border:1px solid #C8996A;
         transform:rotate(45deg);opacity:0.7;"></div>
    <div style="width:28px;height:1px;
         background:linear-gradient(90deg,#C8996A,transparent);"></div>
  </div>
  <p style="font-family:'Jost',sans-serif;font-weight:300;font-size:1.0rem;
     color:#8A6240;margin:0;max-width:480px;line-height:1.75;letter-spacing:0.02em;">
     Optimize consistency, detect burnout risk, and maximize<br>
     performance through intelligent behavioral analytics.</p>
</div>
""", unsafe_allow_html=True)


# HERO METRICS
st.markdown("""<p style="font-family:'Jost',sans-serif;font-size:0.58rem;
letter-spacing:0.35em;text-transform:uppercase;color:#5C3E22;margin:0 0 12px;">
Platform Overview</p>""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
col1.metric("Productivity Growth", "87%")
col2.metric("Consistency Score", "92")
col3.metric("AI Optimization", "Active")

st.divider()


# DAILY LOG
with st.expander("Daily Productivity Log", expanded=True):
    with st.form("productivity_form"):
        study_hours        = st.slider("Study Hours",        min_value=0,  max_value=15, value=4)
        sleep_hours        = st.slider("Sleep Hours",        min_value=0,  max_value=12, value=7)
        mood               = st.selectbox("Mood",            ["Excellent", "Good", "Average", "Low"])
        distractions       = st.selectbox("Distraction Level", ["Low", "Medium", "High"])
        tasks_completed    = st.number_input("Tasks Completed", min_value=0, max_value=20, value=3)
        productivity_rating = st.slider("Productivity Rating", min_value=1, max_value=10, value=5)
        submit_button      = st.form_submit_button("Submit Log")

if submit_button:
    insert_log(
        str(date.today()),
        study_hours, sleep_hours, mood,
        distractions, tasks_completed, productivity_rating
    )
    st.success("Productivity log submitted successfully.")

st.divider()


# HISTORY
with st.expander("Productivity History", expanded=False):
    history_df = fetch_logs()
    st.dataframe(history_df)


# ANALYTICS
st.divider()

with st.expander("Productivity Analytics", expanded=True):

    total_study_hours    = history_df["Study Hours"].sum()
    average_productivity = history_df["Productivity Rating"].mean()
    total_tasks          = history_df["Tasks Completed"].sum()

    section_header("I — Performance", "Overview",
                   "Aggregate metrics across all logged sessions")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Total Study Hours",  value=total_study_hours)
    with col2:
        st.metric(label="Avg Productivity",   value=round(average_productivity, 2))
    with col3:
        st.metric(label="Tasks Completed",    value=total_tasks)

    st.divider()
    section_header("II — Charts", "Visual Analytics",
                   "Trend analysis and behavioral pattern recognition")

    _layout = dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#110E14",
        font=dict(family="Jost", color="#7D6545", size=11),
        title_font=dict(family="Playfair Display", color="#F2E8D5", size=18),
        title_x=0,
        xaxis=dict(
            gridcolor="rgba(200,153,106,0.08)",
            linecolor="rgba(200,153,106,0.15)",
            tickfont=dict(family="Space Mono", size=9, color="#5C3E22"),
        ),
        yaxis=dict(
            gridcolor="rgba(200,153,106,0.08)",
            linecolor="rgba(200,153,106,0.15)",
            tickfont=dict(family="Space Mono", size=9, color="#5C3E22"),
        ),
        margin=dict(l=48, r=24, t=56, b=40),
        hoverlabel=dict(
            bgcolor="#1B1820",
            bordercolor="rgba(200,153,106,0.3)",
            font_family="Jost", font_color="#F2E8D5",
        ),
    )

    fig = px.line(history_df, y="Study Hours",
                  title="Study Hours — Daily Trend",
                  markers=True, color_discrete_sequence=["#C8996A"])
    fig.update_layout(**_layout)
    fig.update_traces(line_width=1.8, marker_size=5,
                      marker_color="#DEB887", line_color="#8A6240",
                      fill="tozeroy", fillcolor="rgba(200,153,106,0.05)")
    st.plotly_chart(fig, use_container_width=True)

    fig2 = px.line(history_df, y="Productivity Rating",
                   title="Productivity Rating — Daily Trend",
                   markers=True, color_discrete_sequence=["#F2E8D5"])
    fig2.update_layout(**_layout)
    fig2.update_traces(line_width=1.8, marker_size=5,
                       marker_color="#F2E8D5", line_color="#C4A882",
                       fill="tozeroy", fillcolor="rgba(242,232,213,0.03)")
    st.plotly_chart(fig2, use_container_width=True)

    fig3 = px.histogram(history_df, x="Mood",
                        title="Mood — Distribution",
                        color_discrete_sequence=["#6A4B28"])
    fig3.update_layout(**_layout)
    fig3.update_traces(marker_line_color="rgba(200,153,106,0.3)",
                       marker_line_width=1)
    st.plotly_chart(fig3, use_container_width=True)

    fig4 = px.scatter(history_df, x="Sleep Hours", y="Productivity Rating",
                      title="Sleep vs Productivity — Correlation",
                      size="Study Hours", color_discrete_sequence=["#C8996A"])
    fig4.update_layout(**_layout)
    fig4.update_traces(marker_line_color="rgba(200,153,106,0.4)",
                       marker_line_width=1)
    st.plotly_chart(fig4, use_container_width=True)


# BURNOUT DETECTION
st.divider()
section_header("III — Health", "Burnout Detection Engine",
               "Real-time analysis of cognitive and physiological stress indicators")

latest_entry  = history_df.iloc[-1]
burnout_score = 0
if latest_entry["Sleep Hours"] < 5:            burnout_score += 2
if latest_entry["Productivity Rating"] < 4:    burnout_score += 2
if latest_entry["Mood"] == "Low":              burnout_score += 2
if latest_entry["Distractions"] == "High":    burnout_score += 1
if latest_entry["Study Hours"] > 10:           burnout_score += 2

if burnout_score >= 6:
    st.error("High Burnout Risk Detected")
    st.write("""
    Recommendations:
    - Improve sleep schedule
    - Reduce cognitive overload
    - Take strategic breaks
    - Focus on recovery
    """)
elif burnout_score >= 3:
    st.warning("Moderate Burnout Risk")
    st.write("""
    Recommendations:
    - Monitor energy levels
    - Optimise study sessions
    - Improve focus consistency
    """)
else:
    st.success("Burnout Risk — Low")
    st.write("Current productivity-health balance is stable.")


# PERFORMANCE SCORE
st.divider()
section_header("IV — Score", "Performance Index",
               "Composite score derived from output quality, recovery, and focus metrics")

latest_entry = history_df.iloc[-1]
score = 0
score += min(latest_entry["Study Hours"] * 5, 25)
if 7 <= latest_entry["Sleep Hours"] <= 9:    score += 20
elif 5 <= latest_entry["Sleep Hours"] < 7:   score += 10
score += latest_entry["Productivity Rating"] * 4
if latest_entry["Mood"] == "Excellent":      score += 15
elif latest_entry["Mood"] == "Good":         score += 10
elif latest_entry["Mood"] == "Average":      score += 5
if latest_entry["Distractions"] == "Medium": score -= 5
elif latest_entry["Distractions"] == "High": score -= 10
score = max(0, min(score, 100))

st.metric("Performance Score", f"{score} / 100")

if score >= 80:
    st.success("Excellent Performance State")
elif score >= 60:
    st.warning("Moderate Performance State")
else:
    st.error("Performance Optimisation Needed")

st.progress(score / 100)


# AI RECOMMENDATIONS
st.divider()
section_header("V — Intelligence", "AI Productivity Coach",
               "Adaptive recommendations calibrated to your latest behavioral data")

recommendations = []
if latest_entry["Sleep Hours"] < 6:
    recommendations.append("Sleep levels are below optimal threshold. Recovery improvements may produce measurable productivity gains.")
if latest_entry["Productivity Rating"] < 5:
    recommendations.append("Productivity trend is operating below optimal range. Shorter, high-intensity focused sessions are recommended.")
if latest_entry["Distractions"] == "High":
    recommendations.append("Elevated distraction levels detected. Structured deep work blocks with environmental control are advised.")
if latest_entry["Study Hours"] > 10:
    recommendations.append("Cognitive workload is above sustainable threshold. Strategic micro-recovery intervals are recommended.")
if latest_entry["Mood"] == "Low":
    recommendations.append("Mood indicators suggest diminished cognitive-emotional alignment. Lighter sessions and deliberate recovery are advised.")
if score >= 80:
    recommendations.append("Performance balance is operating at peak levels. Sustain current behavioral momentum.")

if recommendations:
    for rec in recommendations:
        st.info(rec)
else:
    st.success("No optimisation interventions currently required.")


# CONSISTENCY TRACKER
st.divider()
section_header("VI — Habit", "Consistency Tracker",
               "Longitudinal measurement of disciplined behavioral patterns")

total_logs = len(history_df)
st.metric("Total Logged Days", total_logs)

if total_logs >= 30:
    st.success("30-Day Consistency Milestone Reached")
elif total_logs >= 7:
    st.info("Solid weekly consistency established.")
else:
    st.warning("Continue building your consistency baseline.")


# AI EXECUTIVE INSIGHTS
st.divider()
section_header("VII — Executive", "AI Insights",
               "High-level intelligence synthesis from latest session data")

latest_entry     = history_df.iloc[-1]
insight_messages = []

if latest_entry["Study Hours"] >= 8:
    insight_messages.append("Strong study intensity detected. Discipline metrics are operating at a high level.")
else:
    insight_messages.append("Study duration is in the moderate range. Incremental consistency improvements may compound growth over time.")

if latest_entry["Sleep Hours"] < 6:
    insight_messages.append("Recovery indicators are suboptimal. Sleep architecture improvements are recommended to sustain long-term performance.")
else:
    insight_messages.append("Sleep recovery patterns are stable and aligned with productive output requirements.")

if latest_entry["Productivity Rating"] >= 8:
    insight_messages.append("High-output state confirmed. Focus systems and environmental conditions appear effective.")
elif latest_entry["Productivity Rating"] >= 5:
    insight_messages.append("Productivity levels are stable. Structured interventions may unlock the next performance threshold.")
else:
    insight_messages.append("Productivity efficiency is reduced. Focus restructuring and environmental optimisation are recommended.")

if latest_entry["Mood"] == "Excellent":
    insight_messages.append("Positive cognitive-emotional alignment detected. Current state is conducive to peak output.")
elif latest_entry["Mood"] == "Low":
    insight_messages.append("Emotional fatigue markers are present. A recovery-oriented session structure is advised.")

for insight in insight_messages:
    st.info(insight)


# FOOTER
st.markdown("""
<div style="margin-top:4rem;padding:28px 0 0;
    border-top:1px solid rgba(200,153,106,0.12);
    display:flex;justify-content:space-between;align-items:center;">
  <p style="font-family:'Playfair Display',serif;font-size:1.1rem;font-weight:700;
     color:rgba(200,153,106,0.35);margin:0;letter-spacing:0.02em;">
     Ascend<span style="color:rgba(200,153,106,0.55);">X</span></p>
  <p style="font-family:'Jost',sans-serif;font-size:0.58rem;letter-spacing:0.22em;
     text-transform:uppercase;color:rgba(200,153,106,0.22);margin:0;">
     AI Productivity Intelligence Platform</p>
</div>
""", unsafe_allow_html=True)