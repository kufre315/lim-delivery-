import streamlit as st

st.set_page_config(page_title="LI-M Delivery", page_icon="🛒", layout="wide")

# --- COLOR A: LI-M GREEN ---
st.markdown("""
<style>
[data-testid="stAppViewContainer"] { background-color: #EAF6D8 !important; }
[data-testid="stHeader"] { background-color: #0E5A2E !important; }
.stButton > button { background-color: #0E5A2E !important; color: white !important; border-radius: 12px !important; border: 2px solid #A8D93D !important; font-weight: bold !important; }
div[data-testid="stRadio"] { background-color: #0E5A2E !important; padding: 12px; border-radius: 12px; }
div[data-testid="stRadio"] label { color: white !important; font-weight: bold !important; }
</style>
""", unsafe_allow_html=True)

PRODUCTS = [
    {"name": "Rice 50kg - Mama Gold", "price": 95000, "dept": "Groceries", "emoji": "🍚"},
    {"name": "Indomie Super Pack x5", "price": 4500, "dept": "Groceries", "emoji": "🍜"},
    {"name": "Fresh Agege Bread", "price": 2500, "dept": "Bakery", "emoji": "🍞"},
    {"name": "Meat Pie (Fresh)", "price": 1500, "dept": "Bakery", "emoji": "🥧"},
    {"name": "Paracetamol x10", "price": 1200, "dept": "Pharmacy", "emoji": "💊"},
    {"name": "Vitamin C 1000mg", "price": 3500, "dept": "Pharmacy", "emoji": "💊"},
    {"name": "Jollof Rice + Chicken", "price": 4500, "dept": "Eatery", "emoji": "🍗"},
    {"name": "Pepper Soup + Catfish", "price": 5500, "dept": "Eatery", "emoji": "🍲"},
    {"name": "Standing Fan - Ox", "price": 45000, "dept": "Electronics", "emoji": "🌀"},
    {"name": "Electric Kettle 1.8L", "price": 18000, "dept": "Electronics", "emoji": "⚡"},
    {"name": "3-Seater Sofa", "price": 185000, "dept": "Furniture", "emoji": "🛋️"},
    {"name": "Plastic Chair", "price": 12000, "dept": "Furniture", "emoji": "🪑"},
    {"name": "Body Lotion - Nivea", "price": 8500, "dept": "Beauty", "emoji": "🧴"},
    {"name": "Hair Oil - Mega Growth", "price": 6500, "dept": "Beauty", "emoji": "💇‍♀️"},
]

if "cart" not in st.session_state:
    st.session_state.cart = []

menu = st.radio("Go to:", ["🛒 Shop", "🧑‍🍳 Staff", "🏍️ Rider"], horizontal=True, label_visibility="collapsed")

if menu == "🛒 Shop":
    st.markdown("""<div style="background-color:#0E5A2E; padding:25px; border-radius:15px; text-align:center; border:4px solid #A8D93D;">
    <h1 style="color:white; margin:0; font-size:36px;">🛒 LI-M STORES</h1>
    <p style="color:#A8D93D; font-weight:bold; font-size:18px; margin:5px;">Sango Ota's One-Stop Supermarket | Ijoko Road</p>
    <p style="color:white; margin:0;">Quality You Deserve, Service You Can Trust | Since 2023</p>
    </div>""", unsafe_allow_html=True)

    st.markdown("""<div style="background-color:#FFC107; padding:14px; border-radius:12px; margin-top:12px; text-align:center; font-weight:bold; color:#0E5A2E; font-size:16px;">
    📦 ONE BASKET, 7 DEPARTMENTS - Groceries + Pharmacy + Bakery + Food + Electronics + Furniture in ONE delivery!
    </div>""", unsafe_allow_html=True)

    st.markdown("""<div style="background-color:white; padding:15px; border-radius:12px; margin-top:12px; border-left:6px solid #0E5A2E;">
    <b style="color:#0E5A2E;">🔍 Search & Department below</b>
    </div>""", unsafe_allow_html=True)

    search = st.text_input("Search - e.g. rice, bread, paracetamol", "")
    depts = ["All", "Groceries", "Bakery", "Pharmacy", "Eatery", "Electronics", "Furniture", "Beauty"]
    dept = st.selectbox("Department:", depts)

    st.markdown("""<div style="background-color:#0E5A2E; padding:12px; border-radius:12px; margin-top:10px;">
    <b style="color:white;">🔥 WEEKLY OFFERS: Buy 2 Bread, Get 1 Meat Pie FREE | Rice 50kg - Save ₦2,000</b>
    </div>""", unsafe_allow_html=True)

    st.markdown("### 🛍️ Shop Now")
    for p in PRODUCTS:
        if dept != "All" and p["dept"] != dept:
            continue
        if search and search.lower() not in p["name"].lower():
            continue
        st.markdown(f"""<div style="background-color:white; padding:12px; border-radius:12px; margin-bottom:8px; border:2px solid #A8D93D;">
        <b style="font-size:18px;">{p['emoji']} {p['name']}</b><br>
        <span style="color:#0E5A2E; font-weight:bold;">{p['dept']} | ₦{p['price']:,}</span>
        </div>""", unsafe_allow_html=True)
        if st.button(f"Add {p['name']}", key=f"add_{p['name']}"):
            st.session_state.cart.append(p)
            st.success(f"Added {p['name']}")

    st.markdown("""<div style="background-color:#0E5A2E; padding:15px; border-radius:12px; margin-top:15px;">
    <b style="color:white; font-size:18px;">🧺 Your Basket: {len_cart} items | Total: ₦{total:,}</b>
    </div>""".format(len_cart=len(st.session_state.cart), total=sum(i["price"] for i in st.session_state.cart)), unsafe_allow_html=True)
    for item in st.session_state.cart:
        st.markdown(f"- {item['emoji']} {item['name']} - ₦{item['price']:,}")
    if st.button("Clear Basket"):
        st.session_state.cart = []
        st.rerun()

elif menu == "🧑‍🍳 Staff":
    st.markdown("""<div style="background-color:#0E5A2E; padding:20px; border-radius:15px; text-align:center;"><h1 style="color:white;">🧑‍🍳 LI-M STAFF</h1></div>""", unsafe_allow_html=True)
    pin = st.text_input("Enter Staff PIN:", type="password")
    if pin == "1234":
        st.success("Welcome Staff!")
        st.info("No orders yet - Orders will appear here in Step 3")
    elif pin != "":
        st.error("Wrong PIN")

else:
    st.markdown("""<div style="background-color:#0E5A2E; padding:20px; border-radius:15px; text-align:center;"><h1 style="color:white;">🏍️ LI-M RIDER</h1></div>""", unsafe_allow_html=True)
    pin2 = st.text_input("Enter Rider PIN:", type="password")
    if pin2 == "4321":
        st.success("Welcome Rider!")
        st.info("No deliveries yet - Deliveries will appear here in Step 3")
        code = st.text_input("4-digit code from customer:")
        if st.button("Confirm Delivery"):
            st.success(f"Delivery {code} Confirmed!")
    elif pin2 != "":
        st.error("Wrong PIN")
