import streamlit as st
import urllib.parse, random, os, csv
from datetime import datetime

st.set_page_config(page_title="LI-M Delivery", page_icon="🛒", layout="wide")

# LI-M COLORS - NOT Chowdeck green
# RED #C1272D, BLACK #111, CREAM #FAF6EF, GOLD #C9A227
st.markdown("""
<style>
[data-testid="stAppViewContainer"] { background-color: #FAF6EF !important; }
[data-testid="stHeader"] { background-color: #FAF6EF !important; }
.stButton > button { background-color: #C1272D !important; color: white !important; border-radius: 20px !important; border: none !important; font-weight: bold !important; }
div[data-testid="stRadio"] { background-color: #111111 !important; padding: 10px; border-radius: 12px; }
div[data-testid="stRadio"] label { color: white !important; font-weight: bold !important; }
</style>
""", unsafe_allow_html=True)

WHATSAPP = "2347037320393"
FEES = {"Ijoko": 500, "Sango Ota": 800, "Ota": 1200, "Ifo": 1500, "Other": 2000}
ORDERS_FILE = "orders.csv"

# Chowdeck-style: Store is LI-M, departments = vendors
DEPTS = [
    {"name": "Supermarket", "emoji": "🛒", "time": "30-45 mins", "rating": "4.8"},
    {"name": "Bakery", "emoji": "🍞", "time": "20-30 mins", "rating": "4.9"},
    {"name": "Eatery", "emoji": "🍗", "time": "25-40 mins", "rating": "4.7"},
    {"name": "Pharmacy", "emoji": "💊", "time": "20-35 mins", "rating": "4.8"},
    {"name": "Electronics", "emoji": "⚡", "time": "40-60 mins", "rating": "4.6"},
    {"name": "Home & Furniture", "emoji": "🛋️", "time": "60-90 mins", "rating": "4.7"},
    {"name": "Beauty", "emoji": "🧴", "time": "30-45 mins", "rating": "4.8"},
]

PRODUCTS = [
    {"name": "Nasco Cornflakes 500g", "price": 5180, "old": 5990, "dept": "Supermarket", "emoji": "🥣", "desc": "Crunchy breakfast, 500g pack", "tag": "SALE"},
    {"name": "Rice 50kg - Mama Gold", "price": 95000, "old": 97000, "dept": "Supermarket", "emoji": "🍚", "desc": "Premium long grain, 50kg", "tag": "BESTSELLER"},
    {"name": "Indomie Super Pack x5", "price": 4500, "old": 0, "dept": "Supermarket", "emoji": "🍜", "desc": "Chicken flavour, pack of 5", "tag": ""},
    {"name": "Enchanteur Lotion 500ml", "price": 8400, "old": 0, "dept": "Beauty", "emoji": "🧴", "desc": "Rose Oud, soft skin", "tag": "NEW"},
    {"name": "Fresh Agege Bread", "price": 2500, "old": 0, "dept": "Bakery", "emoji": "🍞", "desc": "Baked today, soft & fresh", "tag": ""},
    {"name": "Meat Pie (Fresh)", "price": 1500, "old": 0, "dept": "Bakery", "emoji": "🥧", "desc": "Hot, flaky, beef filling", "tag": ""},
    {"name": "Jollof Rice + Chicken", "price": 4500, "old": 0, "dept": "Eatery", "emoji": "🍗", "desc": "Smoky party jollof + 1 chicken", "tag": "HOT"},
    {"name": "Pepper Soup + Catfish", "price": 5500, "old": 0, "dept": "Eatery", "emoji": "🍲", "desc": "Spicy, fresh catfish", "tag": ""},
    {"name": "Paracetamol x10", "price": 1200, "old": 0, "dept": "Pharmacy", "emoji": "💊", "desc": "Pain relief, 10 tablets", "tag": ""},
    {"name": "Vitamin C 1000mg", "price": 3500, "old": 0, "dept": "Pharmacy", "emoji": "💊", "desc": "Immunity boost", "tag": ""},
    {"name": "Sandwich Maker Binatone", "price": 17500, "old": 0, "dept": "Electronics", "emoji": "🥪", "desc": "5-in-1, non-stick", "tag": ""},
    {"name": "Standing Fan - Ox", "price": 45000, "old": 0, "dept": "Electronics", "emoji": "🌀", "desc": "18 inch, 3 speed, quiet", "tag": ""},
    {"name": "Electric Kettle 1.8L", "price": 18000, "old": 0, "dept": "Electronics", "emoji": "⚡", "desc": "Fast boil, auto off", "tag": ""},
    {"name": "Storage Box - Prime Lock", "price": 6400, "old": 0, "dept": "Home & Furniture", "emoji": "📦", "desc": "Large, airtight", "tag": ""},
    {"name": "Cutlery Set 22-pc", "price": 22500, "old": 0, "dept": "Home & Furniture", "emoji": "🍴", "desc": "Stainless, 22 pieces", "tag": ""},
    {"name": "3-Seater Sofa", "price": 185000, "old": 0, "dept": "Home & Furniture", "emoji": "🛋️", "desc": "Comfort, modern grey", "tag": ""},
    {"name": "Plastic Chair", "price": 12000, "old": 0, "dept": "Home & Furniture", "emoji": "🪑", "desc": "Strong, stackable", "tag": ""},
    {"name": "Hair Oil - Mega Growth", "price": 6500, "old": 0, "dept": "Beauty", "emoji": "💇‍♀️", "desc": "Growth & shine", "tag": ""},
]

