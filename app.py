import streamlit as st
import urllib.parse, random, os, csv
from datetime import datetime

st.set_page_config(page_title="LI-M Delivery - Sango Ota", page_icon="🛒", layout="wide")

st.markdown("""
<style>
[data-testid="stAppViewContainer"] { background-color: #FAF6EF !important; }
[data-testid="stHeader"] { background-color: #FAF6EF !important; }
.stButton > button { background-color: #C1272D !important; color: white !important; border-radius: 8px !important; border: none !important; font-weight: bold !important; }
div[data-testid="stRadio"] { background-color: #111111 !important; padding: 12px; border-radius: 10px; }
div[data-testid="stRadio"] label { color: white !important; font-weight: bold !important; }
</style>
""", unsafe_allow_html=True)

WHATSAPP = "2347037320393"
FEES = {"Ijoko": 500, "Sango Ota": 800, "Ota": 1200, "Ifo": 1500, "Other": 2000}
ORDERS_FILE = "orders.csv"

PRODUCTS = [
    {"name": "Nasco Cornflakes 500g", "price": 5180, "old": 5990, "dept": "Supermarket", "emoji": "🥣", "tag": "SALE"},
    {"name": "Rice 50kg - Mama Gold", "price": 95000, "old": 97000, "dept": "Supermarket", "emoji": "🍚", "tag": "BESTSELLER"},
    {"name": "Indomie Super Pack x5", "price": 4500, "old": 0, "dept": "Supermarket", "emoji": "🍜", "tag": ""},
    {"name": "Enchanteur Body Lotion Rose Oud 500ml", "price": 8400, "old": 0, "dept": "Beauty", "emoji": "🧴", "tag": "NEW"},
    {"name": "Fresh Agege Bread", "price": 2500, "old": 0, "dept": "Bakery", "emoji": "🍞", "tag": ""},
    {"name": "Meat Pie (Fresh)", "price": 1500, "old": 0, "dept": "Bakery", "emoji": "🥧", "tag": ""},
    {"name": "Jollof Rice + Chicken", "price": 4500, "old": 0, "dept": "Eatery", "emoji": "🍗", "tag": "HOT"},
    {"name": "Pepper Soup + Catfish", "price": 5500, "old": 0, "dept": "Eatery", "emoji": "🍲", "tag": ""},
    {"name": "Paracetamol x10", "price": 1200, "old": 0, "dept": "Pharmacy", "emoji": "💊", "tag": ""},
    {"name": "Vitamin C 1000mg", "price": 3500, "old": 0, "dept": "Pharmacy", "emoji": "💊", "tag": ""},
    {"name": "Sandwich Maker 5-in-1 Binatone", "price": 17500, "old": 0, "dept": "Electronics", "emoji": "🥪", "tag": ""},
    {"name": "Standing Fan - Ox", "price": 45000, "old": 0, "dept": "Electronics", "emoji": "🌀", "tag": ""},
    {"name": "Electric Kettle 1.8L", "price": 18000, "old": 0, "dept": "Electronics", "emoji": "⚡", "tag": ""},
    {"name": "Storage Box Set - Prime Lock Large", "price": 6400, "old": 0, "dept": "Home & Furniture", "emoji": "📦", "tag": ""},
    {"name": "Cutlery Set 22-piece", "price": 22500, "old": 0, "dept": "Home & Furniture", "emoji": "🍴", "tag": ""},
    {"name": "3-Seater Sofa", "price": 185000, "old": 0, "dept": "Home & Furniture", "emoji": "🛋️", "tag": ""},
    {"name": "Plastic Chair", "price": 12000, "old": 0, "dept": "Home & Furniture", "emoji": "🪑", "tag": ""},
    {"name": "Hair Oil - Mega Growth", "price": 6500, "old": 0, "dept": "Beauty", "emoji": "💇‍♀️", "tag": ""},
]

def load_orders():
    if not os.path.exists(ORDERS_FILE): return []
    with open(ORDERS_FILE, newline='', encoding='utf-8') as f: return list(csv.DictReader(f))
