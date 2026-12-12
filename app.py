import json
import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types

st.set_page_config(
    page_title="ابزار پرامپت‌ساز هوشمند | Smart Prompt Builder",
    page_icon="✨",
    layout="wide",
)

# دیکشنری متن‌های رابط کاربری (فارسی / انگلیسی)
UI_TEXT = {
    "fa": {
        "dir": "rtl",
        "align": "right",
        "title": "✨ ابزار پرامپت‌ساز هوشمند",
        "subtitle": (
            "با این ابزار دیگه نگران پرامپت نوشتن نباش ! 🗿<br>"
            "به راحتی فقط هر چیزی که میخوای و درخواستی که داری رو به زبون خودت بنویس و این ابزار اتوماتیک اون رو تبدیل میکنه به پرامپت حرفه ای و با ساختار اصولی تا بتونی بهترین خروجی رو از هوش مصنوعی و چت بات ها بگیری 🧾<br>"
            "تازه اگر هم خواستی پرامپتت رو میتونی مطابق میل خودت ویرایش و شخصی سازی کنی💻"
        ),
        "sec1_title": "تنظیمات پرامپت خروجی",
        "sec1_desc": "تنظیمات اولیه رو مطابق با درخواست خودت تنظیم کن و درخواستت هم به زبان ساده و خودمونی بنویس !",
        "category_label": "حوزه کاربری",
        "categories": [
            "عمومی و همه‌منظوره",
            "برنامه‌نویسی و فنی",
            "آموزش و تدریس",
            "تولید محتوا و بازاریابی",
            "تحلیل و بررسی",
        ],
        "tone_label": "لحن خروجی",
        "tones": [
            "حرفه‌ای و دقیق",
            "ساده و روان (ملموس)",
            "آموزشی و گام‌به‌گام",
            "خلاقانه و جذاب",
        ],
        "level_label": "سطح تخصص",
        "levels": ["مبتدی", "متوسط", "پیشرفته"],
        "style_label": "قالب ساختاری پرامپت",
        "styles": [
            "ساختار ۴بخشی استاندارد",
            "کوتاه و چکیده",
            "عمیق و جزئیات‌محور",
            "مرحله‌به‌مرحله اجرایی",
        ],
        "idea_label": "درخواست و ایده خودت رو به زبون ساده و روان بنویس اینجا :",
        "idea_placeholder": "مثلاً: یک توضیح ساده و ملموس برای مفهوم متغیر در پایتون بنویس یا یک سناریوی کوتاه برای معرفی محصول...",
        "generate_btn": "✨ ساخت پرامپت حرفه‌ای",
        "empty_idea_warn": "لطفاً ابتدا یک ایده یا درخواست داخل کادر بنویس.",
        "generating_msg": "در حال مهندسی پرامپت...",
        "sec2_title": "پرامپت آماده، کپی و ویرایش تعاملی",
        "copy_btn": "📋 کپی متن پرامپت",
        "copied_msg": "کپی شد!",
        "edit_title": "💬 درخواست ویرایش، خلاصه‌سازی، افزایش جزئیات یا تغییر بخش‌ها",
        "edit_label": "چه تغییری روی پرامپت بالا اعمال شود؟",
        "edit_placeholder": "مثلاً: این بخش را کوتاه‌تر کن، یک شرط درباره خروجی جدول اضافه کن، لحنش را ساده‌تر کن یا بند سوم را تغییر بده...",
        "apply_edit_btn": "🛠️ اعمال تغییر روی پرامپت",
        "clear_btn": "پاک کردن خروجی",
        "empty_edit_warn": "لطفاً بنویس چه تغییری روی پرامپت اعمال شود.",
        "refining_msg": "در حال اعمال ویرایش روی پرامپت...",
        "ai_jump_title": "میانبر برای اجرای چند تا هوش مصنوعی معروف 🏍",
        "history_title": "🕒 تاریخچه این نشست",
        "clear_history": "🗑️ پاک کردن تاریخچه",
        "empty_history": "هنوز پرامپتی در این نشست ساخته نشده است.",
        "load_edit": "بارگذاری برای ویرایش",
        "footer_credit": "ساخته شده توسط poker-_-face",
        "secret_err": "کلید GEMINI_API_KEY در تنظیمات Secrets پیدا نشد. لطفاً آن را در بخش Secrets محیط ابری تنظیم کنید.",
        "api_err": "خطایی هنگام ارتباط با مدل رخ داد: ",
        "out_lang": "فارسی",
    },
    "en": {
        "dir": "ltr",
        "align": "left",
        "title": "✨ Smart Prompt Builder Tool",
        "subtitle": (
            "Stop worrying about writing prompts from scratch! 🗿<br>"
            "Simply write what you want in your own words, and this tool automatically turns it into a structured, high-precision prompt so you get the best results from AI tools and chatbots. 🧾<br>"
            "Whenever you want, you can also edit and customize your prompt right here. 💻"
        ),
        "sec1_title": "Output Prompt Settings",
        "sec1_desc": "Adjust the initial settings to match your goal and write your request in simple, natural words!",
        "category_label": "Category",
        "categories": [
            "General & Versatile",
            "Programming & Technical",
            "Teaching & Education",
            "Content & Marketing",
            "Analysis & Research",
        ],
        "tone_label": "Output Tone",
        "tones": [
            "Professional & Precise",
            "Simple & Clear",
            "Educational & Step-by-Step",
            "Creative & Engaging",
        ],
        "level_label": "Expertise Level",
        "levels": ["Beginner", "Intermediate", "Advanced"],
        "style_label": "Prompt Structure",
        "styles": [
            "4-Part Standard Structure",
            "Short & Concise",
            "Deep & Detailed",
            "Step-by-Step Actionable",
        ],
        "idea_label": "Write your idea or request in simple, clear words here:",
        "idea_placeholder": "e.g., Explain Python variables simply or draft a short product launch script...",
        "generate_btn": "✨ Generate Pro Prompt",
        "empty_idea_warn": "Please write an idea or request first.",
        "generating_msg": "Engineering your prompt...",
        "sec2_title": "Ready Prompt, Copy & Interactive Refinement",
        "copy_btn": "📋 Copy Prompt",
        "copied_msg": "Copied!",
        "edit_title": "💬 Request Edits, Summarization, Expansion, or Section Changes",
        "edit_label": "What changes should be applied to the prompt above?",
        "edit_placeholder": "e.g., Make it shorter, add a markdown table requirement, simplify the tone, or rewrite the third section...",
        "apply_edit_btn": "🛠️ Apply Changes to Prompt",
        "clear_btn": "Clear Output",
        "empty_edit_warn": "Please describe the changes you want to apply.",
        "refining_msg": "Applying edits to your prompt...",
        "ai_jump_title": "Shortcuts to Launch Popular AI Tools 🏍",
        "history_title": "🕒 Session History",
        "clear_history": "🗑️ Clear History",
        "empty_history": "No prompts generated in this session yet.",
        "load_edit": "Load to Edit",
        "footer_credit": "Created by poker-_-face",
        "secret_err": "GEMINI_API_KEY was not found in Secrets. Please configure it in your cloud Secrets settings.",
        "api_err": "An error occurred while communicating with the model: ",
        "out_lang": "English",
    },
}

