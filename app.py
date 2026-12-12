import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(
    page_title="پرامپت‌ساز هوشمند v2",
    page_icon="✨",
    layout="centered",
)

st.title("✨ دستیار پرامپت‌ساز هوشمند")
st.caption("ایده ساده‌ات را بده، نوع کار و لحن را مشخص کن تا یک پرامپت دقیق و ساختاریافته تحویل بگیری.")

# خواندن امن کلید API از تنظیمات Secrets فضای ابری
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    st.error("کلید GEMINI_API_KEY در تنظیمات Secrets پیدا نشد. لطفاً آن را در بخش Secrets محیط ابری تنظیم کنید.")
    st.stop()

client = genai.Client(api_key=api_key)

# آماده‌سازی حافظه موقت برای نگهداری تاریخچه پرامپت‌ها در این نشست
if "history" not in st.session_state:
    st.session_state.history = []

# پنل تنظیمات پرامپت
col1, col2, col3 = st.columns(3)

with col1:
    category = st.selectbox(
        "نوع کاربری / حوزه:",
        [
            "عمومی و همه‌منظوره",
            "برنامه‌نویسی و فنی",
            "آموزش و تدریس",
            "تولید محتوا و بازاریابی",
            "تحلیل و بررسی",
        ],
    )

with col2:
    tone = st.selectbox(
        "لحن خروجی:",
        [
            "حرفه‌ای و دقیق",
            "ساده و روان (ملموس)",
            "آموزشی و گام‌به‌گام",
            "خلاقانه و جذاب",
        ],
    )

with col3:
    level = st.selectbox(
        "سطح جزئیات و تخصص:",
        [
            "مبتدی",
            "متوسط",
            "پیشرفته",
        ],
    )

system_prompt = f"""
تو یک مهندس پرامپت (Prompt Engineer) فوق حرفه‌ای هستی.
وظیفه تو این است که درخواست ساده و کوتاه کاربر را بگیری و آن را به یک پرامپت جامع، دقیق، شفاف و قابل اجرا تبدیل کنی.

تنظیمات انتخاب‌شده توسط کاربر:
- حوزه کاربری: {category}
- لحن مطلوب پرامپت: {tone}
- سطح تخصصی: {level}

پرامپت نهایی باید حتماً بخش‌های زیر را به شکلی منظم و کاربردی داشته باشد:
1. نقش (Role): هوش مصنوعی در چه جایگاه و تخصصی پاسخ دهد.
2. زمینه و هدف (Context & Goal): پس‌زمینه موضوع و هدف نهایی چیست.
3. وظیفه (Task): دقیقاً چه مراحلی یا خروجی‌هایی باید انجام شود.
4. محدودیت‌ها، لحن و فرمت خروجی (Constraints, Tone & Format): لحن ({tone})، سطح ({level})، ساختار پاسخ و نکات کلیدی.

فقط و فقط پرامپت نهاییِ آماده کپی را به زبان فارسی (مگر اینکه کاربر صراحتاً زبان دیگری خواسته باشد) تحویل بده و از نوشتن مقدمه یا توضیح اضافه خارج از خودِ پرامپت خودداری کن.
"""

user_idea = st.text_area(
    "ایده یا درخواست ساده‌ات را بنویس:",
    height=130,
    placeholder="مثلاً: یک توضیح ساده برای مفهوم متغیر در پایتون بنویس یا یک سناریوی کوتاه برای معرفی محصول...",
)

generate_clicked = st.button("✨ ساخت پرامپت حرفه‌ای", type="primary", use_container_width=True)

if generate_clicked:
    if not user_idea.strip():
        st.warning("لطفاً ابتدا یک ایده یا درخواست داخل کادر بنویس.")
    else:
        with st.spinner("در حال مهندسی پرامپت..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=user_idea.strip(),
                    config=types.GenerateContentConfig(
                        system_instruction=system_prompt,
                    ),
                )
                result_text = response.text or ""

                st.subheader("📌 پرامپت مهندسی‌شده:")
                st.code(result_text, language="markdown")

                # ذخیره در تاریخچه همین نشست
                st.session_state.history.insert(
                    0,
                    {
                        "idea": user_idea.strip(),
                        "category": category,
                        "tone": tone,
                        "level": level,
                        "prompt": result_text,
                    },
                )
            except Exception as e:
                st.error(f"خطایی هنگام ارتباط با مدل رخ داد: {e}")

# نمایش تاریخچه پرامپت‌های ساخته شده در این نشست
if st.session_state.history:
    st.divider()
    st.subheader("🕒 تاریخچه پرامپت‌های این نشست")

    if st.button("پاک کردن تاریخچه"):
        st.session_state.history = []
        st.rerun()

    for idx, item in enumerate(st.session_state.history, start=1):
        with st.expander(f"{idx}. {item['idea'][:45]}... ({item['category']} | {item['tone']})"):
            st.caption(f"سطح: {item['level']}")
            st.code(item["prompt"], language="markdown")
