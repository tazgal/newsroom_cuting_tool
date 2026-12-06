import streamlit as st
from google import genai

# Διάβαση κλειδιού από το st.secrets
GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]

st.set_page_config(page_title="Gemini Generator", layout="centered")
st.title("🤖 Γεννήτρια Κειμένου Gemini")

# Αρχικοποίηση πελάτη (πρέπει να περάσετε ρητά το api_key)
client = genai.Client(api_key=GEMINI_API_KEY)

user_input = st.text_area("Εισάγετε το κείμενο ή την ερώτησή σας:", height=150)

if st.button("🟢 Κλήση Gemini", use_container_width=True):
    if not user_input.strip():
        st.warning("Εισάγετε πρώτα κείμενο.")
    else:
        with st.spinner("Το Gemini σκέφτεται..."):
            try:
                # Χρήση του μοντέλου gemini-3.5-flash (πλήρως δωρεάν)
                response = client.models.generate_content(
                    model="gemini-3.5-flash",
                    contents=user_input
                )
                st.success("Απάντηση Gemini:")
                st.write(response.text)
            except Exception as e:
                st.error(f"Σφάλμα κλήσης: {e}")
