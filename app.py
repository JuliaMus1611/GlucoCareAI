"""Offline educational demonstration with fixed synthetic inputs."""
from pathlib import Path
import json

import numpy as np
import streamlit as st
import plotly.graph_objects as go
from scipy.special import expit, logit

from inference import load_models, online_states, replay

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT.parent / 'local_models'
SCENARIOS = {
    'Falling glucose': [145, 138, 130, 120, 107, 94, 82, 73, 65, 61, 75, 82, 91, 100, 105, 110, 115, 120],
    'Stable glucose': [115, 116, 114, 117, 115, 116, 118, 116, 115, 117, 116, 119],
    'Rising glucose': [110, 120, 133, 149, 166, 183, 197, 211, 224, 235, 244, 250],
}

st.set_page_config(page_title='GlucoCare AI', page_icon='🩵', layout='wide')
st.markdown('''<style>
:root { color-scheme: dark; --gc-bg:#081421; --gc-panel:#102536; --gc-border:#36566b;
        --gc-text:#edf5fc; --gc-muted:#b8cbd9; --gc-accent:#64e4d7; }
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background:var(--gc-bg); color:var(--gc-text);
}
[data-testid="stHeader"] {
    background:var(--gc-bg); color:var(--gc-text); border-bottom:1px solid #203a4d;
}
[data-testid="stToolbar"], [data-testid="stToolbar"] button,
[data-testid="stSidebarCollapsedControl"] button { color:var(--gc-text); }
[data-testid="stMainBlockContainer"] {
    max-width:1600px; padding:2.5rem clamp(1rem, 3vw, 3rem) 2rem;
}
h1,h2,h3,h4,h5,h6, [data-testid="stMarkdownContainer"],
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p {
    color:var(--gc-text);
}
h1 {font-size:clamp(1.9rem, 3vw, 2.8rem); letter-spacing:-.03em;}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {
    color:var(--gc-muted); line-height:1.55;
}
[data-testid="stSidebar"] {
    background:#0d2030; color:var(--gc-text); border-right:1px solid #28465a;
}
[data-testid="stSidebar"] :is(h1,h2,h3,p,label) {color:var(--gc-text);}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {color:var(--gc-muted);}
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
    font-size:.9rem; line-height:1.5; white-space:normal;
}
[data-testid="stSidebar"] hr {border-color:var(--gc-border);}
[data-testid="stButton"] button {
    width:100%; min-height:2.75rem; background:#16384a; color:var(--gc-text);
    border:1px solid #46758a; border-radius:10px; padding:.65rem .85rem;
}
[data-testid="stButton"] button p {color:inherit; white-space:normal; line-height:1.4;}
[data-testid="stButton"] button:hover {
    background:#205269; border-color:var(--gc-accent); color:#ffffff;
}
[data-testid="stButton"] button:focus-visible,
[data-testid="stNumberInput"] input:focus-visible {
    outline:2px solid var(--gc-accent); outline-offset:3px;
}
[data-baseweb="select"] > div, [data-baseweb="input"],
[data-baseweb="base-input"], [data-testid="stNumberInput"] input {
    background:#122d40; color:var(--gc-text); border-color:#54758a;
}
[data-baseweb="select"] :is(span,input), [data-testid="stNumberInput"] input {
    color:var(--gc-text); -webkit-text-fill-color:var(--gc-text);
}
[data-testid="stNumberInput"] button {
    background:#1b3d51; color:var(--gc-text); border-color:var(--gc-border);
}
input::placeholder {color:var(--gc-muted); opacity:1;}
[data-baseweb="popover"], [role="listbox"], [role="option"] {
    background:#122d40; color:var(--gc-text);
}
[role="option"][aria-selected="true"], [role="option"]:hover {background:#205269;}
[data-testid="stAlert"] {
    background:#302b1d; color:#fff1ca; border:1px solid #9b8245; border-radius:12px;
}
[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
[data-testid="stAlert"] p {color:#fff1ca; line-height:1.5;}
.st-key-kpi-grid [data-testid="stHorizontalBlock"] {
    display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));
    gap:1rem; align-items:stretch;
}
.st-key-kpi-grid [data-testid="stColumn"] {
    width:100% !important; min-width:0 !important; max-width:none !important;
}
.st-key-kpi-grid [data-testid="stMetric"] {
    box-sizing:border-box; width:100%; min-width:0; min-height:145px;
    background:linear-gradient(145deg,#132e40,#102536);
    border:1px solid var(--gc-border); border-top:3px solid #43b9b1;
    border-radius:14px; padding:1.1rem 1.15rem;
}
.st-key-kpi-grid [data-testid="stMetricLabel"],
.st-key-kpi-grid [data-testid="stMetricLabel"] * {
    color:#c7dce9; font-size:.9rem; line-height:1.45;
    white-space:normal !important; overflow:visible !important;
    text-overflow:clip !important; max-width:100%;
}
.st-key-kpi-grid [data-testid="stMetricValue"],
.st-key-kpi-grid [data-testid="stMetricValue"] > div {
    color:var(--gc-accent); font-size:clamp(1.35rem,1.7vw,1.85rem);
    font-weight:650; line-height:1.3; font-variant-numeric:tabular-nums;
    white-space:normal !important; overflow:visible !important;
    text-overflow:clip !important; overflow-wrap:anywhere; max-width:100%;
}
@media (max-width:640px) {
    [data-testid="stMainBlockContainer"] {padding:2rem 1rem 1.5rem;}
    .st-key-kpi-grid [data-testid="stHorizontalBlock"] {grid-template-columns:1fr; gap:.75rem;}
    .st-key-kpi-grid [data-testid="stMetric"] {min-height:110px; padding:1rem;}
    .st-key-kpi-grid [data-testid="stMetricValue"],
    .st-key-kpi-grid [data-testid="stMetricValue"] > div {font-size:1.5rem;}
}
</style>''', unsafe_allow_html=True)

