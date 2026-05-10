# 🕉️ Jaap Counter + 💰 WealthFlow — Streamlit Apps

Two powerful apps delivered as single-file Streamlit apps.

---

## App 1: 🕉️ Jaap Counter (`jaap_counter_app.py`)

**Features:**
- 12 pre-loaded Hindu & Jain mantras (Om Namah Shivaya, Navkar Mantra, Gayatri, Hare Krishna, Mahamrityunjaya, and more)
- Custom mantra support
- Live session counter with +1, +10, +108 buttons
- Mala tracking (beads per mala, malas completed)
- Session save & history log
- Lifetime jaap counter
- Progress bar toward session target
- Beautiful dark purple/gold sacred aesthetic
- Line chart of jaap progress over time

---

## App 2: 💰 WealthFlow (`wealthflow_app.py`)

**Features:**
- 📊 **Dashboard** — Income, expenses, savings rate, portfolio value
- 💸 **Expense Tracker** — Add, categorize, and delete transactions
- 🏦 **Portfolio Builder** — Track investments (SIP, Gold, FD, Crypto, etc.) with P&L
- 🌟 **21-Day Money Manifestation Challenge** — Daily lessons + journal
- 🙏 **Ho'oponopono Healing** — 4 sacred phrases + money block clearing
- 📚 **Money Learning** — 21 daily lessons (5–10 mins each)
- 🙌 **Gratitude Journal** — Daily money gratitude with streak tracking

---

## Deploy Instructions

### Option 1: Run Locally
```bash
pip install streamlit pandas
streamlit run jaap_counter_app.py
# or
streamlit run wealthflow_app.py
```

### Option 2: Deploy on Streamlit Cloud (FREE)

1. Upload both `.py` files + `requirements.txt` to a GitHub repo
2. Go to https://share.streamlit.io
3. Connect your GitHub account
4. Click **New App** → Select repo → Select file (`jaap_counter_app.py` or `wealthflow_app.py`)
5. Click **Deploy!** — Your app is live in ~2 minutes

### Option 3: Deploy Both as a Multi-Page App

Create a folder structure:
```
my_apps/
├── requirements.txt
├── Home.py              ← landing page
└── pages/
    ├── 1_Jaap_Counter.py
    └── 2_WealthFlow.py
```

---

## Data Storage
Both apps save data as local JSON files:
- `jaap_data.json` — all chant sessions
- `finance_data.json` — all financial data

On Streamlit Cloud, data resets on redeploy. For persistent cloud storage, use Streamlit's `st.secrets` + a database like Supabase or Firebase (free tier).

---

*Built with ❤️ for abundance in all its forms.*
