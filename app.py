import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Currency Converter",
    page_icon="💱",
    layout="centered"
)

# -----------------------------
# Custom CSS (Dark/Black Theme)
# -----------------------------
st.markdown("""
<style>
.stApp{
    background: linear-gradient(to right, #2c3e50, #000000);
}
.main-title{
    text-align:center;
    font-size:45px;
    font-weight:bold;
    color: white;
}
.subtitle{
    text-align:center;
    font-size:20px;
    color: #bdc3c7;
    margin-bottom: 20px;
}
.converter-box{
    background: white;
    padding:35px;
    border-radius:20px;
    text-align:center;
    box-shadow: 0px 10px 25px rgba(0,0,0,0.5);
    margin-top:10px;
    margin-bottom:25px;
}
.converter-box h2 {
    font-size: 22px;
    color: #7f8c8d;
    margin: 0 0 10px 0;
}
.converter-box h1 {
    font-size: 42px;
    color: #2c3e50;
    margin: 0;
    font-weight: bold;
}
.footer{
    text-align:center;
    margin-top:40px;
    font-size:18px;
    color: white;
    font-weight:bold;
}
/* Style input labels to look crisp in white for the dark background */
label {
    color: white !important;
    font-weight: bold !important;
    font-size: 16px !important;
}
/* Style the conversion button */
.stButton>button {
    width: 100%;
    background-color: white;
    color: #2c3e50;
    font-weight: bold;
    border-radius: 12px;
    border: 2px solid white;
    padding: 12px;
    font-size: 18px;
    box-shadow: 0px 4px 12px rgba(0, 0, 0, 0.3);
    transition: all 0.2s ease;
}
.stButton>button:hover {
    background-color: transparent;
    color: white;
    transform: translateY(-1px);
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Title & Subtitle
# -----------------------------
st.markdown("<div class='main-title'>💱 Currency Converter</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Instant & Reliable Exchange Rates</div>", unsafe_allow_html=True)

# -----------------------------
# Exchange Rates Configuration
# -----------------------------
exchange_rates = {
    "USD (United States Dollar)": 1.0,
    "EUR (Euro)": 0.92,
    "INR (Indian Rupee)": 83.50,
    "VND (Vietnamese Dong)": 25400.0,
    "GBP (British Pound)": 0.78,
    "JPY (Japanese Yen)": 158.0
}

# -----------------------------
# Input Fields (With Unique Keys)
# -----------------------------
amount = st.number_input(
    "💵 Enter Amount to Convert:", 
    min_value=0.0, 
    value=1.0, 
    step=1.0, 
    key="currency_amount_input"
)

col1, col2 = st.columns(2)
with col1:
    from_curr = st.selectbox(
        "From:", 
        list(exchange_rates.keys()), 
        index=0, 
        key="currency_from_select"
    )
with col2:
    to_curr = st.selectbox(
        "To:", 
        list(exchange_rates.keys()), 
        index=2, 
        key="currency_to_select"
    )

st.write("") 

# -----------------------------
# Calculation & Dynamic Display Box
# -----------------------------
if st.button("🚀 Convert Currency", key="currency_convert_button"):
    amount_in_usd = amount / exchange_rates[from_curr]
    converted_result = amount_in_usd * exchange_rates[to_curr]
    
    from_symbol = from_curr.split(" ")[0]
    to_symbol = to_curr.split(" ")[0]
    
    st.markdown(f"""
    <div class='converter-box'>
        <h2>Converted Total</h2>
        <h1>{amount:,.2f} {from_symbol} = {converted_result:,.2f} {to_symbol}</h1>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div class='converter-box'>
        <h2>Click the button above to calculate rate conversions</h2>
    </div>
    """, unsafe_allow_html=True)

# -----------------------------
# Footer
# -----------------------------
st.markdown("""
<div class='footer'>
❤️ Designed & Developed by <br>
✨ Akshaya ✨
</div>
""", unsafe_allow_html=True)