def load_orders():
    if not os.path.exists(ORDERS_FILE): return []
    with open(ORDERS_FILE, newline='', encoding='utf-8') as f: return list(csv.DictReader(f))
def save_order(o):
    exists = os.path.exists(ORDERS_FILE)
    with open(ORDERS_FILE, 'a', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=["code","name","phone","address","area","items","total","status","time"])
        if not exists: w.writeheader()
        w.writerow(o)
def update_status(code, s):
    orders = load_orders()
    for o in orders:
        if o["code"] == code: o["status"] = s
    with open(ORDERS_FILE, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=["code","name","phone","address","area","items","total","status","time"])
        w.writeheader(); w.writerows(orders)

if "cart" not in st.session_state: st.session_state.cart = {}
if "last_code" not in st.session_state: st.session_state.last_code = ""
if "cat" not in st.session_state: st.session_state.cat = "All"

menu = st.radio("NAV:", ["🛒 Chowdeck-Style Shop", "📦 Track", "🧑‍🍳 Staff", "🏍️ Rider"], horizontal=True, label_visibility="collapsed")

if menu == "🛒 Chowdeck-Style Shop":
    # CHOWDECK TOP BAR - Location + Search
    st.markdown("""<div style="background:white; padding:12px; border-radius:12px; border-bottom:3px solid #C1272D;"><span style="font-size:24px; font-weight:900; color:#C1272D;">L<span style="color:#C9A227;">i</span>.m</span> <span style="font-size:13px; color:#666;">| 📍 Deliver to: <b>Sango Ota</b> ▼</span><div style="background:#FAF6EF; padding:8px 12px; border-radius:20px; margin-top:8px; color:#888; font-size:14px;">🔍 Search in LI-M... rice, bread, fan, paracetamol</div></div>""", unsafe_allow_html=True)
    search = st.text_input("Search:", placeholder="Type to search...", label_visibility="collapsed")

    # CHOWDECK HERO BANNER - PROMO
    st.markdown("""<div style="background:#C1272D; padding:20px; border-radius:16px; margin-top:12px; color:white;"><p style="color:#FFD700; font-weight:bold; font-size:12px; letter-spacing:1px; margin:0;">🔥 TODAY ONLY</p><h2 style="color:white !important; margin:4px 0;">Buy 2 Bread, Get 1 Meat Pie FREE</h2><p style="margin:0; font-size:14px;">+ Rice 50kg - Save ₦2,000 this week</p><div style="background:white; color:#C1272D; display:inline-block; padding:8px 16px; border-radius:20px; font-weight:bold; margin-top:10px; font-size:13px;">Order Now →</div></div>""", unsafe_allow_html=True)

    # CHOWDECK CATEGORY PILLS - Horizontal
    st.markdown("<p style='font-weight:bold; margin-top:14px;'>Browse Categories</p>", unsafe_allow_html=True)
    cols = st.columns(4)
    cats = ["All"] + [d["name"] for d in DEPTS]
    for i, c in enumerate(cats):
        with cols[i % 4]:
            label = "🏠 All" if c == "All" else f"{next(d['emoji'] for d in DEPTS if d['name']==c)} {c.split()[0]}"
            if st.button(label, key=f"cat_{c}"):
                st.session_state.cat = c
    st.markdown(f"**Showing:** {st.session_state.cat} • {len([p for p in PRODUCTS if st.session_state.cat=='All' or p['dept']==st.session_state.cat])} items", unsafe_allow_html=True)

    # CHOWDECK VENDOR / STORE CARD
    st.markdown("""<div style="background:white; padding:14px; border-radius:16px; margin-top:8px; border:1px solid #eee;"><div style="display:flex; justify-content:space-between;"><b style="font-size:18px;">🏪 LI-M Supermarket - Ijoko Road</b><span style="background:#111; color:white; padding:4px 10px; border-radius:12px; font-size:12px;">⭐ 4.8 (2.1k)</span></div><p style="color:#666; font-size:13px; margin:4px 0;">🕐 30-45 mins • 🚴 Delivery ₦500-₦1,500 • 📍 Sango Ota</p><p style="font-size:12px; color:#C1272D; font-weight:bold;">● OPEN NOW • Closes 9:00 PM</p></div>""", unsafe_allow_html=True)

    if st.session_state.last_code:
        st.success(f"✅ Last Order #{st.session_state.last_code} - Track it in Track tab!")

    # CHOWDECK PRODUCT GRID - 2 columns style
    st.markdown("### 🔥 Popular Near You")
    filtered = [p for p in PRODUCTS if (st.session_state.cat=="All" or p["dept"]==st.session_state.cat) and (not search or search.lower() in p["name"].lower())]
    for p in filtered:
        tag = f"<span style='background:#C1272D; color:white; padding:2px 8px; border-radius:10px; font-size:11px;'>{p['tag']}</span>" if p["tag"] else ""
        old = f"<span style='text-decoration:line-through; color:#999;'> ₦{p['old']:,}</span>" if p["old"] else ""
        qty = st.session_state.cart.get(p["name"], 0)
        c1, c2 = st.columns([3, 1])
        with c1:
            st.markdown(f"""<div style="background:white; padding:12px; border-radius:14px; border:1px solid #eee;"><span style="font-size:28px;">{p['emoji']}</span> {tag}<br><b>{p['name']}</b><br><span style="color:#666; font-size:12px;">{p['desc']}</span><br><span style="color:#C1272D; font-weight:900; font-size:16px;">₦{p['price']:,}</span>{old} <span style="color:#888; font-size:11px;">• {p['dept']}</span></div>""", unsafe_allow_html=True)
        with c2:
            st.markdown("<br>", unsafe_allow_html=True)
            if qty == 0:
                if st.button("➕ Add", key=f"add_{p['name']}"):
                    st.session_state.cart[p["name"]] = 1; st.rerun()
            else:
                if st.button("➖", key=f"minus_{p['name']}"):
                    if qty <= 1: del st.session_state.cart[p["name"]]
                    else: st.session_state.cart[p["name"]] = qty-1
                    st.rerun()
                st.markdown(f"<b style='text-align:center; display:block;'>{qty}</b>", unsafe_allow_html=True)
                if st.button("➕", key=f"plus_{p['name']}"):
                    st.session_state.cart[p["name"]] = qty+1; st.rerun()

    # CHOWDECK STICKY BOTTOM CART
    st.markdown("---")
    if st.session_state.cart:
        total_items = sum(st.session_state.cart.values())
        total = sum(next(p["price"] for p in PRODUCTS if p["name"]==k)*v for k,v in st.session_state.cart.items())
        st.markdown(f"""<div style="background:#111111; color:white; padding:16px; border-radius:16px; text-align:center;"><b>🧺 {total_items} items • ₦{total:,}</b><br><span style="font-size:12px; color:#ccc;">Tap below to checkout</span></div>""", unsafe_allow_html=True)
        for k,v in st.session_state.cart.items():
            price = next(p["price"] for p in PRODUCTS if p["name"]==k)
            st.markdown(f"- {k} x{v} = ₦{price*v:,}")
        area = st.selectbox("📍 Delivery Area:", list(FEES.keys()))
        fee = FEES[area]
        st.markdown(f"Delivery: ₦{fee:,} | **Grand Total: ₦{total+fee:,}**")
        name = st.text_input("Full Name")
        phone = st.text_input("Phone")
        address = st.text_area("Address + Landmark")
        note = st.text_input("Note to rider / shop (optional) e.g. Call on arrival")
        pay = st.radio("Payment:", ["Pay on Delivery (Cash)", "Transfer on Delivery"], horizontal=True)
        if st.button("✅ Place Order → Get WhatsApp Link", type="primary"):
            if not name or not phone or not address: st.error("Fill name, phone, address")
            else:
                code = str(random.randint(1000,9999)); st.session_state.last_code = code
                items_str = "; ".join([f"{k} x{v}" for k,v in st.session_state.cart.items()])
                save_order({"code": code, "name": name, "phone": phone, "address": address, "area": area, "items": items_str, "total": str(total+fee), "status": "New", "time": datetime.now().strftime("%H:%M %d/%m")})
                lines = [f"NEW LI-M ORDER #{code}", f"Name: {name}", f"Phone: {phone}", f"Address: {address}", f"Area: {area} Fee ₦{fee:,} Pay: {pay} Note: {note}", "", "ITEMS:"]
                for k,v in st.session_state.cart.items():
                    pr = next(p["price"] for p in PRODUCTS if p["name"]==k)
                    lines.append(f"- {k} x{v} = ₦{pr*v:,}")
                lines.append(f"TOTAL ₦{total+fee:,} CODE {code}")
                msg = urllib.parse.quote("\n".join(lines))
                st.success(f"✅ Order #{code} Placed!")
                st.markdown(f"[📲 Send Order On WhatsApp](https://wa.me/{WHATSAPP}?text={msg})")
                st.session_state.cart = {}
        if st.button("Clear Basket"):
            st.session_state.cart = {}; st.rerun()
    else:
        st.info("🧺 Basket empty - Tap ➕ Add on any product")

    st.markdown("""<div style="background:#111; color:white; padding:18px; border-radius:12px; margin-top:16px;"><b>Li.m Supermarket</b><p style="color:#ccc; font-size:12px;">Km 3, Gasline Bus-stop, Ijoko Road, Sango Ota<br>0703 732 0393 | Mon-Sun 8AM-9PM | @limsupermarket1</p></div>""", unsafe_allow_html=True)

