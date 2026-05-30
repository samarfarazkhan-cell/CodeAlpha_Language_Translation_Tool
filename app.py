import streamlit as st
from deep_translator import GoogleTranslator

# Page Title
st.title("🌍 Language Translation Tool")
st.write("Translate text instantly between multiple languages.")

# User Input
text = st.text_area("Enter Text")

# Supported Languages
languages = {
    "English": "en",
    "Hindi": "hi",
    "Urdu": "ur",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Arabic": "ar",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Russian": "ru"
}

# Language Selection
source_lang = st.selectbox(
    "Source Language",
    list(languages.keys())
)

target_lang = st.selectbox(
    "Target Language",
    list(languages.keys())
)

# Translate Button
if st.button("Translate"):
    if text.strip():
        try:
            translated = GoogleTranslator(
                source=languages[source_lang],
                target=languages[target_lang]
            ).translate(text)

            st.success("Translation Complete!")

            st.subheader("Translated Text")
            st.text_area(
                "Result",
                translated,
                height=100
            )

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter some text.")