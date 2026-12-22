import streamlit as st
import streamlit.components.v1 as components


def load_css():
    st.markdown("""<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@600;700;800&display=swap');
    :root { --ink:#17213c; --muted:#6d7893; --purple:#6857e8; --cyan:#21b8c7; }
    html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
    .stApp { background:linear-gradient(135deg,#f5f7ff 0%,#f8faff 55%,#effbfc 100%); color:var(--ink); }
    [data-testid="stHeader"] { background:transparent; }
    .block-container { max-width:1180px; padding-top:1.4rem; padding-bottom:3rem; }
    h1,h2,h3 { font-family:'Manrope',sans-serif!important; color:#182342!important; }
    .brandbar { background:linear-gradient(110deg,#211b55,#5143bd 58%,#1a9eae); color:white; padding:22px 28px; border-radius:22px; margin-bottom:22px; box-shadow:0 14px 35px #38328b25; }
    .brandname { font-family:'Manrope',sans-serif; font-size:28px; font-weight:800; letter-spacing:-1px; }
    .brandtag { color:#e1e6ff; font-size:13px; margin-top:3px; }
    .eyebrow { color:#7467d9; text-transform:uppercase; letter-spacing:2px; font-size:11px; font-weight:800; }
    .hero { padding:32px 34px; border-radius:24px; background:linear-gradient(120deg,#fff 0%,#f1f0ff 65%,#e8fbfc 100%); border:1px solid #e8eaff; margin:12px 0 22px; }
    .hero h1 { font-size:42px!important; line-height:1.12; margin:8px 0 12px; }
    .hero p { color:#68738d; font-size:16px; max-width:650px; }
    .feature { background:white; border:1px solid #e9ecf6; border-radius:18px; padding:20px; min-height:132px; box-shadow:0 7px 22px #202b4b08; }
    .feature-icon { font-size:26px; }
    .feature-title { font-weight:800; color:#20294a; margin:9px 0 5px; }
    .feature-copy { font-size:13px; color:#78829a; }
    .panel { background:white; border:1px solid #e8ebf5; border-radius:18px; padding:22px; box-shadow:0 8px 24px #202b4b09; margin-bottom:14px; }
    .question-card { background:white; border:1px solid #e7eaf4; border-radius:17px; padding:18px 20px; margin:12px 0; box-shadow:0 6px 20px #202b4b08; }
    .question-label { color:#7668dc; font-size:11px; font-weight:800; letter-spacing:1.4px; }
    .question-text { color:#20294a; font-size:16px; font-weight:700; margin:8px 0 12px; }
    .small-muted { color:#7b849b; font-size:13px; }
    div.stButton > button { border-radius:11px; border:0; background:linear-gradient(100deg,#6756e8,#4c7de5); color:white; font-weight:700; padding:.62rem 1rem; box-shadow:0 5px 14px #6756e82b; }
    div.stButton > button:hover { color:white; border:0; filter:brightness(1.06); }
    div[data-testid="stTextInput"] input, div[data-testid="stSelectbox"] div[role="combobox"] { border-radius:10px; }
    [data-testid="stMetric"] { background:white; padding:16px; border:1px solid #e8ebf5; border-radius:16px; }
    [data-testid="stSidebar"] { background:#211d50; }
    [data-testid="stSidebar"] * { color:white!important; }
    hr { border-color:#e9ecf5; }
    </style>""", unsafe_allow_html=True)


def brand_header(subtitle="AI-powered assessment workspace"):
    components.html("""<div style='font-family:Arial,sans-serif;background:linear-gradient(110deg,#211b55,#5143bd 58%,#1a9eae);color:#fff;padding:20px 26px;border-radius:20px;box-shadow:0 14px 35px #38328b25;display:flex;align-items:center;justify-content:space-between;gap:12px'>
    <div><div style='font-size:27px;font-weight:800;letter-spacing:-1px'>✦ TestCraft</div><div style='font-size:12px;color:#e1e6ff;margin-top:3px'>AI-powered question generation platform</div></div>
    <div id='tc-clock' style='font-size:12px;color:#e1e6ff;text-align:right'>Your learning workspace</div></div>
    <script>const el=document.getElementById('tc-clock');function tick(){if(el)el.textContent=new Date().toLocaleString([], {weekday:'short',hour:'2-digit',minute:'2-digit'});}tick();setInterval(tick,30000);</script>""", height=92)
