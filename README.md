# Daily Tracker Dashboard

Dashboard interattiva con Streamlit per tracciare risposte giornaliere Sì/No.

## Caratteristiche

- 📅 Visualizzazione data odierna
- ✅ Bottoni per registrare Sì o No
- 📊 Statistiche totali (conteggio Sì, No e giorni totali)
- 📅 Calendario annuale con visualizzazione di tutti i dati registrati
- 💾 Salvataggio automatico dei dati in formato JSON

## Installazione Locale

```bash
pip install -r requirements.txt
```

## Esecuzione

```bash
streamlit run app.py
```

## Deploy su Streamlit Cloud

1. Fai push del codice su GitHub
2. Vai su [share.streamlit.io](https://share.streamlit.io)
3. Connetti il repository
4. Deploy!

## Struttura

- `app.py` - Applicazione principale
- `requirements.txt` - Dipendenze Python
- `daily_data.json` - File dati (creato automaticamente)
