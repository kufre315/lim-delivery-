import streamlit as st

st.set_page_config(page_title="LI-M Delivery", page_icon="🛒", layout="wide")

WHATSAPP_NUMBER = "2349017808104"
DELIVERY_FEES = {"Ijoko": 500, "Sango": 800, "Ota": 1200, "Ifo": 1500, "Other": 2000}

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
    st.markdown("# 🛒 LI-M STORES")
    st.markdown("**Sango Ota's One-Stop Supermarket | Ijoko Road**")
    st.markdown("Quality You Deserve, Service You Can Trust | Since 2023")
    st.info("📦 ONE BASKET, 7 DEPARTMENTS - Groceries + Pharmacy + Bakery + Food + Electronics + Furniture in ONE delivery!")

    search = st.text_input("🔍 Search - e.g. rice, bread, paracetamol", "")
    depts = ["All", "Groceries", "Bakery", "Pharmacy", "Eatery", "Electronics", "Furniture", "Beauty"]
    dept = st.selectbox("Department:", depts)

    st.markdown("### Weekly Offers 🔥")
    st.success("🔥 This Week: Buy 2 Bread, Get 1 Meat Pie FREE | Rice 50kg - Save ₦2,000")

    st.markdown("### Shop Now")
    for p in PRODUCTS:
        if dept != "All" and p["dept"] != dept:
            continue
        if search and search.lower() not in p["name"].lower():
            continue
        col1, col2, col3 = st.columns([1, 3, 1])
        with col1:
            st.markdown(f"## {p['emoji']}")
        with col2:
            st.markdown(f"**{p['name']}**")
            st.markdown(f"{p['dept']} | ₦{p['price']:,}")
        with col3:
            if st.button("Add", key=f"add_{p['name']}"):
                st.session_state.cart.append(p)
                st.success(f"Added {p['name']}")

    st.markdown("---")
    st.markdown(f"### 🧺 Your Basket: {len(st.session_state.cart)} items")
    total = sum(item["price"] for item in st.session_state.cart)
    for item in st.session_state.cart:
        st.markdown(f"- {item['emoji']} {item['name']} - ₦{item['price']:,}")
    st.markdown(f"**Items Total: ₦{total:,}**")
    if st.button("Clear Basket"):
        st.session_state.cart = []
        st.rerun()

elif menu == "🧑‍🍳 Staff":
    st.markdown("# 🧑‍🍳 LI-M Staff")
    st.markdown("Staff PIN is **1234** for now.")
    pin = st.text_input("Enter Staff PIN:", type="password")
    if pin == "1234":
        st.success("Welcome Staff!")
        st.markdown("### Today's Orders")
        st.info("No orders yet - Orders will appear here in Step 3")
    elif pin != "":
        st.error("Wrong PIN")

else:
    st.markdown("# 🏍️ LI-M Rider")
    st.markdown("Rider PIN is **4321** for now.")
    pin2 = st.text_input("Enter Rider PIN:", type="password")
    if pin2 == "4321":
        st.success("Welcome Rider!")
        st.markdown("### Deliveries For You")
        st.info("No deliveries yet - Deliveries will appear here in Step 3")
        code = st.text_input("4-digit code from customer:")
        if st.button("Confirm Delivery"):
            st.success(f"Delivery {code} Confirmed!")
    elif pin2 != "":
        st.error("Wrong PIN")