# آیکون/بج SVG اختصاصی برای هر هوش مصنوعی
AI_BADGES_SVG = {
    "ChatGPT": """
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" style="flex-shrink:0;">
      <circle cx="12" cy="12" r="10" fill="#10a37f"/>
      <path d="M12 6.5a3.2 3.2 0 0 1 3.2 3.2v1.1l1.9 1.1a3.2 3.2 0 0 1-1.6 6l-1.9-1.1-1.9 1.1a3.2 3.2 0 0 1-4.4-1.2 3.2 3.2 0 0 1 1.2-4.4l1.9-1.1V9.7A3.2 3.2 0 0 1 12 6.5Z" stroke="#fff" stroke-width="1.6"/>
    </svg>
    """,
    "Claude": """
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" style="flex-shrink:0;">
      <rect width="24" height="24" rx="7" fill="#d97757"/>
      <path d="M12 5.5l1.7 4.4 4.8.4-3.7 3 1.2 4.7-4-2.6-4 2.6 1.2-4.7-3.7-3 4.8-.4L12 5.5Z" fill="#fff"/>
    </svg>
    """,
    "Gemini": """
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" style="flex-shrink:0;">
      <defs>
        <linearGradient id="gemGrad" x1="2" y1="2" x2="22" y2="22" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#4f86f7"/>
          <stop offset="55%" stop-color="#9b72cb"/>
          <stop offset="100%" stop-color="#d96570"/>
        </linearGradient>
      </defs>
      <path d="M12 2.5c0 5.4-4.1 9.5-9.5 9.5 5.4 0 9.5 4.1 9.5 9.5 0-5.4 4.1-9.5 9.5-9.5-5.4 0-9.5-4.1-9.5-9.5Z" fill="url(#gemGrad)"/>
    </svg>
    """,
    "Copilot": """
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" style="flex-shrink:0;">
      <defs>
        <linearGradient id="copGrad" x1="3" y1="3" x2="21" y2="21" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#00b7ff"/>
          <stop offset="100%" stop-color="#8a4fff"/>
        </linearGradient>
      </defs>
      <rect x="3" y="5" width="18" height="14" rx="7" fill="url(#copGrad)"/>
      <circle cx="9.5" cy="12" r="2" fill="#fff"/>
      <circle cx="14.5" cy="12" r="2" fill="#fff"/>
    </svg>
    """,
    "Grok": """
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" style="flex-shrink:0;">
      <rect width="24" height="24" rx="7" fill="#18181b"/>
      <path d="M6.5 17.5L17.5 6.5M8.5 7.5h9v9" stroke="#fff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
    """,
    "NotebookLM": """
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" style="flex-shrink:0;">
      <rect x="4" y="3" width="16" height="18" rx="4" fill="#2563eb"/>
      <path d="M8 8h8M8 12h8M8 16h5" stroke="#fff" stroke-width="2" stroke-linecap="round"/>
    </svg>
    """,
}

