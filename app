import streamlit as st
from openai import OpenAI

# Διαβάστε τα κλειδιά από το st.secrets
DEEPSEEK_API_KEY = st.secrets["DEEPSEEK_API_KEY"]
OPENAI_API_KEY = st.secrets["OPENAI_API_KEY"]

# ... οι υπόλοιπες λειτουργίες παραμένουν αμετάβλητες ...

# --- 1. Ρύθμιση κλειδιών API ---
# Συνιστάται η χρήση μεταβλητών περιβάλλοντος ή st.secrets, εδώ για ευκολία δοκιμής
# Παρακαλώ αντικαταστήστε με το δικό σας Key
DEEPSEEK_API_KEY = "sk-xxxxxxxxxxxxxxxx" 
OPENAI_API_KEY = "sk-xxxxxxxxxxxxxxxx"

# --- 2. Πεδίο εισαγωγής κειμένου ---
user_input = st.text_area("Εισάγετε το κείμενο ή την ερώτησή σας:", height=150, placeholder="π.χ.: Βοηθήστε με να γράψω μια εισαγωγή...")

# --- 3. Λογική κουμπιών ---
col1, col2 = st.columns(2)

with col1:
    if st.button("🔵 Κλήση DeepSeek", use_container_width=True):
        if not user_input.strip():
            st.warning("Εισάγετε πρώτα κείμενο.")
        else:
            with st.spinner("Το DeepSeek σκέφτεται..."):
                try:
                    # Το DeepSeek είναι πλήρως συμβατό με το SDK της OpenAI, αλλάζει μόνο το base_url
                    client = OpenAI(
                        api_key=DEEPSEEK_API_KEY,
                        base_url="https://api.deepseek.com"
                    )
                    response = client.chat.completions.create(
                        model="deepseek-chat", # Ή deepseek-reasoner
                        messages=[{"role": "user", "content": user_input}],
                        stream=False
                    )
                    st.success("Απάντηση DeepSeek:")
                    st.write(response.choices[0].message.content)
                except Exception as e:
                    st.error(f"Σφάλμα κλήσης DeepSeek: {e}")

with col2:
    if st.button("🟢 Κλήση ChatGPT", use_container_width=True):
        if not user_input.strip():
            st.warning("Εισάγετε πρώτα κείμενο.")
        else:
            with st.spinner("Το ChatGPT σκέφτεται..."):
                try:
                    # Χρήση του επίσημου endpoint της OpenAI
                    client = OpenAI(api_key=OPENAI_API_KEY)
                    response = client.chat.completions.create(
                        model="gpt-4o-mini", # Μοντέλο με καλή σχέση κόστους-απόδοσης
                        messages=[{"role": "user", "content": user_input}],
                        stream=False
                    )
                    st.success("Απάντηση ChatGPT:")
                    st.write(response.choices[0].message.content)
                except Exception as e:
                    st.error(f"Σφάλμα κλήσης ChatGPT: {e}")