@st.cache_resource
def trusted_models():
    return load_models(ASSETS)


st.title('GlucoCare AI')
st.caption('Predictive glucose analytics • Medical AI research and education prototype')
st.warning('Synthetic-data demonstration only. Not clinically validated. Not for treatment decisions, patient monitoring or emergency alerts.')
try:
    reg, hypo, cal, threshold, cooldown = trusted_models()
    metrics = json.loads((ROOT / 'metrics.json').read_text(encoding='utf-8'))
except (OSError, ValueError, KeyError, TypeError, RuntimeError):
    st.error('Verified local assets are missing or invalid. See the README for setup.')
    st.stop()

with st.sidebar:
    st.header('Simulation controls')
    scenario = st.selectbox('Synthetic scenario', list(SCENARIOS))
    if st.session_state.get('scenario') != scenario:
        st.session_state.scenario = scenario
        st.session_state.glucose = SCENARIOS[scenario][:6].copy()
    if st.button('Reset simulation'):
        st.session_state.glucose = SCENARIOS[scenario][:6].copy()
    if st.button('Next synthetic reading (+5 min)'):
        i = len(st.session_state.glucose)
        if i < len(SCENARIOS[scenario]):
            st.session_state.glucose.append(SCENARIOS[scenario][i])
        else:
            st.info('End of preset. Reset or choose another scenario.')
    st.divider()
    st.write(f'Frozen threshold: **{threshold:.2%}**')
    st.write(f'Cooldown: **{cooldown} min**')
    st.caption('Simulation time, not wall-clock time.')

g = np.array(st.session_state.glucose, dtype=float)
t = np.arange(len(g)) * 5
rows = online_states(t, g)
ix = [i for i,r in enumerate(rows) if r['prediction_eligible']]
risks = np.full(len(g), np.nan)
if ix:
    X = np.asarray([rows[i]['features'] for i in ix], dtype=np.float32)
    p = np.asarray(hypo.predict(X, num_threads=4))
    risks[ix] = expit(cal['slope'] * logit(np.clip(p, cal['epsilon'], 1-cal['epsilon'])) + cal['intercept'])
# Replay chronologically; an alert does not stop future model predictions.
alerts = replay(t, ix, risks, threshold, cooldown)
last = t[alerts[-1]] if alerts else None
now = t[-1]
remaining = max(0, cooldown - (now-last)) if last is not None else 0
forecast = float(reg.predict(g[-6:].astype(np.float32).reshape(1,6), num_threads=4)[0])
risk = risks[-1]
state = rows[-1]['state']
if len(g)-1 in alerts:
    status = 'Simulated alert'
elif not np.isfinite(risk):
    status = 'Not eligible'
elif risk >= threshold and remaining > 0:
    status = 'Cooldown blocked'
else:
    status = 'No new alert'