AI_TOOLS = [
    ("ChatGPT", "https://chatgpt.com/"),
    ("Claude", "https://claude.ai/"),
    ("Gemini", "https://gemini.google.com/"),
    ("Copilot", "https://copilot.microsoft.com/"),
    ("Grok", "https://grok.com/"),
    ("NotebookLM", "https://notebooklm.google.com/"),
]

# وضعیت زبان در session_state
if "ui_lang" not in st.session_state:
    st.session_state.ui_lang = "fa"

# دریافت انتخاب زبان از کامپوننت دکمه‌ای سوئیچ زبان داخل هدر
lang_choice = st.session_state.ui_lang
t = UI_TEXT[lang_choice]
is_rtl = t["dir"] == "rtl"

# استایل کلی برنامه
BACKGROUND_IMAGE_URL = ""  # در صورت تمایل آدرس تصویر پس‌زمینه را اینجا قرار دهید

bg_css = (
    f"""
    .stApp {{
        background-image: linear-gradient(rgba(248, 250, 252, 0.88), rgba(238, 242, 255, 0.90)), url("{BACKGROUND_IMAGE_URL}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    """
    if BACKGROUND_IMAGE_URL.strip()
    else """
    .stApp {
        background: radial-gradient(circle at top right, #e0e7ff 0%, #f8fafc 45%, #eef2ff 100%);
    }
    """
)

