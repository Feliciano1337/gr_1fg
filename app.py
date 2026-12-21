import streamlit as st
import pandas as pd
import magazyn

# Ustawienia strony
st.set_page_config(page_title="Magazyn Kawy i Herbaty", layout="centered")
st.title("☕ System Zarządzania Magazynem - Etap 1")
st.write("Aplikacja przechowuje dane wyłącznie w pamięci RAM sesji.")

# Inicjalizacja stanu sesji (wykonywana tylko raz na sesję)
if "towary" not in st.session_state:
    st.session_state.towary = magazyn.generuj_towary(seed=42)

# Formularz operacji magazynowych
with st.form("formularz_operacji"):
    st.subheader("📥/📤 Panel Operacji")
    
    nazwa_towaru = st.text_input("Nazwa towaru:", placeholder="np. Matcha Latte").strip()
    ilosc = st.number_input("Ilość:", min_value=1, step=1, value=1)
    operacja = st.selectbox("Typ operacji:", ["Przyjęcie", "Wydanie"])
    
    zatwierdz = st.form_submit_button("Zatwierdź operację")

# Obsługa przesłania formularza
if zatwierdz:
    if not nazwa_towaru:
        st.error("Proszę podać nazwę towaru!")
    else:
        try:
            if operacja == "Przyjęcie":
                st.session_state.towary = magazyn.przyjecie(
                    st.session_state.towary, nazwa_towaru, ilosc
                )
                st.success(f"Pomyślnie przyjęto {ilosc} szt. towaru '{nazwa_towaru}'!")
            elif operacja == "Wydanie":
                st.session_state.towary = magazyn.wydanie(
                    st.session_state.towary, nazwa_towaru, ilosc
                )
                st.success(f"Pomyślnie wydano {ilosc} szt. towaru '{nazwa_towaru}'!")
        except ValueError as e:
            st.error(f"❌ Błąd operacji: {e}")

# Dodatkowa funkcja: Wyszukiwarka / Filtrowanie stanu magazynowego
st.write("--- ")
st.subheader("📦 Aktualny Stan Magazynu")

szukaj_frazy = st.text_input("🔍 Szybkie filtrowanie tabeli po nazwie:", "")

# Filtrowanie danych do wyświetlenia
if szukaj_frazy:
    widok_df = st.session_state.towary[
        st.session_state.towary["nazwa"].str.contains(szukaj_frazy, case=False, na=False)
    ]
else:
    widok_df = st.session_state.towary

# Wyświetlenie tabeli
st.dataframe(widok_df, use_container_width=True, hide_index=True)
st.dataframe(widok_df, use_container_width=True, hide_index=True)
