import streamlit as st
import json
import datetime
import pandas as pd
import random
from pathlib import Path

st.set_page_config(
    page_title="💰 WealthFlow – Finance & Manifestation",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Styling ──────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Inter:wght@300;400;500;600&display=swap');

html, body, [class*="css"] {
    background: linear-gradient(135deg, #0a0f1e 0%, #0d1a12 60%, #0a0f1e 100%) !important;
    color: #e8f0e9 !important;
    font-family: 'Inter', sans-serif;
}
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #071209 0%, #0d1a12 100%) !important;
    border-right: 1px solid #1a4a2a;
}
h1,h2,h3 { font-family: 'Playfair Display', serif !important; }

.gold-card {
    background: linear-gradient(135deg, #0d1a12, #1a2e1a);
    border: 1px solid #2d6a4f;
    border-radius: 14px;
    padding: 1.4rem;
    margin-bottom: 0.8rem;
    position: relative;
    overflow: hidden;
}
.gold-card::before {
    content: '';
    position: absolute; top: 0; left: 0; right: 0; height: 2px;
    background: linear-gradient(90deg, #d4af37, #f4d03f, #d4af37);
}
.big-num { font-size: 2.4rem; font-weight: 700; color: #d4af37; line-height: 1.1; }
.card-label { font-size: 0.72rem; color: #52b788; letter-spacing: 2px; text-transform: uppercase; }

.manifest-card {
    background: linear-gradient(135deg, #0f1f12, #1a2e1a);
    border: 1px solid #40916c;
    border-radius: 14px;
    padding: 1.2rem;
    margin: 0.5rem 0;
}

.progress-track {
    background: #0d1a12;
    border-radius: 999px;
    height: 10px;
    overflow: hidden;
    margin: 6px 0;
}
.progress-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #2d6a4f, #d4af37);
    transition: width 0.5s ease;
}

.ho-quote {
    background: linear-gradient(135deg, #071a0f, #0f2a1a);
    border-left: 3px solid #d4af37;
    border-radius: 0 10px 10px 0;
    padding: 1rem 1.2rem;
    font-style: italic;
    color: #b7d8c2;
    margin: 0.5rem 0;
    font-size: 0.92rem;
}

.day-pill {
    display: inline-flex; align-items: center; justify-content: center;
    width: 38px; height: 38px;
    border-radius: 50%;
    font-size: 0.78rem; font-weight: 600;
    margin: 3px;
    border: 1.5px solid #2d6a4f;
    color: #52b788;
    background: #0d1a12;
}
.day-pill.done {
    background: linear-gradient(135deg, #2d6a4f, #40916c);
    border-color: #d4af37;
    color: #d4af37;
}
.day-pill.today {
    border-color: #d4af37;
    box-shadow: 0 0 10px #d4af3766;
    color: #d4af37;
    background: #1a2e1a;
}

.stButton > button {
    background: linear-gradient(135deg, #2d6a4f, #1b4332) !important;
    color: #d4af37 !important;
    border: 1px solid #40916c !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #40916c, #2d6a4f) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 15px #2d6a4f66 !important;
}

.stSelectbox > div > div, .stTextInput > div > div input,
.stNumberInput > div > div input, .stTextArea textarea {
    background: #0d1a12 !important;
    color: #e8f0e9 !important;
    border: 1px solid #2d6a4f !important;
    border-radius: 8px !important;
}

.tab-content { padding: 0.5rem 0; }
.divider { border: none; border-top: 1px solid #1a4a2a; margin: 1.2rem 0; }

.expense-row {
    background: #0d1a12;
    border: 1px solid #1a4a2a;
    border-radius: 8px;
    padding: 0.6rem 1rem;
    margin: 0.25rem 0;
    display: flex;
    justify-content: space-between;
}

.money-affirmation {
    background: linear-gradient(135deg, #071209, #0f2a1a);
    border: 1px solid #d4af3733;
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
    font-size: 1rem;
    color: #d4af37;
    font-style: italic;
    font-family: 'Playfair Display', serif;
}

.coin-emoji { font-size: 2rem; animation: spin 4s linear infinite; display: inline-block; }
@keyframes spin { 0%,100% { transform: rotateY(0deg); } 50% { transform: rotateY(180deg); } }
</style>
""", unsafe_allow_html=True)

# ── Data persistence ──────────────────────────────────────────────────────────
DATA_FILE = Path("finance_data.json")

def load_data():
    if DATA_FILE.exists():
        with open(DATA_FILE) as f:
            return json.load(f)
    return {
        "income": 0,
        "currency": "₹",
        "expenses": [],
        "savings_goal": 0,
        "portfolio": [],
        "challenge": {"started": None, "days_done": [], "notes": {}},
        "gratitude_log": [],
        "learning_log": []
    }

def save_data(d):
    with open(DATA_FILE, "w") as f:
        json.dump(d, f, indent=2)

data = load_data()

# ── Constants ──────────────────────────────────────────────────────────────────
CATEGORIES = ["🏠 Housing", "🍔 Food", "🚗 Transport", "💊 Health", "📚 Education",
              "🎮 Entertainment", "👗 Clothing", "💡 Utilities", "💰 Investment",
              "🎁 Gifts", "💳 EMI/Loan", "📱 Subscriptions", "🧘 Wellness", "🏋️ Fitness", "Other"]

HO_PHRASES = [
    "I'm sorry. Please forgive me. Thank you. I love you.",
    "I release all limiting beliefs about money. I am worthy of abundance.",
    "I love money and money loves me. I am a magnet for wealth.",
    "I am grateful for every rupee that flows to me.",
    "Money comes to me easily, joyfully, and in increasing amounts.",
    "I forgive myself for all past financial mistakes. I am free.",
    "Thank you, Universe, for the abundance that surrounds me.",
    "I am open to receive wealth from expected and unexpected sources.",
]

MONEY_LESSONS = {
    1:  ("💡 Rule of 50-30-20", "50% needs, 30% wants, 20% savings. The foundation of financial freedom."),
    2:  ("📈 Power of Compounding", "₹10,000 at 12% p.a. becomes ₹96,000 in 20 years. Start TODAY."),
    3:  ("🚫 Bad Debt vs Good Debt", "Good debt builds assets (home, education). Bad debt buys liabilities (gadgets, clothes)."),
    4:  ("🛡️ Emergency Fund First", "Save 6 months of expenses before investing. Safety net = peace of mind."),
    5:  ("📊 SIP Magic", "A ₹5,000/month SIP for 20 years at 12% returns ≈ ₹50 Lakhs."),
    6:  ("🧾 Track Every Expense", "What gets measured gets managed. Use this app every single day."),
    7:  ("🎯 Goals > Budgets", "Link every rupee to a goal. Goals create emotion; emotion creates action."),
    8:  ("💎 Pay Yourself First", "Transfer savings the moment salary arrives — before spending a rupee."),
    9:  ("🏦 Diversify Investments", "Don't put all money in FD. Explore SIP, Gold, Real Estate, PPF."),
    10: ("🧠 Financial Education", "Read one money book per month. Rich Dad Poor Dad is a great start."),
    11: ("🔄 Review Monthly", "Every 1st of the month: check income, expenses, investments, net worth."),
    12: ("✨ Abundance Mindset", "Scarcity thinking blocks wealth. Believe there is enough for everyone."),
    13: ("📉 Cut Lifestyle Inflation", "As income grows, resist upgrading lifestyle. Invest the difference."),
    14: ("🤝 Give to Receive", "Donate 1-5% of income. Generosity activates the flow of abundance."),
    15: ("💰 Multiple Income Streams", "Never depend on one income. Build side income: freelance, rentals, dividends."),
    16: ("🧘 Money & Emotions", "Fear and greed drive bad decisions. Meditate before big financial choices."),
    17: ("🛒 48-Hour Rule", "Wait 48 hours before any unplanned purchase over ₹2,000."),
    18: ("📱 Automate Finances", "Set auto-debit for savings, investments, and EMIs. Remove willpower from equation."),
    19: ("🌱 Invest in Yourself", "Your best ROI is your own skills. Education → Income → Wealth."),
    20: ("🙏 Gratitude Activates Abundance", "Being grateful for what you have attracts more of it. Science & spirituality agree."),
    21: ("🏆 Money Mastery", "You've completed 21 days! You now have the mindset AND system for wealth. Keep going!"),
}

AFFIRMATIONS = [
    "Money flows to me naturally and effortlessly.",
    "I am financially free and abundant.",
    "I make wise decisions with money.",
    "My income grows every month.",
    "I am worthy of extraordinary wealth.",
    "I invest wisely and grow my net worth.",
    "I am grateful for all the money I have.",
    "Opportunities to earn more money appear daily.",
    "I am a money magnet. Wealth seeks me out.",
    "I spend consciously and save joyfully.",
]

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div style="text-align:center;font-size:2.5rem;margin:0.5rem 0">💰</div>', unsafe_allow_html=True)
    st.markdown("## WealthFlow")

    currency = st.selectbox("Currency", ["₹ INR", "$ USD", "€ EUR", "£ GBP", "¥ JPY"], index=0)
    sym = currency.split()[0]

    monthly_income = st.number_input(f"Monthly Income ({sym})", min_value=0, value=int(data.get("income", 0)), step=1000)
    savings_goal = st.number_input(f"Monthly Savings Goal ({sym})", min_value=0, value=int(data.get("savings_goal", 0)), step=500)

    if st.button("💾 Save Settings"):
        data["income"] = monthly_income
        data["savings_goal"] = savings_goal
        data["currency"] = sym
        save_data(data)
        st.success("Saved!")

    # Quick stats
    total_expenses = sum(e["amount"] for e in data["expenses"] if e.get("month") == datetime.date.today().strftime("%Y-%m"))
    balance = monthly_income - total_expenses
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown(f"""
    <div class="gold-card">
        <div class="card-label">This Month</div>
        <div class="big-num">{sym}{balance:,.0f}</div>
        <div style="color:#52b788;font-size:0.8rem;margin-top:4px">Available Balance</div>
    </div>
    """, unsafe_allow_html=True)

# ── Main app ──────────────────────────────────────────────────────────────────
st.markdown("<h1 style='text-align:center;color:#d4af37'>💰 WealthFlow</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:#52b788;letter-spacing:3px;font-size:0.8rem'>FINANCE · MANIFESTATION · MASTERY</p>", unsafe_allow_html=True)
st.markdown("<hr class='divider'>", unsafe_allow_html=True)

tabs = st.tabs(["📊 Dashboard", "💸 Expenses", "🏦 Portfolio", "🌟 21-Day Challenge", "🙏 Ho'oponopono", "📚 Money Learning", "🙌 Gratitude"])

# ════════════════════════════════════════════════════
# TAB 1 – DASHBOARD
# ════════════════════════════════════════════════════
with tabs[0]:
    st.markdown("### 📊 Financial Dashboard")

    col1, col2, col3, col4 = st.columns(4)
    total_exp_month = sum(e["amount"] for e in data["expenses"] if e.get("month") == datetime.date.today().strftime("%Y-%m"))
    savings_actual = max(0, monthly_income - total_exp_month)
    savings_rate = (savings_actual / monthly_income * 100) if monthly_income else 0
    portfolio_total = sum(p.get("current_value", p.get("invested", 0)) for p in data.get("portfolio", []))

    with col1:
        st.markdown(f"""<div class="gold-card">
            <div class="card-label">Monthly Income</div>
            <div class="big-num">{sym}{monthly_income:,.0f}</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown(f"""<div class="gold-card">
            <div class="card-label">Total Expenses</div>
            <div class="big-num" style="color:#ff6b6b">{sym}{total_exp_month:,.0f}</div>
        </div>""", unsafe_allow_html=True)
    with col3:
        st.markdown(f"""<div class="gold-card">
            <div class="card-label">Actual Savings</div>
            <div class="big-num" style="color:#52b788">{sym}{savings_actual:,.0f}</div>
        </div>""", unsafe_allow_html=True)
    with col4:
        st.markdown(f"""<div class="gold-card">
            <div class="card-label">Portfolio Value</div>
            <div class="big-num">{sym}{portfolio_total:,.0f}</div>
        </div>""", unsafe_allow_html=True)

    # Budget progress bars
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown("#### Budget Tracker")
        if monthly_income > 0:
            exp_pct = min(total_exp_month / monthly_income, 1.0)
            sav_pct = min(savings_actual / monthly_income, 1.0)
            goal_pct = min(savings_actual / max(savings_goal, 1), 1.0) if savings_goal else 0

            st.markdown(f"""
            <div class="gold-card">
                <div style="display:flex;justify-content:space-between">
                    <span class="card-label">Expenses</span>
                    <span style="color:#ff6b6b">{exp_pct*100:.1f}%</span>
                </div>
                <div class="progress-track"><div class="progress-fill" style="width:{exp_pct*100}%;background:linear-gradient(90deg,#c0392b,#e74c3c)"></div></div>
                <div style="display:flex;justify-content:space-between;margin-top:12px">
                    <span class="card-label">Savings</span>
                    <span style="color:#52b788">{sav_pct*100:.1f}%</span>
                </div>
                <div class="progress-track"><div class="progress-fill" style="width:{sav_pct*100}%"></div></div>
                <div style="display:flex;justify-content:space-between;margin-top:12px">
                    <span class="card-label">Savings Goal</span>
                    <span style="color:#d4af37">{goal_pct*100:.1f}%</span>
                </div>
                <div class="progress-track"><div class="progress-fill" style="width:{goal_pct*100}%;background:linear-gradient(90deg,#d4af37,#f4d03f)"></div></div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.info("Enter your monthly income in the sidebar to activate the dashboard.")

    with col_b:
        st.markdown("#### Spending by Category")
        month_expenses = [e for e in data["expenses"] if e.get("month") == datetime.date.today().strftime("%Y-%m")]
        if month_expenses:
            df_cat = pd.DataFrame(month_expenses).groupby("category")["amount"].sum().sort_values(ascending=False).reset_index()
            st.bar_chart(df_cat.set_index("category"), color="#2d6a4f")
        else:
            st.markdown("""<div style="text-align:center;padding:2rem;color:#2d6a4f">
                <div style="font-size:3rem">📈</div><p>Add expenses to see charts</p>
            </div>""", unsafe_allow_html=True)

    # Daily affirmation
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    day_of_year = datetime.date.today().timetuple().tm_yday
    affirmation = AFFIRMATIONS[day_of_year % len(AFFIRMATIONS)]
    st.markdown(f"""<div class="money-affirmation">✨ "{affirmation}" ✨</div>""", unsafe_allow_html=True)

# ════════════════════════════════════════════════════
# TAB 2 – EXPENSES
# ════════════════════════════════════════════════════
with tabs[1]:
    st.markdown("### 💸 Add Expense")
    col1, col2, col3 = st.columns(3)
    with col1:
        exp_amount = st.number_input(f"Amount ({sym})", min_value=0.0, step=50.0, key="exp_amt")
    with col2:
        exp_category = st.selectbox("Category", CATEGORIES, key="exp_cat")
    with col3:
        exp_date = st.date_input("Date", datetime.date.today(), key="exp_date")

    exp_note = st.text_input("Note (optional)", placeholder="e.g. Swiggy lunch, Netflix subscription", key="exp_note")

    if st.button("➕ Add Expense", use_container_width=True):
        if exp_amount > 0:
            data["expenses"].append({
                "amount": exp_amount,
                "category": exp_category,
                "date": str(exp_date),
                "month": exp_date.strftime("%Y-%m"),
                "note": exp_note
            })
            save_data(data)
            st.success(f"Added {sym}{exp_amount:,.2f} for {exp_category}")
            st.rerun()

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("### 📋 Recent Transactions")

    month_filter = st.selectbox("Month", ["All"] + sorted({e.get("month","") for e in data["expenses"]}, reverse=True))
    expenses_show = data["expenses"][-50:][::-1]
    if month_filter != "All":
        expenses_show = [e for e in expenses_show if e.get("month") == month_filter]

    for i, e in enumerate(expenses_show[:20]):
        col_a, col_b, col_c, col_d = st.columns([2, 3, 2, 1])
        with col_a:
            st.markdown(f"<span style='color:#d4af37;font-weight:600'>{sym}{e['amount']:,.0f}</span>", unsafe_allow_html=True)
        with col_b:
            st.markdown(f"<span style='color:#52b788'>{e['category']}</span>", unsafe_allow_html=True)
        with col_c:
            st.markdown(f"<span style='color:#6b8f71;font-size:0.85rem'>{e.get('note','')}</span>", unsafe_allow_html=True)
        with col_d:
            if st.button("🗑️", key=f"del_{i}", help="Delete"):
                data["expenses"].remove(e)
                save_data(data)
                st.rerun()

# ════════════════════════════════════════════════════
# TAB 3 – PORTFOLIO
# ════════════════════════════════════════════════════
with tabs[2]:
    st.markdown("### 🏦 Investment Portfolio")

    with st.expander("➕ Add Investment"):
        c1, c2, c3 = st.columns(3)
        with c1:
            inv_name = st.text_input("Asset Name", placeholder="e.g. Nifty 50 SIP, Gold, HDFC Bank")
        with c2:
            inv_type = st.selectbox("Type", ["📈 Equity/SIP", "🥇 Gold", "🏠 Real Estate", "🔒 FD/PPF", "₿ Crypto", "💼 MF", "🌐 US Stocks", "💵 Cash"])
        with c3:
            inv_amount = st.number_input(f"Amount Invested ({sym})", min_value=0.0, step=1000.0)
        inv_current = st.number_input(f"Current Value ({sym})", min_value=0.0, step=1000.0)

        if st.button("Add to Portfolio"):
            if inv_name and inv_amount > 0:
                data["portfolio"].append({
                    "name": inv_name, "type": inv_type,
                    "invested": inv_amount, "current_value": inv_current or inv_amount,
                    "date": str(datetime.date.today())
                })
                save_data(data)
                st.success("Investment added!")
                st.rerun()

    if data["portfolio"]:
        total_invested = sum(p["invested"] for p in data["portfolio"])
        total_current = sum(p.get("current_value", p["invested"]) for p in data["portfolio"])
        total_pnl = total_current - total_invested
        pnl_pct = (total_pnl / total_invested * 100) if total_invested else 0

        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(f"""<div class="gold-card"><div class="card-label">Total Invested</div><div class="big-num">{sym}{total_invested:,.0f}</div></div>""", unsafe_allow_html=True)
        with c2:
            st.markdown(f"""<div class="gold-card"><div class="card-label">Current Value</div><div class="big-num">{sym}{total_current:,.0f}</div></div>""", unsafe_allow_html=True)
        with c3:
            color = "#52b788" if total_pnl >= 0 else "#ff6b6b"
            sign = "+" if total_pnl >= 0 else ""
            st.markdown(f"""<div class="gold-card"><div class="card-label">P&L</div><div class="big-num" style="color:{color}">{sign}{sym}{total_pnl:,.0f} ({sign}{pnl_pct:.1f}%)</div></div>""", unsafe_allow_html=True)

        st.markdown("<hr class='divider'>", unsafe_allow_html=True)
        for i, p in enumerate(data["portfolio"]):
            pnl = p.get("current_value", p["invested"]) - p["invested"]
            pnl_p = (pnl / p["invested"] * 100) if p["invested"] else 0
            color = "#52b788" if pnl >= 0 else "#ff6b6b"
            c1, c2, c3, c4, c5 = st.columns([3, 2, 2, 2, 1])
            with c1: st.markdown(f"**{p['name']}** <span style='color:#2d6a4f;font-size:0.8rem'>{p['type']}</span>", unsafe_allow_html=True)
            with c2: st.markdown(f"<span style='color:#6b8f71'>Invested: {sym}{p['invested']:,.0f}</span>", unsafe_allow_html=True)
            with c3: st.markdown(f"<span style='color:#d4af37'>Now: {sym}{p.get('current_value',p['invested']):,.0f}</span>", unsafe_allow_html=True)
            with c4: st.markdown(f"<span style='color:{color}'>{'+'if pnl>=0 else ''}{pnl_p:.1f}%</span>", unsafe_allow_html=True)
            with c5:
                if st.button("🗑️", key=f"del_p_{i}"):
                    data["portfolio"].pop(i); save_data(data); st.rerun()

        # Allocation chart
        df_port = pd.DataFrame(data["portfolio"])
        if len(df_port) > 0:
            df_type = df_port.groupby("type")["current_value"].sum()
            st.bar_chart(df_type, color="#d4af37")
    else:
        st.markdown("""<div style="text-align:center;padding:2rem;color:#2d6a4f">
            <div style="font-size:3rem">🏦</div><p>Add your first investment to build your portfolio dashboard</p>
        </div>""", unsafe_allow_html=True)

# ════════════════════════════════════════════════════
# TAB 4 – 21-DAY CHALLENGE
# ════════════════════════════════════════════════════
with tabs[3]:
    st.markdown("### 🌟 21-Day Money Manifestation Challenge")
    st.markdown("""<div class="manifest-card">
        <p style="color:#52b788;margin:0">Complete all 21 days to rewire your money mindset.
        Each day takes just 5–10 minutes. Combine with Ho'oponopono + Learning + Gratitude for maximum results.</p>
    </div>""", unsafe_allow_html=True)

    challenge = data.get("challenge", {"started": None, "days_done": [], "notes": {}})

    if not challenge.get("started"):
        if st.button("🚀 Start My 21-Day Journey", use_container_width=True):
            data["challenge"]["started"] = str(datetime.date.today())
            save_data(data)
            st.rerun()
    else:
        start_date = datetime.date.fromisoformat(challenge["started"])
        today = datetime.date.today()
        days_elapsed = (today - start_date).days + 1
        current_day = min(days_elapsed, 21)

        # Progress
        days_done = challenge.get("days_done", [])
        completed = len(days_done)
        pct = completed / 21

        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"""
            <div class="gold-card">
                <div style="display:flex;justify-content:space-between">
                    <span class="card-label">Journey Progress</span>
                    <span style="color:#d4af37">{completed}/21 days</span>
                </div>
                <div class="progress-track" style="height:14px;margin-top:8px">
                    <div class="progress-fill" style="width:{pct*100}%;background:linear-gradient(90deg,#2d6a4f,#d4af37)"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f"""<div class="gold-card" style="text-align:center">
                <div class="card-label">Day</div>
                <div class="big-num">{current_day}</div>
            </div>""", unsafe_allow_html=True)

        # Day pills
        st.markdown("#### Your 21-Day Map")
        pills_html = ""
        for d in range(1, 22):
            cls = "day-pill"
            if d in days_done: cls += " done"
            elif d == current_day: cls += " today"
            emoji = "✅" if d in days_done else ("🎯" if d == current_day else str(d))
            pills_html += f'<span class="{cls}">{emoji}</span>'
        st.markdown(f'<div style="margin:1rem 0">{pills_html}</div>', unsafe_allow_html=True)

        # Today's task
        st.markdown(f"<hr class='divider'>", unsafe_allow_html=True)
        if current_day <= 21:
            lesson_num = current_day
            lesson_title, lesson_body = MONEY_LESSONS.get(lesson_num, ("Complete!", "You've mastered the 21-day challenge!"))

            st.markdown(f"#### 🎯 Day {current_day}: {lesson_title}")
            st.markdown(f"""<div class="manifest-card">
                <p style="color:#b7d8c2;font-size:1rem">{lesson_body}</p>
            </div>""", unsafe_allow_html=True)

            # Journal prompt
            prompt_note = st.text_area(
                f"📝 Day {current_day} Journal – What are you committed to doing with your money today?",
                value=challenge.get("notes", {}).get(str(current_day), ""),
                key=f"note_{current_day}",
                placeholder="Write your money commitment, reflection, or action for today..."
            )

            if st.button(f"✅ Mark Day {current_day} Complete", use_container_width=True):
                if current_day not in days_done:
                    data["challenge"]["days_done"].append(current_day)
                data["challenge"]["notes"][str(current_day)] = prompt_note
                save_data(data)
                st.balloons()
                st.success(f"🎉 Day {current_day} complete! Keep going!")
                st.rerun()

        # Past notes
        if days_done:
            with st.expander("📖 View Past Journal Entries"):
                for d in sorted(days_done, reverse=True):
                    note = challenge.get("notes", {}).get(str(d), "")
                    lt, lb = MONEY_LESSONS.get(d, ("Day",""))
                    st.markdown(f"""<div class="manifest-card">
                        <b style="color:#d4af37">Day {d}: {lt}</b>
                        <p style="color:#6b8f71;font-size:0.85rem;margin:4px 0 0 0">{note or 'No note written.'}</p>
                    </div>""", unsafe_allow_html=True)

# ════════════════════════════════════════════════════
# TAB 5 – HO'OPONOPONO
# ════════════════════════════════════════════════════
with tabs[4]:
    st.markdown("### 🙏 Ho'oponopono Money Healing")
    st.markdown("""<div class="manifest-card">
        <p style="color:#b7d8c2">Ho'oponopono is an ancient Hawaiian forgiveness practice. 
        Repeat the 4 sacred phrases to clear subconscious blocks around money.
        Practice for 5–10 minutes daily for transformation.</p>
    </div>""", unsafe_allow_html=True)

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    # The 4 phrases
    phrases = [
        ("💙 I'm Sorry", "Acknowledge your past relationship with money — fear, guilt, shame."),
        ("💚 Please Forgive Me", "Ask forgiveness for limiting beliefs, bad decisions, and scarcity thinking."),
        ("💛 Thank You", "Express gratitude for every rupee that has ever come to you."),
        ("❤️ I Love You", "Send love to money, to yourself, and to the flow of abundance."),
    ]

    cols = st.columns(2)
    for i, (phrase, desc) in enumerate(phrases):
        with cols[i % 2]:
            st.markdown(f"""<div class="gold-card">
                <div style="font-size:1.3rem;font-weight:700;color:#d4af37;margin-bottom:6px">{phrase}</div>
                <div style="color:#52b788;font-size:0.85rem">{desc}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    # Timer for session
    st.markdown("#### 🕐 5-Minute Ho'oponopono Session")
    st.markdown("""<div class="ho-quote">
        Sit comfortably. Close your eyes. Breathe deeply. 
        Bring to mind a money situation that causes you stress or anxiety.
        Repeat these 4 phrases with full feeling for 5 minutes.
        Notice the shift in your body and energy.
    </div>""", unsafe_allow_html=True)

    # Rotating phrase display
    today_phrase = HO_PHRASES[datetime.date.today().day % len(HO_PHRASES)]
    st.markdown(f"""<div class="money-affirmation" style="margin:1rem 0;font-size:1.1rem">
        "{today_phrase}"
    </div>""", unsafe_allow_html=True)

    # Custom money block clearing
    st.markdown("#### 🔓 Clear Your Money Blocks")
    block = st.text_input("Write your money fear or block:", placeholder="e.g. I fear I'll never have enough money...")
    if block:
        st.markdown(f"""<div class="manifest-card">
            <p style="color:#52b788;margin:0">For the block: <em style="color:#d4af37">"{block}"</em></p>
            <br>
            <p style="color:#b7d8c2">Repeat slowly, with feeling:<br>
            <strong style="color:#d4af37">"I'm sorry for holding this belief about money.<br>
            Please forgive me for all the times I pushed money away.<br>
            Thank you, Universe, for showing me this pattern.<br>
            I love you, I love money, I love myself."</strong></p>
        </div>""", unsafe_allow_html=True)

    # Log practice
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("#### ✍️ Log Your Practice")
    ho_feeling = st.text_area("How do you feel after your Ho'oponopono practice?",
                              placeholder="Describe any shift, emotion, or insight you experienced...",
                              key="ho_log")
    if st.button("Save Practice Log"):
        data.setdefault("gratitude_log", []).append({
            "type": "hooponopono",
            "date": str(datetime.date.today()),
            "entry": ho_feeling
        })
        save_data(data)
        st.success("Practice logged! 🙏")

# ════════════════════════════════════════════════════
# TAB 6 – MONEY LEARNING
# ════════════════════════════════════════════════════
with tabs[5]:
    st.markdown("### 📚 5-10 Minute Money Learning")
    st.markdown("""<div class="manifest-card">
        <p style="color:#52b788">One concept per day. Spend just 5–10 minutes with each lesson. 
        Consistent small learning compounds into financial mastery.</p>
    </div>""", unsafe_allow_html=True)

    # Today's lesson
    day_num = datetime.date.today().timetuple().tm_yday % 21 + 1
    lesson_title, lesson_body = MONEY_LESSONS[day_num]
    st.markdown(f"""
    <div class="gold-card">
        <div class="card-label">Today's Lesson</div>
        <div style="font-size:1.2rem;font-weight:700;color:#d4af37;margin:8px 0">{lesson_title}</div>
        <div style="color:#b7d8c2;font-size:0.95rem">{lesson_body}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("#### 📖 Full Curriculum")

    for day, (title, body) in MONEY_LESSONS.items():
        with st.expander(f"Day {day}: {title}"):
            st.markdown(f"""<div class="manifest-card"><p style="color:#b7d8c2">{body}</p></div>""", unsafe_allow_html=True)

            if st.button(f"✅ Mark Lesson {day} Learned", key=f"learn_{day}"):
                data.setdefault("learning_log", []).append({
                    "day": day, "title": title, "date": str(datetime.date.today())
                })
                save_data(data)
                st.success("Lesson marked as learned! 🎓")

    # Learning streak
    learned_days = {entry["day"] for entry in data.get("learning_log", [])}
    st.markdown(f"""<div class="gold-card" style="text-align:center">
        <div class="card-label">Learning Progress</div>
        <div class="big-num">{len(learned_days)}/21</div>
        <div style="color:#52b788;margin-top:4px">Lessons Completed</div>
    </div>""", unsafe_allow_html=True)

# ════════════════════════════════════════════════════
# TAB 7 – GRATITUDE
# ════════════════════════════════════════════════════
with tabs[6]:
    st.markdown("### 🙌 Money Gratitude Journal")
    st.markdown("""<div class="manifest-card">
        <p style="color:#52b788">Gratitude is the highest frequency for attracting abundance. 
        Write 3 things you're grateful for financially every day. Watch your wealth consciousness transform.</p>
    </div>""", unsafe_allow_html=True)

    st.markdown("#### ✍️ Today's Gratitude")
    g1 = st.text_input("💛 I am grateful for...", placeholder="e.g. the job that pays my bills")
    g2 = st.text_input("💚 I am grateful for...", placeholder="e.g. the ability to save money")
    g3 = st.text_input("❤️ I am grateful for...", placeholder="e.g. all past financial lessons")

    money_goal = st.text_input("🌟 My money intention for today:", placeholder="e.g. I receive ₹50,000 unexpected income this month")

    if st.button("🙏 Save Gratitude Entry", use_container_width=True):
        if any([g1, g2, g3]):
            data.setdefault("gratitude_log", []).append({
                "type": "gratitude",
                "date": str(datetime.date.today()),
                "entries": [g1, g2, g3],
                "intention": money_goal
            })
            save_data(data)
            st.success("Gratitude recorded! The Universe is listening. 🌟")
            st.balloons()

    # Past entries
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("#### 📖 Gratitude History")
    gratitude_entries = [e for e in data.get("gratitude_log", []) if e.get("type") == "gratitude"]

    if gratitude_entries:
        for entry in gratitude_entries[-10:][::-1]:
            items = " • ".join([e for e in entry.get("entries", []) if e])
            st.markdown(f"""<div class="manifest-card">
                <div style="display:flex;justify-content:space-between;margin-bottom:6px">
                    <span style="color:#d4af37">🙏 {entry['date']}</span>
                </div>
                <div style="color:#b7d8c2;font-size:0.9rem">{items}</div>
                {f'<div style="color:#d4af37;font-size:0.85rem;margin-top:6px;font-style:italic">🌟 {entry["intention"]}</div>' if entry.get("intention") else ""}
            </div>""", unsafe_allow_html=True)
    else:
        st.markdown("""<div style="text-align:center;padding:2rem;color:#2d6a4f">
            <div style="font-size:3rem">🙏</div>
            <p>Start your gratitude practice today. Just 3 things, every day.</p>
        </div>""", unsafe_allow_html=True)

    # Gratitude streak
    unique_dates = len({e["date"] for e in gratitude_entries})
    st.markdown(f"""<div class="gold-card" style="text-align:center;margin-top:1rem">
        <div class="card-label">Gratitude Streak</div>
        <div class="big-num">{unique_dates}</div>
        <div style="color:#52b788;margin-top:4px">Days of Practice</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br><p style='text-align:center;color:#1a4a2a;font-size:0.75rem'>💰 WealthFlow – Align your money with your highest self</p>", unsafe_allow_html=True)
