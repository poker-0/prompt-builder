import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="پرامپت‌ساز هوشمند", page_icon="✨", layout="centered")

st.title("✨ دستیار پرامپت‌ساز هوشمند")
st.write("ایده یا درخواست ساده‌ات را بنویس تا تبدیل به یک پرامپت ساختاریافته و حرفه‌ای شود.")

# خواندن امن کلید از تنظیمات Secrets محیط ابری
api_key = st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=api_key)

system_prompt = """
تو یک مهندس پرامپت (Prompt Engineer) فوق حرفه‌ای هستی.
وظیفه تو این است که درخواست ساده و کوتاه کاربر را بگیری و آن را به یک پرامپت جامع، دقیق و حرفه‌ای تبدیل کنی.
پرامپت نهایی باید شامل این بخش‌ها باشد:
1. نقش (Role): هوش مصنوعی در چه جایگاهی پاسخ دهد.
2. زمینه (Context): هدف و پس‌زمینه موضوع چیست.
3. وظیفه (Task): دقیقاً چه کاری باید انجام شود.
4. محدودیت‌ها و فرمت (Constraints & Format): لحن، ساختار و نکاتی که باید رعایت شود.
فقط و فقط پرامپت نهایی و آماده کپی را به زبان فارسی (مگر اینکه کاربر زبان دیگری بخواهد) خروجی بده.
"""

user_idea = st.text_area(
    "درخواست یا ایده ساده خود را وارد کنید:",
    height=120,
    placeholder="مثلاً: یک برنامه تمرینی خانگی برای تقویت کمر بنویس...",
)

if st.button("ساخت پرامپت حرفه‌ای", type="primary"):
    if not user_idea.strip():
        st.warning("لطفاً ابتدا یک ایده یا درخواست بنویس.")
    else:
        with st.spinner("در حال مهندسی پرامپت..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=user_idea,
                    config=types.GenerateContentConfig(
                        system_instruction=system_prompt,
                    ),
                )
                st.subheader("پرامپت مهندسی‌شده:")
                st.code(response.text, language="markdown")
            except Exception as e:
                st.error(f"خطایی رخ داد: {e}")
