import streamlit as st
import urllib.parse, random, os, csv
from datetime import datetime

st.set_page_config(page_title="LI-M Delivery", page_icon="🛒", layout="wide")

st.markdown("""
<style>
[data-testid="stAppViewContainer"] { background-color: #FAF6EF !important; }
[data-testid="stHeader"] { background-color: #FAF6EF !important; }
.stButton > button { background-color: #C1272D !important; color: white !important; border-radius: 20px !important; border: none !important; font-weight: bold !important; }
div[data-testid="stRadio"] { background-color: #111111 !important; padding: 10px; border-radius: 12px; }
div[data-testid="stRadio"] label { color: white !important; font-weight: bold !important; }
a { color: #C1272D !important; font-weight: bold; text-decoration: none !important; }
</style>
""", unsafe_allow_html=True)

WHATSAPP = "2347037320393"
FEES = {"Ijoko": 500, "Sango Ota": 800, "Ota": 1200, "Ifo": 1500, "Other": 2000}
ORDERS_FILE = "orders.csv"

PRODUCTS = [
    {"id": "cornflakes", "name": "Nasco Cornflakes 500g", "price": 5180, "old": 5990, "dept": "Supermarket", "emoji": "🥣", "desc": "Crunchy breakfast, 500g pack. Best with cold milk. Family favourite.", "tag": "SALE"},
    {"id": "rice50", "name": "Rice 50kg - Mama Gold", "price": 95000, "old": 97000, "dept": "Supermarket", "emoji": "🍚", "desc": "Premium long grain, 50kg bag. Stone-free, cooks fluffy.", "tag": "BESTSELLER"},
    {"id": "indomie", "name": "Indomie Super Pack x5", "price": 4500, "old": 0, "dept": "Supermarket", "emoji": "🍜", "desc": "Chicken flavour, pack of 5. Quick 3-min meal.", "tag": ""},
    {"id": "lotion", "name": "Enchanteur Lotion 500ml", "price": 8400, "old": 0, "dept": "Beauty", "emoji": "🧴", "desc": "Rose Oud, soft skin, long lasting fragrance.", "tag": "NEW"},
    {"id": "bread", "name": "Fresh Agege Bread", "price": 2500, "old": 0, "dept": "Bakery", "emoji": "🍞", "desc": "Baked today, soft & fresh. Best with tea, beans or akara.", "tag": ""},
    {"id": "meatpie", "name": "Meat Pie (Fresh)", "price": 1500, "old": 0, "dept": "Bakery", "emoji": "🥧", "desc": "Hot, flaky, beef filling. Baked fresh daily.", "tag": ""},
    {"id": "jollof", "name": "Jollof Rice + Chicken", "price": 4500, "old": 0, "dept": "Eatery", "emoji": "🍗", "desc": "Smoky party jollof + 1 big chicken. Served hot.", "tag": "HOT"},
    {"id": "peppersoup", "name": "Pepper Soup + Catfish", "price": 5500, "old": 0, "dept": "Eatery", "emoji": "🍲", "desc": "Spicy, fresh catfish. Good for cold weather.", "tag": ""},
    {"id": "para", "name": "Paracetamol x10", "price": 1200, "old": 0, "dept": "Pharmacy", "emoji": "💊", "desc": "Pain relief, 10 tablets. For headache & fever.", "tag": ""},
    {"id": "vitc", "name": "Vitamin C 1000mg", "price": 3500, "old": 0, "dept": "Pharmacy", "emoji": "💊", "desc": "Immunity boost, 1000mg.", "tag": ""},
    {"id": "sandwich", "name": "Sandwich Maker Binatone", "price": 17500, "old": 0, "dept": "Electronics", "emoji": "🥪", "desc": "5-in-1, non-stick, easy clean.", "tag": ""},
    {"id": "fan", "name": "Standing Fan - Ox", "price": 45000, "old": 0, "dept": "Electronics", "emoji": "🌀", "desc": "18 inch, 3 speed, quiet, strong wind.", "tag": ""},
    {"id": "kettle", "name": "Electric Kettle 1.8L", "price": 18000, "old": 0, "dept": "Electronics", "emoji": "⚡", "desc": "Fast boil, auto off, 1.8L.", "tag": ""},
    {"id": "box", "name": "Storage Box - Prime Lock", "price": 6400, "old": 0, "dept": "Home & Furniture", "emoji": "📦", "desc": "Large, airtight, stackable.", "tag": ""},
    {"id": "cutlery", "name": "Cutlery Set 22-pc", "price": 22500, "old": 0, "dept": "Home & Furniture", "emoji": "🍴", "desc": "Stainless steel, 22 pieces.", "tag": ""},
    {"id": "sofa", "name": "3-Seater Sofa", "price": 185000, "old": 0, "dept": "Home & Furniture", "emoji": "🛋️", "desc": "Comfort, modern grey, strong frame.", "tag": ""},
    {"id": "chair", "name": "Plastic Chair", "price": 12000, "old": 0, "dept": "Home & Furniture", "emoji": "🪑", "desc": "Strong, stackable, easy clean.", "tag": ""},
    {"id": "hairoil", "name": "Hair Oil - Mega Growth", "price": 6500, "old": 0, "dept": "Beauty", "emoji": "💇‍♀️", "desc": "Growth & shine, for all hair types.", "tag": ""},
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

# --- LINKS INSIDE LINK: Read URL ---
qp = st.query_params
page = qp.get("page", "home")
dept_param = qp.get("dept", "All")
prod_param = qp.get("product", "")
track_param = qp.get("code", "")

def link(page_name, dept="All", product="", code=""):
    q = f"?page={page_name}"
    if dept != "All": q += f"&dept={urllib.parse.quote(dept)}"
    if product: q += f"&product={product}"
    if code: q += f"&code={code}"
    return q

# --- TOP NAV - LINKS INSIDE LINK ---
st.markdown(f"""
<div style="background:white; padding:10px; border-radius:12px; border-bottom:3px solid #C1272D; text-align:center;">
<a href="{link('home')}">🏠 Home</a> &nbsp;|&nbsp;
<a href="{link('dept', dept='Supermarket')}">🛒 Supermarket</a> &nbsp;|&nbsp;
<a href="{link('dept', dept='Bakery')}">🍞 Bakery</a> &nbsp;|&nbsp;
<a href="{link('dept', dept='Eatery')}">🍗 Eatery</a> &nbsp;|&nbsp;
<a href="{link('dept', dept='Pharmacy')}">💊 Pharmacy</a> &nbsp;|&nbsp;
<a href="{link('dept', dept='Electronics')}">⚡ Electronics</a>
<br>
<a href="{link('promo')}">🔥 Promo</a> &nbsp;|&nbsp;
<a href="{link('basket')}">🧺 Basket ({sum(st.session_state.cart.values())})</a> &nbsp;|&nbsp;
<a href="{link('track')}">📦 Track Order</a> &nbsp;|&nbsp;
<a href="{link('staff')}">🧑‍🍳 Staff</a> &nbsp;|&nbsp;
<a href="{link('rider')}">🏍️ Rider</a>
</div>
""", unsafe_allow_html=True)

# ========== HOME ==========
if page == "home":
    st.markdown("""<div style="background:white; padding:12px; border-radius:12px; margin-top:10px;"><span style="font-size:24px; font-weight:900; color:#C1272D;">L<span style="color:#C9A227;">i</span>.m</span> <span style="font-size:13px;">| 📍 Deliver to: <b>Sango Ota</b></span></div>""", unsafe_allow_html=True)
    st.markdown(f"""<a href="{link('promo')}"><div style="background:#C1272D; padding:20px; border-radius:16px; margin-top:12px; color:white;"><p style="color:#FFD700; font-weight:bold; font-size:12px; margin:0;">🔥 TODAY ONLY - TAP TO SEE PROMO →</p><h2 style="color:white !important; margin:4px 0;">Buy 2 Bread, Get 1 Meat Pie FREE</h2><p style="margin:0;">+ Rice 50kg - Save ₦2,000</p></div></a>""", unsafe_allow_html=True)
    st.markdown("### 🏪 Shop By Department - Tap a Department")
    for d in ["Supermarket","Bakery","Eatery","Pharmacy","Electronics","Home & Furniture","Beauty"]:
        emoji = next((p["emoji"] for p in PRODUCTS if p["dept"]==d), "🛒")
        count = len([p for p in PRODUCTS if p["dept"]==d])
        st.markdown(f"""<a href="{link('dept', dept=d)}"><div style="background:white; padding:14px; border-radius:14px; margin-bottom:8px; border:1px solid #eee;"><b>{emoji} {d}</b> - {count} items → <span style="color:#C1272D;">Open →</span></div></a>""", unsafe_allow_html=True)
    st.markdown("### 🔥 Popular Near You - Tap Product for Detail")
    for p in PRODUCTS[:6]:
        st.markdown(f"""<a href="{link('product', product=p['id'])}"><div style="background:white; padding:12px; border-radius:14px; margin-bottom:8px;"><span style="font-size:28px;">{p['emoji']}</span> <b>{p['name']}</b><br><span style="color:#C1272D; font-weight:900;">₦{p['price']:,}</span> - {p['dept']} - <span style="color:#C1272D;">View →</span></div></a>""", unsafe_allow_html=True)

# ========== DEPARTMENT PAGE ==========
elif page == "dept":
    st.markdown(f"### {dept_param} Department")
    st.markdown(f"""<a href="{link('home')}">← Back to Home</a>""", unsafe_allow_html=True)
    search = st.text_input("Search in this department...")
    for p in PRODUCTS:
        if p["dept"] != dept_param: continue
        if search and search.lower() not in p["name"].lower(): continue
        qty = st.session_state.cart.get(p["name"], 0)
        st.markdown(f"""<a href="{link('product', product=p['id'])}"><div style="background:white; padding:12px; border-radius:14px; margin-bottom:6px;"><span style="font-size:28px;">{p['emoji']}</span> <b>{p['name']}</b><br><span style="color:#666; font-size:12px;">{p['desc'][:60]}...</span><br><span style="color:#C1272D; font-weight:900;">₦{p['price']:,}</span> - View Detail →</div></a>""", unsafe_allow_html=True)
        if qty == 0:
            if st.button(f"➕ Add {p['name']}", key=f"add_{p['id']}"):
                st.session_state.cart[p["name"]] = 1; st.rerun()
        else:
            c1,c2,c3 = st.columns(3)
            with c1:
                if st.button("➖", key=f"m_{p['id']}"):
                    st.session_state.cart[p["name"]] = qty-1
                    if st.session_state.cart[p["name"]] <=0: del st.session_state.cart[p["name"]]
                    st.rerun()
            with c2: st.markdown(f"<b>{qty} in basket</b>", unsafe_allow_html=True)
            with c3:
                if st.button("➕", key=f"p_{p['id']}"):
                    st.session_state.cart[p["name"]] = qty+1; st.rerun()
    st.markdown(f"""<a href="{link('basket')}"><div style="background:#111; color:white; padding:14px; border-radius:14px; text-align:center; margin-top:12px;">🧺 Go to Basket ({sum(st.session_state.cart.values())} items) →</div></a>""", unsafe_allow_html=True)

# ========== PRODUCT DETAIL PAGE ==========
elif page == "product":
    p = next((x for x in PRODUCTS if x["id"]==prod_param), None)
    if not p:
        st.error("Product not found"); st.markdown(f"<a href='{link('home')}'>← Home</a>", unsafe_allow_html=True)
    else:
        st.markdown(f"""<a href="{link('dept', dept=p['dept'])}">← Back to {p['dept']}</a>""", unsafe_allow_html=True)
        st.markdown(f"""<div style="background:white; padding:20px; border-radius:16px; margin-top:10px; text-align:center;"><div style="font-size:80px;">{p['emoji']}</div><h2>{p['name']}</h2><p style="color:#666;">{p['desc']}</p><p style="color:#C1272D; font-size:24px; font-weight:900;">₦{p['price']:,}</p><p>Department: {p['dept']} | ⭐ 4.8 | 🕐 30-45 mins</p></div>""", unsafe_allow_html=True)
        # Shareable link for this product
        st.markdown(f"**Share this product:** Copy link - `li-mdeliveries.streamlit.app{link('product', product=p['id'])}`")
        if st.button(f"➕ Add {p['name']} to Basket", type="primary"):
            st.session_state.cart[p["name"]] = st.session_state.cart.get(p["name"], 0)+1
            st.success("Added!")
        st.markdown(f"""<a href="{link('basket')}"><div style="background:#111; color:white; padding:14px; border-radius:14px; text-align:center; margin-top:10px;">🧺 View Basket →</div></a>""", unsafe_allow_html=True)
        st.markdown("### You May Also Like")
        for other in [x for x in PRODUCTS if x["dept"]==p["dept"] and x["id"]!=p["id"]][:3]:
            st.markdown(f"""<a href="{link('product', product=other['id'])}"><div style="background:white; padding:10px; border-radius:12px; margin-bottom:6px;">{other['emoji']} <b>{other['name']}</b> - ₦{other['price']:,} →</div></a>""", unsafe_allow_html=True)

# ========== PROMO PAGE ==========
elif page == "promo":
    st.markdown("### 🔥 LI-M Promos")
    st.markdown(f"<a href='{link('home')}'>← Home</a>", unsafe_allow_html=True)
    st.markdown("""<div style="background:#C1272D; color:white; padding:20px; border-radius:16px; margin-top:10px;"><h2 style="color:white !important;">Buy 2 Bread, Get 1 Meat Pie FREE</h2><p>Add 2 Bread + 1 Meat Pie to basket, we give pie free on delivery. Show this page.</p></div>""", unsafe_allow_html=True)
    st.markdown("""<div style="background:white; padding:16px; border-radius:14px; margin-top:10px;"><h3>Rice 50kg - Save ₦2,000</h3><p>Was ₦97,000 - Now ₦95,000</p></div>""", unsafe_allow_html=True)
    st.markdown(f"""<a href="{link('dept', dept='Bakery')}"><div style="background:#111; color:white; padding:14px; border-radius:14px; text-align:center; margin-top:10px;">🍞 Shop Bakery Promo →</div></a>""", unsafe_allow_html=True)

# ========== BASKET / CHECKOUT ==========
elif page == "basket":
    st.markdown("### 🧺 Your Basket")
    st.markdown(f"<a href='{link('home')}'>← Continue Shopping</a>", unsafe_allow_html=True)
    if not st.session_state.cart:
        st.info("Basket empty. Go to Home and add items.")
    else:
        total = sum(next(p["price"] for p in PRODUCTS if p["name"]==k)*v for k,v in st.session_state.cart.items())
        for k,v in st.session_state.cart.items():
            pr = next(p["price"] for p in PRODUCTS if p["name"]==k)
            pid = next(p["id"] for p in PRODUCTS if p["name"]==k)
            st.markdown(f"- <a href='{link('product', product=pid)}'>{k}</a> x{v} = ₦{pr*v:,}", unsafe_allow_html=True)
            if st.button(f"Remove {k}", key=f"rem_{pid}"):
                del st.session_state.cart[k]; st.rerun()
        area = st.selectbox("Delivery Area:", list(FEES.keys()))
        fee = FEES[area]
        st.markdown(f"Items: ₦{total:,} + Delivery ₦{fee:,} = **Grand Total: ₦{total+fee:,}**")
        name = st.text_input("Full Name"); phone = st.text_input("Phone"); address = st.text_area("Address + Landmark")
        note = st.text_input("Note (optional)")
        pay = st.radio("Payment:", ["Pay on Delivery (Cash)", "Transfer on Delivery"], horizontal=True)
        if st.button("✅ Place Order"):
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
                st.markdown(f"[📲 Send on WhatsApp](https://wa.me/{WHATSAPP}?text={msg})")
                st.markdown(f"""<a href="{link('track', code=code)}"><div style="background:#111; color:white; padding:12px; border-radius:12px; text-align:center; margin-top:10px;">📦 Track This Order →</div></a>""", unsafe_allow_html=True)
                st.session_state.cart = {}

# ========== TRACK ==========
elif page == "track":
    st.markdown("### 📦 Track Order")
    st.markdown(f"<a href='{link('home')}'>← Home</a>", unsafe_allow_html=True)
    track_code = st.text_input("Enter Code", value=track_param if track_param else (st.session_state.last_code or ""))
    if st.button("Track Order") or track_code:
        found = [o for o in load_orders() if o["code"]==track_code]
        if found:
            o = found[0]
            st.markdown(f"### Order #{o['code']} - **{o['status']}**")
            steps = ["New","Preparing","Ready for Rider","Out for Delivery","Delivered"]
            for s in steps:
                icon = "✅" if steps.index(s) <= steps.index(o["status"]) else "⚪"
                st.markdown(f"{icon} {s}")
            st.markdown(f"**{o['name']}** | {o['address']} | **₦{o['total']}**")
            st.markdown(f"Share tracking link: `?page=track&code={o['code']}`")
        elif track_code: st.error("Code not found")

# ========== STAFF ==========
elif page == "staff":
    st.markdown("### 🧑‍🍳 Staff - PIN 1234")
    pin = st.text_input("PIN:", type="password")
    if pin=="1234":
        orders = load_orders()
        st.markdown(f"**Total Orders: {len(orders)}**")
        for o in reversed(orders):
            st.markdown(f"""<div style="background:white; padding:12px; border-radius:12px; margin-top:8px;"><b>#{o['code']} - {o['status']}</b><br>{o['name']} - {o['phone']}<br>{o['address']} ({o['area']})<br>{o['items']}<br><b>₦{o['total']}</b> - <a href="{link('track', code=o['code'])}">View Tracking →</a></div>""", unsafe_allow_html=True)
            c1,c2,c3 = st.columns(3)
            with c1:
                if st.button(f"Prep {o['code']}", key=f"p_{o['code']}"): update_status(o['code'],"Preparing"); st.rerun()
            with c2:
                if st.button(f"Ready {o['code']}", key=f"r_{o['code']}"): update_status(o['code'],"Ready for Rider"); st.rerun()
            with c3:
                if st.button(f"Out {o['code']}", key=f"o_{o['code']}"): update_status(o['code'],"Out for Delivery"); st.rerun()
    elif pin!="": st.error("Wrong PIN")

# ========== RIDER ==========
elif page == "rider":
    st.markdown("### 🏍️ Rider - PIN 4321")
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

st.markdown("""<div style="background:#111; color:white; padding:16px; border-radius:12px; margin-top:20px; text-align:center;"><b>Li.m Supermarket</b><br><span style="font-size:12px; color:#ccc;">Km 3, Gasline, Ijoko Road, Sango Ota | 0703 732 0393 | Mon-Sun 8AM-9PM</span></div>""", unsafe_allow_html=True)