st.markdown(
    f"""
    <style>
    {bg_css}

    .block-container {{
        direction: {t["dir"]};
        text-align: {t["align"]};
        max-width: 1080px;
        padding-top: 1.2rem;
        padding-bottom: 2.5rem;
    }}

    p, label, h1, h2, h3, h4, .stMarkdown, .stCaption {{
        direction: {t["dir"]};
        text-align: {t["align"]};
    }}

    textarea, input {{
        direction: {t["dir"]};
        text-align: {t["align"]};
    }}

    pre, code {{
        direction: {t["dir"]} !important;
        text-align: {t["align"]} !important;
        white-space: pre-wrap !important;
        word-break: break-word !important;
    }}

    .hero-banner {{
        background: linear-gradient(125deg, #0f172a 0%, #1e293b 55%, #1d4ed8 100%);
        color: #ffffff;
        padding: 24px 28px;
        border-radius: 18px;
        margin-bottom: 18px;
        box-shadow: 0 12px 28px rgba(15, 23, 42, 0.14);
        border: 1px solid rgba(255, 255, 255, 0.12);
    }}
    .hero-banner h1 {{
        color: #ffffff !important;
        margin: 0 0 10px 0;
        font-size: 1.75rem;
        font-weight: 700;
        text-align: {t["align"]} !important;
    }}
    .hero-banner .hero-sub {{
        color: #e2e8f0 !important;
        margin: 0;
        font-size: 0.98rem;
        line-height: 1.85;
        text-align: {t["align"]} !important;
    }}

    .section-box {{
        background: rgba(255, 255, 255, 0.95);
        border: 1px solid #cbd5e1;
        border-radius: 16px;
        padding: 20px 22px;
        margin-bottom: 18px;
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.05);
    }}
    .section-box h3 {{
        margin: 0 0 6px 0;
        color: #0f172a;
    }}
    .section-desc {{
        color: #475569;
        font-size: 0.95rem;
        margin: 0 0 16px 0;
        line-height: 1.65;
    }}

    div.stButton > button[kind="primary"] {{
        background: linear-gradient(90deg, #2563eb 0%, #4f46e5 100%);
        color: #ffffff;
        border: none;
        border-radius: 12px;
        padding: 0.72rem 1.3rem;
        font-weight: 600;
        box-shadow: 0 4px 14px rgba(37, 99, 235, 0.25);
        transition: all 0.18s ease;
    }}
    div.stButton > button[kind="primary"]:hover {{
        transform: translateY(-1px);
        box-shadow: 0 8px 20px rgba(37, 99, 235, 0.35);
    }}

    div.stButton > button[kind="secondary"] {{
        background-color: #ffffff;
        color: #0f172a;
        border: 1px solid #cbd5e1;
        border-radius: 12px;
        padding: 0.6rem 1rem;
        font-weight: 500;
        transition: all 0.18s ease;
    }}
    div.stButton > button[kind="secondary"]:hover {{
        background-color: #f1f5f9;
        border-color: #94a3b8;
    }}

    .ai-links-wrap {{
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        margin-top: 12px;
        direction: {t["dir"]};
    }}
    .ai-chip-btn {{
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 9px 15px;
        border-radius: 12px;
        background: #0f172a;
        color: #ffffff !important;
        text-decoration: none !important;
        font-size: 0.92rem;
        font-weight: 600;
        border: 1px solid #1e293b;
        transition: transform 0.15s ease, background-color 0.15s ease, border-color 0.15s ease;
    }}
    .ai-chip-btn:hover {{
        background: #1d4ed8;
        border-color: #3b82f6;
        transform: translateY(-1px);
    }}

    .footer-sign {{
        margin-top: 24px;
        padding: 14px 18px;
        text-align: center;
        color: #475569;
        font-size: 0.92rem;
        font-weight: 600;
        background: rgba(255, 255, 255, 0.85);
        border: 1px solid #e2e8f0;
        border-radius: 14px;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# نوار سوئیچ زبان کاملاً نمایان در بالای صفحه
lang_bar_html = f"""
<div style="
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 10px;
    margin-bottom: 12px;
    direction: {t["dir"]};
">
    <button onclick="setLang('fa')" style="
        padding: 8px 14px;
        border-radius: 11px;
        border: 1.5px solid {"#2563eb" if lang_choice == "fa" else "#cbd5e1"};
        background: {"linear-gradient(90deg, #2563eb, #4f46e5)" if lang_choice == "fa" else "#ffffff"};
        color: {"#ffffff" if lang_choice == "fa" else "#0f172a"};
        font-weight: 700;
        font-size: 13.5px;
        cursor: pointer;
        box-shadow: {"0 4px 12px rgba(37,99,235,0.22)" if lang_choice == "fa" else "none"};
    ">🇮🇷 ☀️ فارسی</button>
    <button onclick="setLang('en')" style="
        padding: 8px 14px;
        border-radius: 11px;
        border: 1.5px solid {"#2563eb" if lang_choice == "en" else "#cbd5e1"};
        background: {"linear-gradient(90deg, #2563eb, #4f46e5)" if lang_choice == "en" else "#ffffff"};
        color: {"#ffffff" if lang_choice == "en" else "#0f172a"};
        font-weight: 700;
        font-size: 13.5px;
        cursor: pointer;
        box-shadow: {"0 4px 12px rgba(37,99,235,0.22)" if lang_choice == "en" else "none"};
    ">🌐 🏴󠁧󠁢󠁥󠁮󠁧󠁿 English</button>
</div>
<script>
function setLang(code) {{
    const url = new URL(window.parent.location.href);
    url.searchParams.set("lang", code);
    window.parent.location.href = url.toString();
}}
</script>
"""

if "lang" in st.query_params and st.query_params["lang"] in ("fa", "en"):
    st.session_state.ui_lang = st.query_params["lang"]
    lang_choice = st.session_state.ui_lang
    t = UI_TEXT[lang_choice]
    is_rtl = t["dir"] == "rtl"

components.html(lang_bar_html, height=52)

# هدر اصلی
st.markdown(
    f"""
    <div class="hero-banner">
        <h1>{t["title"]}</h1>
        <div class="hero-sub">{t["subtitle"]}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# خواندن امن کلید API از Secrets
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    st.error(t["secret_err"])
    st.stop()

client = genai.Client(api_key=api_key)

# حافظه نشست و مقادیر انتخابی منوهای کلیکی
if "history" not in st.session_state:
    st.session_state.history = []
if "active_prompt" not in st.session_state:
    st.session_state.active_prompt = ""
if "active_meta" not in st.session_state:
    st.session_state.active_meta = {}
if "sel_category" not in st.session_state:
    st.session_state.sel_category = UI_TEXT["fa"]["categories"][0]
if "sel_tone" not in st.session_state:
    st.session_state.sel_tone = UI_TEXT["fa"]["tones"][0]
if "sel_level" not in st.session_state:
    st.session_state.sel_level = UI_TEXT["fa"]["levels"][0]
if "sel_style" not in st.session_state:
    st.session_state.sel_style = UI_TEXT["fa"]["styles"][0]


def click_only_dropdown(label: str, options: list[str], current_value: str, param_key: str, dir_str: str, align_str: str) -> str:
    """منوی کشویی کاملاً کلیکی (بدون قابلیت تایپ یا تغییر متن توسط کاربر)."""
    if param_key in st.query_params and st.query_params[param_key] in options:
        current_value = st.query_params[param_key]
    elif current_value not in options:
        current_value = options[0]

    options_json = json.dumps(options, ensure_ascii=False)
    selected_json = json.dumps(current_value, ensure_ascii=False)
    safe_id = f"dd_{param_key}"

    html = f"""
    <div style="direction:{dir_str}; text-align:{align_str}; font-family:inherit; position:relative; user-select:none;">
        <div style="font-size:14px; font-weight:600; color:#0f172a; margin-bottom:6px;">{label}</div>
        <button type="button" id="{safe_id}_btn" onclick="toggleDD_{safe_id}(event)" style="
            width:100%;
            display:flex;
            justify-content:space-between;
            align-items:center;
            padding:9px 12px;
            border-radius:10px;
            border:1px solid #cbd5e1;
            background:#ffffff;
            color:#0f172a;
            font-size:14px;
            font-weight:500;
            cursor:pointer;
            text-align:{align_str};
        ">
            <span id="{safe_id}_val">{current_value}</span>
            <span style="font-size:11px; color:#475569;">▼</span>
        </button>
        <div id="{safe_id}_menu" style="
            display:none;
            position:fixed;
            z-index:99999;
            background:#ffffff;
            border:1px solid #cbd5e1;
            border-radius:10px;
            box-shadow:0 10px 25px rgba(15,23,42,0.14);
            margin-top:4px;
            min-width:200px;
            max-height:240px;
            overflow-y:auto;
        "></div>
    </div>
    <script>
    (function() {{
        const opts = {options_json};
        const cur = {selected_json};
        const btn = document.getElementById("{safe_id}_btn");
        const menu = document.getElementById("{safe_id}_menu");

        menu.innerHTML = "";
        opts.forEach((opt) => {{
            const item = document.createElement("div");
            item.textContent = opt;
            item.style.padding = "9px 12px";
            item.style.cursor = "pointer";
            item.style.fontSize = "13.5px";
            item.style.direction = "{dir_str}";
            item.style.textAlign = "{align_str}";
            item.style.background = (opt === cur) ? "#eff6ff" : "#ffffff";
            item.style.color = (opt === cur) ? "#1d4ed8" : "#0f172a";
            item.style.fontWeight = (opt === cur) ? "700" : "400";
            item.onmouseenter = () => {{ if (opt !== cur) item.style.background = "#f8fafc"; }};
            item.onmouseleave = () => {{ if (opt !== cur) item.style.background = "#ffffff"; }};
            item.onclick = (e) => {{
                e.stopPropagation();
                const url = new URL(window.parent.location.href);
                url.searchParams.set("{param_key}", opt);
                window.parent.location.href = url.toString();
            }};
            menu.appendChild(item);
        }});

        window["toggleDD_{safe_id}"] = function(e) {{
            e.stopPropagation();
            const isOpen = menu.style.display === "block";
            document.querySelectorAll('[id$="_menu"]').forEach(m => m.style.display = "none");
            if (!isOpen) {{
                const rect = btn.getBoundingClientRect();
                menu.style.top = (rect.bottom + 4) + "px";
                menu.style.left = rect.left + "px";
                menu.style.width = rect.width + "px";
                menu.style.display = "block";
            }}
        }};

        document.addEventListener("click", () => {{
            menu.style.display = "none";
        }});
    }})();
    </script>
    """
    components.html(html, height=84)
    return current_value


def copy_button(text_to_copy: str, button_label: str, copied_label: str, key_suffix: str = "main"):
    """دکمه کپی سریع متن پرامپت در کلیپ‌بورد."""
    safe_text = (
        text_to_copy.replace("\\", "\\\\")
        .replace("`", "\\`")
        .replace("$", "\\$")
    )
    html_code = f"""
    <div style="display:flex; align-items:center; gap:10px; margin: 8px 0 14px 0; direction:{t["dir"]};">
        <button id="copy-btn-{key_suffix}" onclick="copyPrompt_{key_suffix}()" style="
            background: linear-gradient(90deg, #0f172a 0%, #334155 100%);
            color: #ffffff;
            border: none;
            border-radius: 10px;
            padding: 9px 16px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
        ">{button_label}</button>
        <span id="copy-status-{key_suffix}" style="font-size: 13.5px; color: #15803d; font-weight: 700;"></span>
    </div>
    <script>
    function copyPrompt_{key_suffix}() {{
        const text = `{safe_text}`;
        navigator.clipboard.writeText(text).then(function() {{
            document.getElementById("copy-status-{key_suffix}").innerText = "{copied_label}";
            setTimeout(function() {{
                document.getElementById("copy-status-{key_suffix}").innerText = "";
            }}, 2000);
        }}, function() {{
            const ta = document.createElement("textarea");
            ta.value = text;
            document.body.appendChild(ta);
            ta.select();
            document.execCommand("copy");
            document.body.removeChild(ta);
            document.getElementById("copy-status-{key_suffix}").innerText = "{copied_label}";
            setTimeout(function() {{
                document.getElementById("copy-status-{key_suffix}").innerText = "";
            }}, 2000);
        }});
    }}
    </script>
    """
    components.html(html_code, height=52)


def build_initial_system_prompt(category: str, tone: str, level: str, template_style: str, out_lang: str) -> str:
    return f"""
You are a top-tier Prompt Engineer.
Your task is to take a simple, short user idea and transform it into a clear, structured, high-precision, and actionable prompt.

Selected configuration:
- Domain / Category: {category}
- Tone: {tone}
- Expertise Level: {level}
- Prompt Structure Style: {template_style}
- Output Language: {out_lang}

Structure the final prompt cleanly according to "{template_style}", including when appropriate:
1. Role: What persona or expert role the AI should adopt.
2. Context & Goal: Background context and desired objective.
3. Task: Exact steps, deliverables, or actions required.
4. Constraints, Tone & Format: Tone ({tone}), level ({level}), formatting rules, and key constraints.

Return ONLY the final ready-to-copy prompt in {out_lang} (unless the user explicitly requests another language). Do not add outside commentary or filler.
"""


def build_refine_system_prompt(out_lang: str) -> str:
    return f"""
You are a top-tier Prompt Engineer and prompt refinement specialist.
The user provides a "Current Prompt" and a "Modification Request" (such as making it shorter, expanding details, adding/removing constraints or features, changing tone, or editing a specific section).

Your task is to update and rewrite the current prompt so that all requested edits are accurately integrated into a clean, cohesive, ready-to-copy prompt in {out_lang} (unless the user explicitly asks for another language).
Return ONLY the updated prompt with no extra intro or explanation outside the prompt itself.
"""


# نوار کناری تاریخچه
with st.sidebar:
    st.markdown(f"### {t['history_title']}")
    if st.session_state.history:
        if st.button(t["clear_history"], use_container_width=True):
            st.session_state.history = []
            st.rerun()

        for idx, item in enumerate(st.session_state.history, start=1):
            with st.expander(f"{idx}. {item['idea'][:30]}..."):
                st.caption(f"{item['category']} | {item['tone']} | {item['level']}")
                st.code(item["prompt"], language="markdown")
                if st.button(t["load_edit"], key=f"load_{idx}", use_container_width=True):
                    st.session_state.active_prompt = item["prompt"]
                    st.session_state.active_meta = {
                        "idea": item["idea"],
                        "category": item["category"],
                        "tone": item["tone"],
                        "level": item["level"],
                        "template_style": item.get("template_style", t["styles"][0]),
                    }
                    st.rerun()
    else:
        st.info(t["empty_history"])

# بخش اول: تنظیمات پرامپت خروجی
st.markdown(
    f'<div class="section-box"><h3>{t["sec1_title"]}</h3><p class="section-desc">{t["sec1_desc"]}</p>',
    unsafe_allow_html=True,
)

c1, c2, c3, c4 = st.columns(4)
with c1:
    category = click_only_dropdown(
        t["category_label"], t["categories"], st.session_state.sel_category, "cat", t["dir"], t["align"]
    )
    st.session_state.sel_category = category
with c2:
    tone = click_only_dropdown(
        t["tone_label"], t["tones"], st.session_state.sel_tone, "tone", t["dir"], t["align"]
    )
    st.session_state.sel_tone = tone
with c3:
    level = click_only_dropdown(
        t["level_label"], t["levels"], st.session_state.sel_level, "lvl", t["dir"], t["align"]
    )
    st.session_state.sel_level = level
with c4:
    template_style = click_only_dropdown(
        t["style_label"], t["styles"], st.session_state.sel_style, "sty", t["dir"], t["align"]
    )
    st.session_state.sel_style = template_style

user_idea = st.text_area(
    t["idea_label"],
    height=125,
    placeholder=t["idea_placeholder"],
    key="idea_input",
)

if st.button(t["generate_btn"], type="primary", use_container_width=True):
    if not user_idea.strip():
        st.warning(t["empty_idea_warn"])
    else:
        with st.spinner(t["generating_msg"]):
            try:
                sys_prompt = build_initial_system_prompt(
                    category, tone, level, template_style, t["out_lang"]
                )
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=user_idea.strip(),
                    config=types.GenerateContentConfig(
                        system_instruction=sys_prompt,
                    ),
                )
                generated = (response.text or "").strip()
                st.session_state.active_prompt = generated
                st.session_state.active_meta = {
                    "idea": user_idea.strip(),
                    "category": category,
                    "tone": tone,
                    "level": level,
                    "template_style": template_style,
                }
                st.session_state.history.insert(
                    0,
                    {
                        "idea": user_idea.strip(),
                        "category": category,
                        "tone": tone,
                        "level": level,
                        "template_style": template_style,
                        "prompt": generated,
                    },
                )
            except Exception as e:
                st.error(f"{t['api_err']}{e}")