def save_order(order):
    exists = os.path.exists(ORDERS_FILE)
    with open(ORDERS_FILE, 'a', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=["code","name","phone","address","area","items","total","status","time"])
        if not exists: w.writeheader()
        w.writerow(order)
def update_status(code, new_status):
    orders = load_orders()
    for o in orders:
        if o["code"] == code: o["status"] = new_status
    with open(ORDERS_FILE, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=["code","name","phone","address","area","items","total","status","time"])
        w.writeheader(); w.writerows(orders)

if "cart" not in st.session_state: st.session_state.cart = []
if "last_code" not in st.session_state: st.session_state.last_code = ""

menu = st.radio("Go to:", ["🛒 Shop / Delivery", "📦 Track Order", "🧑‍🍳 Staff", "🏍️ Rider"], horizontal=True, label_visibility="collapsed")

# ========== SHOP ==========
if menu == "🛒 Shop / Delivery":
    st.markdown("""<div style="background:white; padding:12px 16px; border-radius:10px; border-bottom:3px solid #C1272D;"><span style="font-size:26px; font-weight:900; color:#C1272D;">L<span style="color:#C9A227;">i</span>.m</span> <span style="font-weight:700; font-size:18px;">Supermarket</span> <span style="float:right; background:#C1272D; color:white; padding:6px 14px; border-radius:8px; font-weight:bold;">Shop Now</span></div>""", unsafe_allow_html=True)
    st.markdown("""<div style="background:#111111; padding:28px 20px; border-radius:14px; margin-top:12px;"><p style="color:#C9A227; letter-spacing:2px; font-weight:bold; font-size:12px; margin:0;">SANGO OTA'S ONE-STOP STORE</p><h1 style="color:white !important; font-size:34px; line-height:1.1; margin:8px 0;">Quality You Deserve,<br>Service You Can Trust</h1><p style="color:#E8E8E8;">Groceries, bakery, pharmacy, electronics and more — now delivered to your door.</p><div style="background:#C1272D; color:white; padding:12px; border-radius:8px; text-align:center; font-weight:bold;">🛒 Shop Now → Delivered in 45-90 mins | Ijoko ₦500 • Sango ₦800</div></div>""", unsafe_allow_html=True)
    st.markdown("""<div style="background:#111111; padding:14px; border-radius:10px; margin-top:10px; color:white; text-align:center;"><b>Fresh Stock Daily</b> • <b>Fair Pricing</b> • <b>WhatsApp Order</b> • <b>Ijoko Road, Sango Ota</b></div>""", unsafe_allow_html=True)
    if st.session_state.last_code:
        st.success(f"✅ Your Last Order Code is: **{st.session_state.last_code}** - Track it in 'Track Order' tab!")
    depts = ["All", "Supermarket", "Bakery", "Eatery", "Pharmacy", "Electronics", "Home & Furniture", "Beauty"]
    dept = st.selectbox("Choose Department:", depts)
    search = st.text_input("🔍 Search products...", "")
    st.markdown("<p style='color:#C1272D; font-weight:bold;'>— SHOP NOW</p><h2>New Arrivals & Bestsellers</h2>", unsafe_allow_html=True)
    for p in PRODUCTS:
        if dept != "All" and p["dept"] != dept: continue
        if search and search.lower() not in p["name"].lower(): continue
        tag_html = f"<span style='background:#C1272D; color:white; padding:2px 8px; border-radius:12px; font-size:11px;'>{p['tag']}</span>" if p["tag"] else ""
        st.markdown(f"""<div style="background:white; padding:14px; border-radius:12px; margin-bottom:10px; border:1px solid #eee;"><span style="font-size:28px;">{p['emoji']}</span> {tag_html}<br><b>{p['name']}</b><br><span style="color:#666;">{p['dept']}</span><br><span style="color:#C1272D; font-weight:900; font-size:18px;">₦{p['price']:,}</span></div>""", unsafe_allow_html=True)
        if st.button(f"+ List - {p['name']}", key=f"add_{p['name']}"):
            st.session_state.cart.append(p); st.success(f"Added {p['name']}")
    st.markdown("---")
    st.markdown("### 🧺 Your List / Basket")
    total = sum(i["price"] for i in st.session_state.cart)
    for item in st.session_state.cart: st.markdown(f"- {item['emoji']} {item['name']} - ₦{item['price']:,}")
    if st.session_state.cart:
        st.markdown(f"**Items Total: ₦{total:,}**")
        area = st.selectbox("Delivery Area:", list(FEES.keys()))
        fee = FEES[area]
        st.markdown(f"Delivery Fee ({area}): **₦{fee:,}**")
        st.markdown(f"### Grand Total: ₦{total+fee:,}")
        name = st.text_input("Your Full Name")
        phone = st.text_input("Your Phone e.g. 0803...")
        address = st.text_area("Delivery Address - house no, street, landmark")
        if st.button("✅ Place Order + Get WhatsApp Link"):
            if not name or not phone or not address: st.error("Please fill name, phone and address")
            else:
                code = str(random.randint(1000, 9999)); st.session_state.last_code = code
                items_str = "; ".join([f"{it['name']} (₦{it['price']:,})" for it in st.session_state.cart])
                save_order({"code": code, "name": name, "phone": phone, "address": address, "area": area, "items": items_str, "total": str(total+fee), "status": "New", "time": datetime.now().strftime("%H:%M %d/%m")})
                lines = [f"NEW LI-M ORDER #{code}", f"Name: {name}", f"Phone: {phone}", f"Address: {address}", f"Area: {area} (Fee ₦{fee:,})", "", "ITEMS:"]
                for it in st.session_state.cart: lines.append(f"- {it['name']} - ₦{it['price']:,}")
                lines.append(f"TOTAL: ₦{total+fee:,} | CODE: {code}")
                msg = urllib.parse.quote("\n".join(lines))
                st.success(f"✅ ORDER PLACED! Your Code is **{code}** - Save it!")
                st.markdown(f"[📲 Click Here To Send Order On WhatsApp](https://wa.me/{WHATSAPP}?text={msg})")
                st.session_state.cart = []
        if st.button("Clear Basket"):
            st.session_state.cart = []; st.rerun()
    st.markdown("""<div style="background:#111111; color:white; padding:20px; border-radius:12px; margin-top:20px;"><h3 style="color:white !important;">Li.m Supermarket</h3><p style="color:#ccc; font-size:13px;">Km 3, Gasline Bus-stop, Ijoko Road, Sango Ota, Ogun State<br>0703 732 0393 / 0810 604 9245 | Mon-Sun: 8AM - 9PM<br>Instagram & TikTok: @limsupermarket1<br>© 2026 LI-M Stores Nig. Ltd. All Rights Reserved.</p></div>""", unsafe_allow_html=True)

