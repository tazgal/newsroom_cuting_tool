import streamlit as st
from google import genai

GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]

st.set_page_config(page_title="Gemini Generator", layout="centered")
st.title("🤖 Γεννήτρια Κειμένου Gemini")

client = genai.Client(api_key=GEMINI_API_KEY)

# Το σταθερό prompt που καλείται αυτόματα με το κουμπί
SYSTEM_PROMPT = (
    "Είσαι ένας έμπειρος βοηθός γραφής. "
    "Απάντησε στα ελληνικά, με καθαρή δομή, συνοπτικά και χωρίς περιττές εισαγωγές. "
    "Λάβε υπόψη το παρακάτω κείμενο του χρήστη και απάντησε αναλόγως:
    """Θέλω να μειώσεις το κείμενο με τα εξής χαρακτηριστικά:
1. Να μην κόψεις από το περιεχόμενο και όλα τα βασικά στοιχεία
2. μην αλλάξεις το ύφος,
3. αν υπάρχουν λόγια του ομιλητή κτλ σε εισαγωγικά μην τα αλλοιώσεις. Ή επέλεξε
ένα μικρότερο κομμάτι ή απέδωσε σε τρίτο πρόσωπο
4. μην χρησιμοποιείς “ισχυρίστηκε” και λοιπά δήθεν “ουδέτερα”. Καλύτερα “είπε”,
“τόνισε”, “ανέδειξε”
5. προτίμησε να μειώνεις από τα στοιχεία που επικαλύπτονται και να αναδεικνύεις τα
πιο ιδιαίτερα στοιχεία κάθε ομιλητή (αν υπάρχουν πολλοί ομιλητές)
6. Είναι για ρεπορτάζ σε εφημερίδα με συγκεκριμένη πολιτική τοποθέτηση"""
    \n\n"
)

user_input = st.text_area("Εισάγετε το κείμενο ή την ερώτησή σας:", height=150)

if st.button("🟢 Κλήση Gemini", use_container_width=True):
    if not user_input.strip():
        st.warning("Εισάγετε πρώτα κείμενο.")
    else:
        with st.spinner("Το Gemini σκέφτεται..."):
            try:
                # Το σταθερό prompt ενώνεται αυτόματα με το κείμενο του χρήστη
                full_prompt = SYSTEM_PROMPT + user_input

                response = client.models.generate_content(
                    model="gemini-3.5-flash",
                    contents=full_prompt
                )
                st.success("Απάντηση Gemini:")
                st.write(response.text)
            except Exception as e:
                st.error(f"Σφάλμα κλήσης: {e}")
