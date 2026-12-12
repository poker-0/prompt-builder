import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types

st.set_page_config(
    page_title="استودیو پرامپت‌ساز هوشمند",
    page_icon="✨",
    layout="wide",
)

# استایل اختصاصی برای ظاهر مدرن، پس‌زمینه لطیف و دکمه‌های خوش‌فرم
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #f5f7fb 0%, #eef2ff 50%, #f8fafc 100%);
    }
    .main-header {
        background: linear-gradient(120deg, #1e293b 0%, #334155 100%);
        color: #ffffff;
        padding: 22px 26px;
        border-radius: 16px;
        margin-bottom: 20px;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
    }
    .main-header h1 {
        color: #ffffff !important;
        margin: 0 0 6px 0;
        font-size: 1.7rem;
    }
    .main-header p {
        color: #cbd5e1;
        margin: 0;
        font-size: 0.98rem;
    }
    .card-box {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 18px;
        margin-bottom: 16px;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04);
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #4f46e5 0%, #2563eb 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.65rem 1.2rem;
        font-weight: 600;
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    div.stButton > button[kind="primary"]:hover {
        transform: translateY(-1px);
        box-shadow: 0 6px 16px rgba(37, 99, 235, 0.25);
    }
    div.stButton > button[kind="secondary"] {
        border-radius: 10px;
        border: 1px solid #cbd5e1;
        background-color: #ffffff;
        transition: background-color 0.15s ease;
    }
    div.stButton > button[kind="secondary"]:hover {
        background-color: #f1f5f9;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# هدر زیبا
st.markdown(
    """
    <div class="main-header">
        <h1>✨ استودیو پرامپت‌ساز هوشمند</h1>
        <p>ایده ساده را بده، قالب و لحن را انتخاب کن، پرامپت بساز و در همان صفحه آن را دقیق‌تر و ویرایش کن.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# خواندن امن کلید API از تنظیمات Secrets فضای ابری
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    st.error("کلید GEMINI_API_KEY در تنظیمات Secrets پیدا نشد. لطفاً آن را در بخش Secrets محیط ابری تنظیم کنید.")
    st.stop()

client = genai.Client(api_key=api_key)

# آماده‌سازی حافظه نشست (Session State)
if "history" not in st.session_state:
    st.session_state.history = []
if "active_prompt" not in st.session_state:
    st.session_state.active_prompt = ""
if "active_meta" not in st.session_state:
    st.session_state.active_meta = {}


def copy_button(text_to_copy: str, button_label: str = "📋 کپی متن پرامپت", key_suffix: str = "main"):
    """دکمه کپی با جاوااسکریپت برای کپی سریع در کلیپ‌بورد."""
    safe_text = (
        text_to_copy.replace("\\", "\\\\")
        .replace("`", "\\`")
        .replace("$", "\\$")
    )
    html_code = f"""
    <div style="display:flex; align-items:center; gap:8px; margin: 6px 0 12px 0;">
        <button id="copy-btn-{key_suffix}" onclick="copyPrompt_{key_suffix}()" style="
            background-color: #0f172a;
            color: #ffffff;
            border: none;
            border-radius: 9px;
            padding: 8px 14px;
            font-size: 14px;
            cursor: pointer;
            font-family: inherit;
        ">{button_label}</button>
        <span id="copy-status-{key_suffix}" style="font-size: 13px; color: #16a34a; font-weight: 600;"></span>
    </div>
    <script>
    function copyPrompt_{key_suffix}() {{
        const text = `{safe_text}`;
        navigator.clipboard.writeText(text).then(function() {{
            document.getElementById("copy-status-{key_suffix}").innerText = "کپی شد!";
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
            document.getElementById("copy-status-{key_suffix}").innerText = "کپی شد!";
            setTimeout(function() {{
                document.getElementById("copy-status-{key_suffix}").innerText = "";
            }}, 2000);
        }});
    }}
    </script>
    """
    components.html(html_code, height=48)


def build_initial_system_prompt(category: str, tone: str, level: str, template_style: str) -> str:
    return f"""
تو یک مهندس پرامپت (Prompt Engineer) فوق حرفه‌ای هستی.
وظیفه تو این است که درخواست ساده و کوتاه کاربر را بگیری و آن را به یک پرامپت جامع، دقیق، شفاف و قابل اجرا تبدیل کنی.

تنظیمات انتخاب‌شده توسط کاربر:
- حوزه کاربری: {category}
- لحن مطلوب پرامپت: {tone}
- سطح تخصصی: {level}
- قالب ساختاری پرامپت: {template_style}

پرامپت نهایی باید متناسب با قالب «{template_style}» ساختارمند باشد و در صورت تناسب، شامل این بخش‌ها باشد:
1. نقش (Role): هوش مصنوعی در چه جایگاه و تخصصی پاسخ دهد.
2. زمینه و هدف (Context & Goal): پس‌زمینه موضوع و هدف نهایی چیست.
3. وظیفه (Task): دقیقاً چه مراحلی یا خروجی‌هایی باید انجام شود.
4. محدودیت‌ها، لحن و فرمت خروجی (Constraints, Tone & Format): لحن ({tone})، سطح ({level})، ساختار پاسخ و نکات کلیدی.

فقط و فقط پرامپت نهاییِ آماده کپی را به زبان فارسی (مگر اینکه کاربر صراحتاً زبان دیگری خواسته باشد) تحویل بده و از نوشتن مقدمه یا توضیح اضافه خارج از خودِ پرامپت خودداری کن.
"""


def build_refine_system_prompt() -> str:
    return """
تو یک مهندس پرامپت (Prompt Engineer) فوق حرفه‌ای و دستیار ویرایش پرامپت هستی.
کاربر یک «پرامپت فعلی» را به تو می‌دهد و یک «درخواست ویرایش یا تغییر» مطرح می‌کند (مثلاً خلاصه‌تر کردن، طولانی‌تر یا جزئی‌تر کردن، اضافه یا کم کردن ویژگی‌ها، تغییر لحن یا اصلاح یک بخش خاص).

وظیفه تو این است که پرامپت قبلی را دقیقاً بر اساس درخواست ویرایش کاربر به‌روزرسانی و بازنویسی کنی تا یک پرامپت یکپارچه، منسجم و آماده کپی تحویل بدهی.
فقط و فقط پرامپت اصلاح‌شده و نهایی را خروجی بده و از نوشتن توضیح اضافه یا مقدمه خارج از خودِ پرامپت خودداری کن.
"""


# نوار کناری برای تاریخچه پرامپت‌ها
with st.sidebar:
    st.header("🕒 تاریخچه این نشست")
    if st.session_state.history:
        if st.button("🗑️ پاک کردن تاریخچه", use_container_width=True):
            st.session_state.history = []
            st.rerun()

        for idx, item in enumerate(st.session_state.history, start=1):
            with st.expander(f"{idx}. {item['idea'][:32]}..."):
                st.caption(f"{item['category']} | {item['tone']} | {item['level']}")
                st.code(item["prompt"], language="markdown")
                if st.button("بارگذاری برای ویرایش", key=f"load_{idx}", use_container_width=True):
                    st.session_state.active_prompt = item["prompt"]
                    st.session_state.active_meta = {
                        "idea": item["idea"],
                        "category": item["category"],
                        "tone": item["tone"],
                        "level": item["level"],
                        "template_style": item.get("template_style", "ساختار ۴بخشی استاندارد"),
                    }
                    st.rerun()
    else:
        st.info("هنوز پرامپتی در این نشست ساخته نشده است.")

# بخش اول: تنظیمات و ساخت پرامپت اولیه
st.markdown('<div class="card-box">', unsafe_allow_html=True)
st.subheader("۱. تنظیمات و ساخت پرامپت اولیه")

c1, c2, c3, c4 = st.columns(4)
with c1:
    category = st.selectbox(
        "حوزه کاربری:",
        [
            "عمومی و همه‌منظوره",
            "برنامه‌نویسی و فنی",
            "آموزش و تدریس",
            "تولید محتوا و بازاریابی",
            "تحلیل و بررسی",
        ],
    )
with c2:
    tone = st.selectbox(
        "لحن خروجی:",
        [
            "حرفه‌ای و دقیق",
            "ساده و روان (ملموس)",
            "آموزشی و گام‌به‌گام",
            "خلاقانه و جذاب",
        ],
    )
with c3:
    level = st.selectbox(
        "سطح تخصص:",
        ["مبتدی", "متوسط", "پیشرفته"],
    )
with c4:
    template_style = st.selectbox(
        "قالب پرامپت:",
        [
            "ساختار ۴بخشی استاندارد",
            "کوتاه و چکیده",
            "عمیق و جزئیات‌محور",
            "مرحله‌به‌مرحله اجرایی",
        ],
    )

user_idea = st.text_area(
    "ایده یا درخواست ساده‌ات را بنویس:",
    height=120,
    placeholder="مثلاً: یک توضیح ساده برای مفهوم متغیر در پایتون بنویس یا یک سناریوی کوتاه برای معرفی محصول...",
)

if st.button("✨ ساخت پرامپت حرفه‌ای", type="primary", use_container_width=True):
    if not user_idea.strip():
        st.warning("لطفاً ابتدا یک ایده یا درخواست داخل کادر بنویس.")
    else:
        with st.spinner("در حال مهندسی پرامپت..."):
            try:
                sys_prompt = build_initial_system_prompt(category, tone, level, template_style)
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
                st.error(f"خطایی هنگام ارتباط با مدل رخ داد: {e}")
st.markdown("</div>", unsafe_allow_html=True)

# بخش دوم: نمایش پرامپت آماده + دکمه کپی + کادر ویرایش و گفت‌وگوی اصلاحی
if st.session_state.active_prompt:
    st.markdown('<div class="card-box">', unsafe_allow_html=True)
    st.subheader("۲. پرامپت آماده و ویرایش تعاملی")

    if st.session_state.active_meta:
        meta = st.session_state.active_meta
        st.caption(
            f"ایده: {meta.get('idea', '')}  |  حوزه: {meta.get('category', '')}  |  "
            f"لحن: {meta.get('tone', '')}  |  قالب: {meta.get('template_style', '')}"
        )

    st.code(st.session_state.active_prompt, language="markdown")
    copy_button(st.session_state.active_prompt, "📋 کپی پرامپت", key_suffix="active")

    st.markdown("#### 💬 درخواست تغییر، خلاصه‌سازی یا افزودن ویژگی به این پرامپت")
    edit_instruction = st.text_area(
        "چه تغییری روی پرامپت بالا اعمال شود؟",
        height=90,
        placeholder="مثلاً: این بخش را کوتاه‌تر و خلاصه‌تر کن، یک شرط درباره خروجی جدول اضافه کن، یا لحن را ساده‌تر و ملموس‌تر کن...",
        key="edit_instruction_input",
    )

    col_e1, col_e2 = st.columns([3, 1])
    with col_e1:
        apply_edit = st.button("🛠️ اعمال تغییر روی پرامپت", type="primary", use_container_width=True)
    with col_e2:
        clear_active = st.button("پاک کردن نمایش", use_container_width=True)

    if clear_active:
        st.session_state.active_prompt = ""
        st.session_state.active_meta = {}
        st.rerun()

    if apply_edit:
        if not edit_instruction.strip():
            st.warning("لطفاً بنویس چه تغییری روی پرامپت اعمال شود.")
        else:
            with st.spinner("در حال اعمال ویرایش روی پرامپت..."):
                try:
                    combined_input = (
                        f"پرامپت فعلی:\n\"\"\"\n{st.session_state.active_prompt}\n\"\"\"\n\n"
                        f"درخواست ویرایش کاربر:\n{edit_instruction.strip()}"
                    )
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=combined_input,
                        config=types.GenerateContentConfig(
                            system_instruction=build_refine_system_prompt(),
                        ),
                    )
                    updated_prompt = (response.text or "").strip()
                    st.session_state.active_prompt = updated_prompt
                    st.session_state.history.insert(
                        0,
                        {
                            "idea": f"[ویرایش] {edit_instruction.strip()}",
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
                    st.error(f"خطایی هنگام ویرایش پرامپت رخ داد: {e}")

    st.markdown("</div>", unsafe_allow_html=True)