# ========== TRACK ==========
elif menu == "📦 Track Order":
    st.markdown("""<div style="background:#111111; padding:20px; border-radius:12px; text-align:center;"><h1 style="color:white !important;">📦 Track My Order</h1><p style="color:#C9A227;">Enter your 4-digit code</p></div>""", unsafe_allow_html=True)
    track = st.text_input("Enter Order Code e.g. 4821")
    if st.button("Track Order"):
        orders = load_orders()
        found = [o for o in orders if o["code"] == track]
        if found:
            o = found[0]
            steps = {"New": 1, "Preparing": 2, "Ready for Rider": 3, "Out for Delivery": 4, "Delivered": 5}
            cur = steps.get(o["status"], 1)
            st.markdown(f"### Order #{o['code']} - **{o['status']}**")
            st.progress(cur/5)
            st.markdown(f"**{o['name']}** | {o['phone']}<br>📍 {o['address']} ({o['area']})<br>🛒 {o['items']}<br>**Total: ₦{o['total']}** | Time: {o['time']}")
            if o["status"] == "New": st.info("🕐 We received your order. Staff is checking stock.")
            elif o["status"] == "Preparing": st.info("🧑‍🍳 Staff is packing your order.")
            elif o["status"] == "Ready for Rider": st.info("✅ Packed! Waiting for rider.")
            elif o["status"] == "Out for Delivery": st.warning("🏍️ Rider is on the way! Get your code ready.")
            elif o["status"] == "Delivered": st.success("🎉 Delivered! Thank you for shopping LI-M!")
        else:
            st.error("Code not found. Check code or ask LI-M on WhatsApp.")

