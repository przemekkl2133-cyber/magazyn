import streamlit as st
from collections import Counter

# Globalna lista magazynowa. Zostanie zresetowana przy każdej interakcji
# ponieważ nie używamy st.session_state do jej utrwalenia.
inventory = []

st.title('Prosty Magazyn')
st.write('Aplikacja do dodawania i usuwania towarów z magazynu. (Brak trwałości danych)')

# --- Dodawanie towarów ---
st.subheader('Dodaj Towar')
item_to_add = st.text_input('Nazwa towaru do dodania:', key='add_item_input')

if st.button('Dodaj do Magazynu'):
    if item_to_add:
        inventory.append(item_to_add)
        st.success(f"'{item_to_add}' został dodany do magazynu.")
        # Po dodaniu, pole tekstowe nie zostanie automatycznie wyczyszczone bez session_state
    else:
        st.warning('Proszę wprowadzić nazwę towaru.')

# --- Usuwanie towarów ---
st.subheader('Usuń Towar')
if inventory: # Sprawdź, czy lista nie jest pusta
    item_to_remove = st.selectbox('Wybierz towar do usunięcia:', inventory, key='remove_item_select')
    if st.button('Usuń z Magazynu'):
        if item_to_remove in inventory:
            inventory.remove(item_to_remove)
            st.success(f"'{item_to_remove}' został usunięty z magazynu.")
        else:
            st.warning('Wybrany towar nie znajduje się na liście.')
else:
    st.write('Brak towarów do usunięcia.')

# --- Wyświetlanie aktualnego magazynu ---
st.subheader('Aktualny Magazyn')
if inventory:
    item_counts = Counter(inventory)
    for item, count in item_counts.items():
        st.write(f"- {item} (Ilość: {count})")
else:
    st.write('Magazyn jest pusty.')

st.markdown(
    """
    <style>
    .stApp { /* This targets the main application container */
        background-color: #f0f2f6; /* Light gray background */
        /* If you want to use an image, uncomment the lines below and replace the URL */
        /* background-image: url("https://images.unsplash.com/photo-1542831371-29b01017e47a?q=80&fm=jpg"); */
        /* background-size: cover; */
        /* background-position: center; */
        /* background-repeat: no-repeat; */
        /* background-attachment: fixed; */
    }
    </style>
    """,
    unsafe_allow_html=True
)