elif menu == "📦 Track":
    st.markdown("""<div style="background:#111; padding:20px; border-radius:12px; text-align:center;"><h1 style="color:white !important;">📦 Track Order</h1><p style="color:#C9A227;">Chowdeck-style timeline</p></div>""", unsafe_allow_html=True)
    track = st.text_input("Enter Code")
    if st.button("Track"):
        found = [o for o in load_orders() if o["code"]==track]
        if found:
            o = found[0]
            st.markdown(f"### Order #{o['code']} - **{o['status']}**")
            steps = ["New","Preparing","Ready for Rider","Out for Delivery","Delivered"]
            for s in steps:
                icon = "✅" if steps.index(s) <= steps.index(o["status"]) else "⚪"
                st.markdown(f"{icon} {s}")
            st.markdown(f"**{o['name']}** | {o['address']} | **₦{o['total']}**")
        else: st.error("Code not found")

elif menu == "🧑‍🍳 Staff":
    st.markdown("""<div style="background:#111; padding:20px; border-radius:12px; text-align:center;"><h1 style="color:white !important;">🧑‍🍳 STAFF</h1><p style="color:#C9A227;">PIN 1234</p></div>""", unsafe_allow_html=True)
    pin = st.text_input("PIN:", type="password")
    if pin=="1234":
        orders = load_orders()
        st.markdown(f"**Total Orders: {len(orders)}**")
        for o in reversed(orders):
            st.markdown(f"""<div style="background:white; padding:12px; border-radius:12px; margin-top:8px;"><b>#{o['code']} - {o['status']}</b><br>{o['name']} - {o['phone']}<br>{o['address']} ({o['area']})<br>{o['items']}<br><b>₦{o['total']}</b></div>""", unsafe_allow_html=True)
            c1,c2,c3 = st.columns(3)
            with c1:
                if st.button(f"Prep {o['code']}", key=f"p_{o['code']}"): update_status(o['code'],"Preparing"); st.rerun()
            with c2:
                if st.button(f"Ready {o['code']}", key=f"r_{o['code']}"): update_status(o['code'],"Ready for Rider"); st.rerun()
            with c3:
                if st.button(f"Out {o['code']}", key=f"o_{o['code']}"): update_status(o['code'],"Out for Delivery"); st.rerun()
    elif pin!="": st.error("Wrong PIN")
else:
    st.markdown("""<div style="background:#111; padding:20px; border-radius:12px; text-align:center;"><h1 style="color:white !important;">🏍️ RIDER</h1><p style="color:#C9A227;">PIN 4321</p></div>""", unsafe_allow_html=True)
    pin2 = st.text_input("PIN:", type="password")
    if pin2=="4321":
        active = [o for o in load_orders() if o["status"] in ["Ready for Rider","Out for Delivery"]]
        for o in active:
            st.markdown(f"""<div style="background:white; padding:12px; border-radius:12px; margin-top:8px;"><b>#{o['code']} - {o['status']}</b><br>{o['name']} - {o['phone']}<br>{o['address']}<br>{o['items']} - ₦{o['total']}</div>""", unsafe_allow_html=True)
            if st.button(f"Pick Up {o['code']}", key=f"pk_{o['code']}"): update_status(o['code'],"Out for Delivery"); st.rerun()
        code_in = st.text_input("Customer Code:")
        if st.button("Confirm Delivered"):
            if any(o["code"]==code_in for o in load_orders()): update_status(code_in,"Delivered"); st.success("Delivered!"); st.balloons()
            else: st.error("Wrong code")
    elif pin2!="": st.error("Wrong PIN")