# ========== STAFF ==========
elif menu == "🧑‍🍳 Staff":
    st.markdown("""<div style="background:#111111; padding:20px; border-radius:12px; text-align:center;"><h1 style="color:white !important;">🧑‍🍳 LI-M STAFF</h1><p style="color:#C9A227;">PIN 1234</p></div>""", unsafe_allow_html=True)
    pin = st.text_input("Enter Staff PIN:", type="password")
    if pin == "1234":
        st.success("Welcome Staff!")
        orders = load_orders()
        total_today = sum(int(o["total"]) for o in orders if o["status"] == "Delivered")
        st.markdown(f"""<div style="background:white; padding:14px; border-radius:12px; text-align:center; border:2px solid #C1272D;"><b>Total Orders: {len(orders)} | Delivered Sales: ₦{total_today:,}</b></div>""", unsafe_allow_html=True)
        if not orders: st.info("No orders yet.")
        for o in reversed(orders):
            st.markdown(f"""<div style="background:white; padding:14px; border-radius:12px; margin-top:10px; border:2px solid #C1272D;"><b>Order #{o['code']} - {o['status']}</b> | {o['time']}<br><b>{o['name']}</b> - {o['phone']}<br>📍 {o['address']} ({o['area']})<br>🛒 {o['items']}<br><b>Total: ₦{o['total']}</b></div>""", unsafe_allow_html=True)
            c1, c2, c3 = st.columns(3)
            with c1:
                if st.button(f"Preparing {o['code']}", key=f"prep_{o['code']}"): update_status(o['code'], "Preparing"); st.rerun()
            with c2:
                if st.button(f"Ready {o['code']}", key=f"ready_{o['code']}"): update_status(o['code'], "Ready for Rider"); st.rerun()
            with c3:
                if st.button(f"Out {o['code']}", key=f"out_{o['code']}"): update_status(o['code'], "Out for Delivery"); st.rerun()
    elif pin != "": st.error("Wrong PIN")

# ========== RIDER ==========
else:
    st.markdown("""<div style="background:#111111; padding:20px; border-radius:12px; text-align:center;"><h1 style="color:white !important;">🏍️ LI-M RIDER</h1><p style="color:#C9A227;">PIN 4321</p></div>""", unsafe_allow_html=True)
    pin2 = st.text_input("Enter Rider PIN:", type="password")
    if pin2 == "4321":
        st.success("Welcome Rider!")
        orders = load_orders()
        active = [o for o in orders if o["status"] in ["Ready for Rider", "Out for Delivery"]]
        if not active: st.info("No deliveries waiting.")
        for o in active:
            st.markdown(f"""<div style="background:white; padding:14px; border-radius:12px; margin-top:10px;"><b>Order #{o['code']} - {o['status']}</b><br><b>{o['name']}</b> - {o['phone']}<br>📍 {o['address']} ({o['area']})<br>🛒 {o['items']}<br><b>Total: ₦{o['total']}</b></div>""", unsafe_allow_html=True)
            if st.button(f"Pick Up {o['code']}", key=f"pick_{o['code']}"): update_status(o['code'], "Out for Delivery"); st.rerun()
        st.markdown("---")
        st.markdown("### ✅ Confirm Delivery")
        code_in = st.text_input("Enter 4-digit code from customer:")
        if st.button("Confirm Delivery"):
            if any(o["code"] == code_in for o in load_orders()):
                update_status(code_in, "Delivered"); st.success(f"✅ Order {code_in} Delivered!"); st.balloons()
            else: st.error("Wrong code - ask customer again")
    elif pin2 != "": st.error("Wrong PIN")
