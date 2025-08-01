import streamlit as st
import json
import os

st.set_page_config(page_title="FreshMart Orders", layout="centered")
st.title("📦 FreshMart Order Dashboard")

orders_file = "orders.json"

if os.path.exists(orders_file):
    with open(orders_file, "r") as f:
        orders = f.readlines()

    if orders:
        for i, line in enumerate(orders, start=1):
            try:
                order = json.loads(line)
                st.subheader(f"Order #{i}")
                for item in order.get("order", []):
                    st.write(f"- {item['quantity']} × {item['item']}")
                st.markdown("---")
            except Exception as e:
                st.error(f"Error in order #{i}: {e}")
    else:
        st.info("No orders found.")
else:
    st.warning("No orders file detected.")