with st.container(key='kpi-grid'):
    c1,c2,c3,c4 = st.columns(4)
    c1.metric('Current glucose', f'{g[-1]:.0f} mg/dL')
    c2.metric('Forecast at +30 min', f'{forecast:.1f} mg/dL')
    c3.metric('New hypoglycemia risk', f'{risk:.1%}' if np.isfinite(risk) else 'N/A')
    c4.metric('Alert status', status)
st.caption('REG estimates a single value at +30 min; it has limited performance in hypoglycemia. HIPO estimates new onset within 30 min only in AT_RISK state.')

st.subheader('Glucose trajectory')
# Presentation only: use the existing simulation and already computed REG value.
fig = go.Figure()
fig.add_trace(go.Scatter(
    x=t.tolist(), y=g.tolist(), mode='lines+markers', name='Synthetic CGM history',
    line=dict(color='#64e4d7', width=3), marker=dict(size=6),
    hovertemplate='Simulation: %{x:.0f} min<br>Glucose: %{y:.1f} mg/dL<extra>History</extra>',
))
fig.add_trace(go.Scatter(
    x=[int(now)], y=[float(g[-1])], mode='markers', name='Current measurement',
    marker=dict(size=13, color='#edf5fc', line=dict(color='#64e4d7', width=3)),
    hovertemplate='Simulation: %{x:.0f} min<br>Current: %{y:.1f} mg/dL<extra></extra>',
))
# A single independent marker, never a line or an extrapolated trajectory.
fig.add_trace(go.Scatter(
    x=[int(now) + 30], y=[forecast], mode='markers', name='REG estimate (+30 min)',
    marker=dict(size=13, symbol='diamond', color='#ffd47c', line=dict(color='#081421', width=1)),
    hovertemplate='Simulation: %{x:.0f} min (+30 min)<br>REG: %{y:.1f} mg/dL<extra>Single-point estimate</extra>',
))
fig.add_hline(y=70, line_dash='dash', line_color='#ffb4a2', line_width=1,
              annotation_text='70 mg/dL', annotation_position='top left',
              annotation_font_color='#ffb4a2')
fig.add_hline(y=180, line_dash='dash', line_color='#b8cbd9', line_width=1,
              annotation_text='180 mg/dL', annotation_position='top left',
              annotation_font_color='#b8cbd9')
chart_low = min(float(g.min()), forecast, 70.0)
chart_high = max(float(g.max()), forecast, 180.0)
chart_padding = max(10.0, (chart_high - chart_low) * 0.1)
fig.update_layout(
    template='plotly_dark', paper_bgcolor='#081421', plot_bgcolor='#102536',
    font=dict(color='#edf5fc', size=13), height=460, autosize=True,
    margin=dict(l=55, r=20, t=25, b=100),
    legend=dict(orientation='h', x=0, y=-0.25, xanchor='left', yanchor='top',
                font=dict(color='#edf5fc', size=12)),
    hoverlabel=dict(bgcolor='#122d40', font_color='#edf5fc'),
    xaxis=dict(title='Simulation time (min)', range=[-2, int(now) + 35],
               gridcolor='#28465a', zeroline=False, automargin=True),
    yaxis=dict(title='Glucose (mg/dL)',
               range=[chart_low - chart_padding, chart_high + chart_padding],
               gridcolor='#28465a', zeroline=False, automargin=True),
)
st.plotly_chart(fig, width='stretch', theme=None,
                config={'responsive': True, 'displayModeBar': False, 'scrollZoom': False},
                key='glucose-trajectory')
st.caption('Synthetic measurements only. The diamond is one REG estimate at +30 min, not a predicted trajectory. Not clinically validated.')

with st.sidebar.expander('Saved model metrics'):
    reg_test = metrics['REG']
    st.write(f"REG TEST: MAE **{reg_test['MAE']:.2f} mg/dL**, RMSE **{reg_test['RMSE']:.2f} mg/dL**")
    for split in ('TEST', 'RESERVE'):
        alarms = metrics[split]
        st.write(f"HIPO {split}: recall **{alarms['recall']:.2%}**, "
                 f"recall at 15+ min **{alarms['recall15']:.2%}**, "
                 f"false alerts per assessable patient-day **{alarms['false_per_day']:.4f}**, median lead **{alarms['lead_quartiles'][1]:.0f} min**")
    st.caption('Retrospective results from the frozen research models. No clinical validation.')
