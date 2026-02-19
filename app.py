#frontend additional
import streamlit as st
from bot.orders import place_order
from bot.logging_config import setup_logging

setup_logging()

st.title("Binance Futures Trading Bot")

symbol = st.text_input("Symbol", "BTCUSDT")
side = st.selectbox("Side", ["BUY", "SELL"])
order_type = st.selectbox("Order Type", ["MARKET", "LIMIT"])
quantity = st.number_input("Quantity", min_value=0.001, value=0.001)
price = None

if order_type == "LIMIT":
    price = st.number_input("Price", min_value=1.0)

if st.button("Place Order"):
    try:
        order = place_order(symbol, side, order_type, quantity, price)
        st.success("Order Placed Successfully!")
        st.json(order)
    except Exception as e:
        st.error(str(e))

