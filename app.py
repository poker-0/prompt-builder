import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types

st.set_page_config(
    page_title="ابزار پرامپت‌ساز هوشمند | Smart Prompt Builder",
    page_icon="✨",
    layout="wide",
)

# دیکشنری متن‌های دوزبانه (فارسی / انگلیسی)
UI_TEXT = {
    "fa": {
        "dir": "rtl",
        "align": "right",
        "lang_label": "زبان رابط کاربری",
        "title": "✨ ابزار پرامپت‌ساز هوشمند",
        "subtitle": "ایده ساده‌ات را بنویس، قالب و لحن را انتخاب کن، پرامپت بساز و در همان صفحه ویرایش و تکمیلش کن.",
        "sec1_title": "۱. تنظیمات و ساخت پرامپت اولیه",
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
        "idea_label": "ایده یا درخواست ساده خود را بنویس:",
        "idea_placeholder": "مثلاً: یک توضیح ساده و ملموس برای مفهوم متغیر در پایتون بنویس یا یک سناریوی کوتاه برای معرفی محصول...",
        "generate_btn": "✨ ساخت پرامپت حرفه‌ای",
        "empty_idea_warn": "لطفاً ابتدا یک ایده یا درخواست داخل کادر بنویس.",
        "generating_msg": "در حال مهندسی پرامپت...",
        "sec2_title": "۲. پرامپت آماده، کپی و ویرایش تعاملی",
        "copy_btn": "📋 کپی متن پرامپت",
        "copied_msg": "کپی شد!",
        "edit_title": "💬 درخواست ویرایش، خلاصه‌سازی، افزایش جزئیات یا تغییر بخش‌ها",
        "edit_label": "چه تغییری روی پرامپت بالا اعمال شود؟",
        "edit_placeholder": "مثلاً: این بخش را کوتاه‌تر کن، یک شرط درباره خروجی جدول اضافه کن، لحنش را ساده‌تر کن یا بند سوم را تغییر بده...",
        "apply_edit_btn": "🛠️ اعمال تغییر روی پرامپت",
        "clear_btn": "پاک کردن خروجی",
        "empty_edit_warn": "لطفاً بنویس چه تغییری روی پرامپت اعمال شود.",
        "refining_msg": "در حال اعمال ویرایش روی پرامپت...",
        "ai_jump_title": "🚀 پرش سریع به هوش مصنوعی‌ها (ابتدا پرامپت را کپی کن، سپس ابزار مورد نظر را باز کن):",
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
        "lang_label": "Interface Language",
        "title": "✨ Smart Prompt Builder Tool",
        "subtitle": "Write a simple idea, choose structure and tone, generate a prompt, and refine it interactively right here.",
        "sec1_title": "1. Settings & Initial Prompt Generation",
        "category_label": "Domain / Use Case",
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
        "idea_label": "Write your simple idea or request:",
        "idea_placeholder": "e.g., Explain Python variables simply or draft a short product launch script...",
        "generate_btn": "✨ Generate Pro Prompt",
        "empty_idea_warn": "Please write an idea or request first.",
        "generating_msg": "Engineering your prompt...",
        "sec2_title": "2. Ready Prompt, Copy & Interactive Refinement",
        "copy_btn": "📋 Copy Prompt",
        "copied_msg": "Copied!",
        "edit_title": "💬 Request Edits, Summarization, Expansion, or Section Changes",
        "edit_label": "What changes should be applied to the prompt above?",
        "edit_placeholder": "e.g., Make it shorter, add a markdown table requirement, simplify the tone, or rewrite the third section...",
        "apply_edit_btn": "🛠️ Apply Changes to Prompt",
        "clear_btn": "Clear Output",
        "empty_edit_warn": "Please describe the changes you want to apply.",
        "refining_msg": "Applying edits to your prompt...",
        "ai_jump_title": "🚀 Quick Launch to AI Tools (Copy the prompt first, then open your chosen AI tool):",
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

AI_TOOLS = [
    ("ChatGPT", "https://chatgpt.com/"),
    ("Claude", "https://claude.ai/"),
    ("Gemini", "https://gemini.google.com/"),
    ("Copilot", "https://copilot.microsoft.com/"),
    ("Grok", "https://grok.com/"),
    ("NotebookLM", "https://notebooklm.google.com/"),
]

# انتخاب زبان در بالای صفحه
top_left, top_right = st.columns([3, 1])
with top_right:
    lang_choice = st.radio(
        "Language / زبان",
        options=["fa", "en"],
        format_func=lambda x: "فارسی" if x == "fa" else "English",
        horizontal=True,
        label_visibility="collapsed",
    )

t = UI_TEXT[lang_choice]
is_rtl = t["dir"] == "rtl"

# استایل راست‌چین/چپ‌چین، تایپوگرافی تمیز، دکمه‌های خوش‌فرم و بستر آماده پس‌زمینه
# اگر خواستید عکس پس‌زمینه بگذارید، مقدار BACKGROUND_IMAGE_URL را به آدرس تصویر تغییر دهید.
BACKGROUND_IMAGE_URL = ""  # مثلاً: "https://example.com/bg.jpg"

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
        max-width: 1050px;
        padding-top: 1.5rem;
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

    /* بلوک‌های کد و پرامپت همیشه خوانا و راست‌چین/چپ‌چین متناسب با زبان */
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
        margin-bottom: 20px;
        box-shadow: 0 12px 28px rgba(15, 23, 42, 0.14);
        border: 1px solid rgba(255, 255, 255, 0.12);
    }}
    .hero-banner h1 {{
        color: #ffffff !important;
        margin: 0 0 8px 0;
        font-size: 1.75rem;
        font-weight: 700;
        text-align: {t["align"]} !important;
    }}
    .hero-banner p {{
        color: #e2e8f0 !important;
        margin: 0;
        font-size: 1rem;
        line-height: 1.7;
        text-align: {t["align"]} !important;
    }}

    .section-box {{
        background: rgba(255, 255, 255, 0.94);
        border: 1px solid #cbd5e1;
        border-radius: 16px;
        padding: 20px 22px;
        margin-bottom: 18px;
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.05);
    }}

    div.stButton > button[kind="primary"] {{
        background: linear-gradient(90deg, #2563eb 0%, #4f46e5 100%);
        color: #ffffff;
        border: none;
        border-radius: 12px;
        padding: 0.7rem 1.3rem;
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
        margin-top: 10px;
        direction: {t["dir"]};
    }}
    .ai-chip-btn {{
        display: inline-block;
        padding: 9px 15px;
        border-radius: 11px;
        background: #0f172a;
        color: #ffffff !important;
        text-decoration: none !important;
        font-size: 0.92rem;
        font-weight: 600;
        border: 1px solid #1e293b;
        transition: transform 0.15s ease, background-color 0.15s ease;
    }}
    .ai-chip-btn:hover {{
        background: #2563eb;
        border-color: #2563eb;
        transform: translateY(-1px);
    }}

    .footer-sign {{
        margin-top: 28px;
        padding: 14px 18px;
        text-align: center;
        color: #475569;
        font-size: 0.92rem;
        font-weight: 600;
        background: rgba(255, 255, 255, 0.78);
        border: 1px solid #e2e8f0;
        border-radius: 14px;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# هدر اصلی
st.markdown(
    f"""
    <div class="hero-banner">
        <h1>{t["title"]}</h1>
        <p>{t["subtitle"]}</p>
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

# حافظه نشست
if "history" not in st.session_state:
    st.session_state.history = []
if "active_prompt" not in st.session_state:
    st.session_state.active_prompt = ""
if "active_meta" not in st.session_state:
    st.session_state.active_meta = {}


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

# بخش اول: تنظیمات و ساخت پرامپت
st.markdown(f'<div class="section-box"><h3>{t["sec1_title"]}</h3>', unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
with c1:
    category = st.selectbox(t["category_label"], t["categories"], key="cat_select")
with c2:
    tone = st.selectbox(t["tone_label"], t["tones"], key="tone_select")
with c3:
    level = st.selectbox(t["level_label"], t["levels"], key="level_select")
with c4:
    template_style = st.selectbox(t["style_label"], t["styles"], key="style_select")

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

# بخش دکمه‌های پرش سریع به هوش مصنوعی‌ها در پایین صفحه
st.markdown(f'<div class="section-box"><h4>{t["ai_jump_title"]}</h4>', unsafe_allow_html=True)
chips_html = "".join(
    [
        f'<a class="ai-chip-btn" href="{url}" target="_blank" rel="noopener noreferrer">{name} ↗</a>'
        for name, url in AI_TOOLS
    ]
)
st.markdown(f'<div class="ai-links-wrap">{chips_html}</div></div>', unsafe_allow_html=True)

# امضای پایین صفحه
st.markdown(
    f'<div class="footer-sign">{t["footer_credit"]}</div>',
    unsafe_allow_html=True,
)
