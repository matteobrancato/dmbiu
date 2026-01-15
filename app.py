import calendar
import json
import os
from datetime import date
import streamlit as st

# Configurazione pagina
st.set_page_config(
    page_title="Daily Marco Bruno in Ufficio",
    page_icon="📊",
    layout="wide"
)

# File per salvare i dati
DATA_FILE = "daily_data.json"

def load_data():
    """Carica i dati dal file JSON"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_data(data):
    """Salva i dati nel file JSON"""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def get_calendar_data(year):
    """Prepara i dati per il calendario annuale"""
    data = load_data()
    calendar_data = {}

    for month in range(1, 13):
        calendar_data[month] = {}
        days_in_month = calendar.monthrange(year, month)[1]

        for day in range(1, days_in_month + 1):
            date_key = f"{year}-{month:02d}-{day:02d}"
            calendar_data[month][day] = data.get(date_key, None)

    return calendar_data

# Stile CSS personalizzato
st.markdown("""
    <style>
    .main-title {
        text-align: center;
        color: #1f77b4;
        font-size: 3em;
        font-weight: bold;
        margin-bottom: 0.2em;
    }
    .date-display {
        text-align: center;
        color: #555;
        font-size: 1.8em;
        margin-bottom: 1.5em;
    }
    .calendar-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 5px;
        margin-bottom: 20px;
    }
    .calendar-day {
        padding: 15px;
        text-align: center;
        border-radius: 8px;
        font-weight: bold;
        font-size: 0.9em;
    }
    .day-yes {
        background-color: #90EE90;
        border: 2px solid #32CD32;
    }
    .day-no {
        background-color: #FFB6C1;
        border: 2px solid #FF69B4;
    }
    .day-empty {
        background-color: #f0f0f0;
        border: 2px solid #ddd;
    }
    .day-header {
        background-color: #1f77b4;
        color: white;
        padding: 10px;
        text-align: center;
        border-radius: 8px;
        font-weight: bold;
    }
    .stats-box {
        background-color: #f8f9fa;
        padding: 20px;
        border-radius: 10px;
        border: 2px solid #1f77b4;
        text-align: center;
    }
    .stat-number {
        font-size: 2.5em;
        font-weight: bold;
        margin: 10px 0;
    }
    .stat-yes {
        color: #32CD32;
    }
    .stat-no {
        color: #FF69B4;
    }
    </style>
""", unsafe_allow_html=True)

# Titolo principale
st.markdown('<div class="main-title">📊 Daily Marco Bruno in Ufficio Tracker</div>', unsafe_allow_html=True)

# Data odierna
today = date.today()
today_str = today.strftime("%d %B %Y")
today_key = today.strftime("%Y-%m-%d")

st.markdown(f'<div class="date-display">{today_str}</div>', unsafe_allow_html=True)

# Carica i dati esistenti
data = load_data()

# Sezione input giornaliero
st.markdown("---")
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.subheader("Oggi Marco Bruno si trova in ufficio?")

    # Mostra se è già stato registrato qualcosa oggi
    if today_key in data:
        current_value = data[today_key]
        st.info(f"✅ Oggi hai già registrato: **{current_value}**")

    col_yes, col_no = st.columns(2)

    with col_yes:
        if st.button("✅ SÌ", use_container_width=True, type="primary"):
            data[today_key] = "Sì"
            save_data(data)
            st.success("Registrato: SÌ")
            st.rerun()

    with col_no:
        if st.button("❌ NO", use_container_width=True):
            data[today_key] = "No"
            save_data(data)
            st.success("Registrato: NO")
            st.rerun()

st.markdown("---")

# Statistiche totali
yes_count = sum(1 for v in data.values() if v == "Sì")
no_count = sum(1 for v in data.values() if v == "No")
total_count = yes_count + no_count

st.subheader("📈 Statistiche Totali")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
        <div class="stats-box">
            <div>Totale SÌ</div>
            <div class="stat-number stat-yes">{}</div>
        </div>
    """.format(yes_count), unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="stats-box">
            <div>Totale NO</div>
            <div class="stat-number stat-no">{}</div>
        </div>
    """.format(no_count), unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class="stats-box">
            <div>Totale Giorni</div>
            <div class="stat-number" style="color: #1f77b4;">{}</div>
        </div>
    """.format(total_count), unsafe_allow_html=True)

st.markdown("---")

# Calendario annuale
st.subheader("📅 Calendario Annuale")

year = st.selectbox("Seleziona l'anno", range(today.year - 2, today.year + 2), index=2)

calendar_data = get_calendar_data(year)

# Nomi dei mesi
month_names = [
    "Gennaio", "Febbraio", "Marzo", "Aprile", "Maggio", "Giugno",
    "Luglio", "Agosto", "Settembre", "Ottobre", "Novembre", "Dicembre"
]

# Mostra calendario per ogni mese
cols_per_row = 3
for i in range(0, 12, cols_per_row):
    cols = st.columns(cols_per_row)

    for j, col in enumerate(cols):
        month_num = i + j + 1
        if month_num <= 12:
            with col:
                st.markdown(f"**{month_names[month_num - 1]}**")

                # Header giorni della settimana
                days_header = ["L", "M", "M", "G", "V", "S", "D"]
                header_html = '<div class="calendar-grid">'
                for day_name in days_header:
                    header_html += f'<div class="day-header">{day_name}</div>'

                # Primo giorno del mese (0 = lunedì, 6 = domenica)
                first_day = calendar.monthrange(year, month_num)[0]
                days_in_month = calendar.monthrange(year, month_num)[1]

                # Aggiungi celle vuote per i giorni prima dell'inizio del mese
                for _ in range(first_day):
                    header_html += '<div class="calendar-day day-empty"></div>'

                # Aggiungi i giorni del mese
                for day in range(1, days_in_month + 1):
                    value = calendar_data[month_num][day]
                    if value == "Sì":
                        css_class = "day-yes"
                        display = "✓"
                    elif value == "No":
                        css_class = "day-no"
                        display = "✗"
                    else:
                        css_class = "day-empty"
                        display = str(day)

                    header_html += f'<div class="calendar-day {css_class}">{display}</div>'

                header_html += '</div>'
                st.markdown(header_html, unsafe_allow_html=True)

st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #888; font-size: 0.9em;">
        ✅ = Sì | ❌ = No | Numero = Nessun dato
    </div>
""", unsafe_allow_html=True)