st.markdown("</div>", unsafe_allow_html=True)

# بخش دوم: نمایش پرامپت فعال + دکمه کپی + ویرایش تعاملی
if st.session_state.active_prompt:
    st.markdown(f'<div class="section-box"><h3>{t["sec2_title"]}</h3>', unsafe_allow_html=True)

    st.code(st.session_state.active_prompt, language="markdown")
    copy_button(
        st.session_state.active_prompt,
        t["copy_btn"],
        t["copied_msg"],
        key_suffix="active_prompt",
    )

    st.markdown(f"<h4>{t['edit_title']}</h4>", unsafe_allow_html=True)
    edit_instruction = st.text_area(
        t["edit_label"],
        height=95,
        placeholder=t["edit_placeholder"],
        key="edit_instruction_input",
    )

    col_e1, col_e2 = st.columns([3, 1])
    with col_e1:
        apply_edit = st.button(t["apply_edit_btn"], type="primary", use_container_width=True)
    with col_e2:
        clear_active = st.button(t["clear_btn"], use_container_width=True)

    if clear_active:
        st.session_state.active_prompt = ""
        st.session_state.active_meta = {}
        st.rerun()

    if apply_edit:
        if not edit_instruction.strip():
            st.warning(t["empty_edit_warn"])
        else:
            with st.spinner(t["refining_msg"]):
                try:
                    combined_input = (
                        f"Current Prompt:\n\"\"\"\n{st.session_state.active_prompt}\n\"\"\"\n\n"
                        f"Modification Request:\n{edit_instruction.strip()}"
                    )
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=combined_input,
                        config=types.GenerateContentConfig(
                            system_instruction=build_refine_system_prompt(t["out_lang"]),
                        ),
                    )
                    updated_prompt = (response.text or "").strip()
                    st.session_state.active_prompt = updated_prompt
                    st.session_state.history.insert(
                        0,
                        {
                            "idea": edit_instruction.strip(),
                            "category": st.session_state.active_meta.get("category", category),
                            "tone": st.session_state.active_meta.get("tone", tone),
                            "level": st.session_state.active_meta.get("level", level),
                            "template_style": st.session_state.active_meta.get(
                                "template_style", template_style
                            ),
                            "prompt": updated_prompt,
                        },
                    )
                    st.rerun()
                except Exception as e:
                    st.error(f"{t['api_err']}{e}")

    st.markdown("</div>", unsafe_allow_html=True)

# بخش میانبرهای هوش مصنوعی با بج/آیکون اختصاصی در پایین صفحه
st.markdown(f'<div class="section-box"><h4>{t["ai_jump_title"]}</h4>', unsafe_allow_html=True)
chips_html = "".join(
    [
        f'<a class="ai-chip-btn" href="{url}" target="_blank" rel="noopener noreferrer">{AI_BADGES_SVG.get(name, "")}<span>{name}</span></a>'
        for name, url in AI_TOOLS
    ]
)
st.markdown(f'<div class="ai-links-wrap">{chips_html}</div></div>', unsafe_allow_html=True)

# امضای پایین صفحه
st.markdown(
    f'<div class="footer-sign">{t["footer_credit"]}</div>',
    unsafe_allow_html=True,
)
