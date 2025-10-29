import streamlit as st
from PIL import Image
from textblob import TextBlob

# ===========================
# PAGE CONFIG
# ===========================
try:
    im = Image.open('image/favicon.ico')
except FileNotFoundError:
    im = None  # Fallback in case favicon is missing

st.set_page_config(
    page_title='Sentiment Analyzer App',
    page_icon=im,
    layout='centered',
    initial_sidebar_state='auto'
)

# ===========================
# HIDE FOOTER
# ===========================
hide_streamlit_style = '''
<style>
footer {visibility: hidden;}
</style>
'''
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# ===========================
# HEADER
# ===========================
col1, col2 = st.columns(2)
with col1:
    try:
        st.image('image/logo.png', width=300)
    except FileNotFoundError:
        st.write("📘 Sentiment Analyzer")

with col2:
    st.write("")

st.title("Sentiment Analyzer App")
st.write("This app analyzes the **sentiment of user text** as Somewhat Positive, Positive, Very Positive, Somewhat Negative, Negative, Very Negative, or Neutral!")
st.write('---')

# ===========================
# EXAMPLE
# ===========================
st.subheader("Example:")
st.write("""For the given review like **"The product was excellent and works better than the earlier one and boy was it cheaper!"**  
the predicted sentiment can be **Somewhat Positive, Positive, Very Positive, Somewhat Negative, Negative, Very Negative, or Neutral.**""")
st.write('---')

# ===========================
# INPUT FORM
# ===========================
st.subheader("Time to Analyze the Text")
with st.form(key='nlpForm'):
    raw_text = st.text_area("Enter Text Here")
    submit_button = st.form_submit_button(label='Analyze')

# ===========================
# OUTPUT
# ===========================
if submit_button:
    if raw_text.strip() == "":
        st.warning("⚠️ Please enter some text to analyze.")
    else:
        blob = TextBlob(raw_text)
        polarity = blob.sentiment.polarity

        st.subheader("Result")
        st.write(f"**Polarity Score:** `{polarity:.2f}`")

        # ===========================
        # SENTIMENT CATEGORIES
        # ===========================
        if polarity >= 0.8:
            st.success("**Sentiment :: Very Positive 😍**")
        elif 0.3 <= polarity < 0.8:
            st.success("**Sentiment :: Positive 😊**")
        elif 0.1 <= polarity < 0.3:
            st.success("**Sentiment :: Somewhat Positive 😀**")
        elif -0.1 < polarity < 0.1:
            st.warning("**Sentiment :: Neutral 😐**")
        elif -0.3 <= polarity <= -0.1:
            st.error("**Sentiment :: Somewhat Negative 😤**")
        elif -0.8 <= polarity < -0.3:
            st.error("**Sentiment :: Negative 😠**")
        elif polarity < -0.8:
            st.error("**Sentiment :: Very Negative 😡**")

        st.write("---")
        st.write(f"**Subjectivity Score:** `{blob.sentiment.subjectivity:.2f}`")

