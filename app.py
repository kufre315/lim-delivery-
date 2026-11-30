import streamlit as st
import urllib.parse

st.set_page_config(page_title="LI-M Delivery - Sango Ota", page_icon="🛒", layout="wide")

# --- LI-M REAL COLORS from limonlinestore.com ---
# RED #C1272D, BLACK #111111, CREAM #FAF6EF, GOLD #C9A227, WHITE

st.markdown("""
<style>
[data-testid="stAppViewContainer"] { background-color: #FAF6EF !important; }
[data-testid="stHeader"] { background-color: #FAF6EF !important; }
.stButton > button { background-color: #C1272D !important; color: white !important; border-radius: 8px !important; border: none !important; font-weight: bold !important; padding: 10px 18px !important; }
.stButton > button:hover { background-color: #111111 !important; color: white !important; }
div[data-testid="stRadio"] { background-color: #111111 !important; padding: 12px; border-radius: 10px; }
div[data-testid="stRadio"] label { color: white !important; font-weight: bold !important; }
h1, h2, h3 { color: #111111 !important; }
</style>
""", unsafe_allow_html=True)

WHATSAPP = "2349017808104"  # LI-M real WhatsApp from site: 0703 732 0393
FEES = {"Ijoko": 500, "Sango Ota": 800, "Ota": 1200, "Ifo": 1500, "Other": 2000}

PRODUCTS = [
    # Groceries - from their shelves
    {"name": "Nasco Cornflakes 500g", "price": 5180, "old": 5990, "dept": "Supermarket", "emoji": "🥣", "tag": "SALE"},
    {"name": "Rice 50kg - Mama Gold", "price": 95000, "old": 97000, "dept": "Supermarket", "emoji": "🍚", "tag": "BESTSELLER"},
    {"name": "Indomie Super Pack x5", "price": 4500, "old": 0, "dept": "Supermarket", "emoji": "🍜", "tag": ""},
    {"name": "Enchanteur Body Lotion Rose Oud 500ml", "price": 8400, "old": 0, "dept": "Beauty", "emoji": "🧴", "tag": "NEW"},
    # Bakery / Eatery
    {"name": "Fresh Agege Bread", "price": 2500, "old": 0, "dept": "Bakery", "emoji": "🍞", "tag": ""},
    {"name": "Meat Pie (Fresh)", "price": 1500, "old": 0, "dept": "Bakery", "emoji": "🥧", "tag": ""},
    {"name": "Jollof Rice + Chicken", "price": 4500, "old": 0, "dept": "Eatery", "emoji": "🍗", "tag": "HOT"},
    {"name": "Pepper Soup + Catfish", "price": 5500, "old": 0, "dept": "Eatery", "emoji": "🍲", "tag": ""},
    # Pharmacy
    {"name": "Paracetamol x10", "price": 1200, "old": 0, "dept": "Pharmacy", "emoji": "💊", "tag": ""},
    {"name": "Vitamin C 1000mg", "price": 3500, "old": 0, "dept": "Pharmacy", "emoji": "💊", "tag": ""},
    # Electronics
    {"name": "Sandwich Maker 5-in-1 Binatone", "price": 17500, "old": 0, "dept": "Electronics", "emoji": "🥪", "tag": ""},
    {"name": "Standing Fan - Ox", "price": 45000, "old": 0, "dept": "Electronics", "emoji": "🌀", "tag": ""},
    {"name": "Electric Kettle 1.8L", "price": 18000, "old": 0, "dept": "Electronics", "emoji": "⚡", "tag": ""},
    # Home & Furniture
    {"name": "Storage Box Set - Prime Lock Large", "price": 6400, "old": 0, "dept": "Home & Furniture", "emoji": "📦", "tag": ""},
    {"name": "Cutlery Set 22-piece", "price": 22500, "old": 0, "dept": "Home & Furniture", "emoji": "🍴", "tag": ""},
    {"name": "3-Seater Sofa", "price": 185000, "old": 0, "dept": "Home & Furniture", "emoji": "🛋️", "tag": ""},
    {"name": "Plastic Chair", "price": 12000, "old": 0, "dept": "Home & Furniture", "emoji": "🪑", "tag": ""},
    {"name": "Hair Oil - Mega Growth", "price": 6500, "old": 0, "dept": "Beauty", "emoji": "💇‍♀️", "tag": ""},
]

if "cart" not in st.session_state:
    st.session_state.cart = []

menu = st.radio("Go to:", ["🛒 Shop / Delivery", "🧑‍🍳 Staff", "🏍️ Rider"], horizontal=True, label_visibility="collapsed")

if menu == "🛒 Shop / Delivery":
    # TOP BAR - like website: Logo + Shop Now
    st.markdown("""
    <div style="background-color:white; padding:12px 16px; border-radius:10px; display:flex; justify-content:space-between; align-items:center; border-bottom:3px solid #C1272D;">
        <div><span style="font-size:26px; font-weight:900; color:#C1272D;">L<span style="color:#C9A227;">i</span>.m</span> <span style="font-weight:700; font-size:18px;">Supermarket</span></div>
        <div style="background-color:#C1272D; color:white; padding:8px 16px; border-radius:8px; font-weight:bold;">Shop Now</div>
    </div>
    """, unsafe_allow_html=True)

    # HERO - like website hero
    st.markdown("""
    <div style="background-color:#111111; padding:28px 20px; border-radius:14px; margin-top:12px;">
        <p style="color:#C9A227; letter-spacing:2px; font-weight:bold; font-size:12px; margin:0;">SANGO OTA'S ONE-STOP STORE</p>
        <h1 style="color:white !important; font-size:34px; line-height:1.1; margin:8px 0;">Quality You Deserve,<br>Service You Can Trust</h1>
        <p style="color:#E8E8E8; font-size:15px;">Groceries, bakery, pharmacy, electronics and more — all under one roof at LI-M Supermarket. Now delivered to your door.</p>
        <div style="background-color:#C1272D; color:white; padding:12px; border-radius:8px; text-align:center; font-weight:bold; margin-top:12px;">🛒 Shop Now &nbsp; → &nbsp; Delivered in 45-90 mins</div>
    </div>
    """, unsafe_allow_html=True)

    # TRUST BAR - black like website
    st.markdown("""
    <div style="background-color:#111111; padding:16px; border-radius:10px; margin-top:10px; color:white;">
        <div style="display:flex; justify-content:space-between; text-align:left;">
            <div style="width:48%;"><b>Fresh Stock, Daily</b><br><span style="font-size:12px; color:#ccc;">Shelves restocked every day</span></div>
            <div style="width:48%;"><b>Fair, Honest Pricing</b><br><span style="font-size:12px; color:#ccc;">Shelf price honoured at the till</span></div>
        </div>
        <div style="display:flex; justify-content:space-between; margin-top:12px;">
            <div style="width:48%;"><b>Order On WhatsApp</b><br><span style="font-size:12px; color:#ccc;">Message us, we confirm & hold it</span></div>
            <div style="width:48%;"><b>One Trusted Location</b><br><span style="font-size:12px; color:#ccc;">Ijoko Road, Sango Ota</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # STATS - like website: 2023 / 6+ / 1 / 1000s
    st.markdown("""
    <div style="background-color:white; padding:16px; border-radius:10px; margin-top:10px; text-align:center; border:1px solid #eee;">
        <div style="display:flex; justify-content:space-between;">
            <div><div style="color:#C1272D; font-size:22px; font-weight:900;">2023</div><div style="font-size:10px; letter-spacing:1px;">ESTABLISHED</div></div>
            <div><div style="color:#C1272D; font-size:22px; font-weight:900;">6+</div><div style="font-size:10px; letter-spacing:1px;">DEPARTMENTS</div></div>
            <div><div style="color:#C1272D; font-size:22px; font-weight:900;">1</div><div style="font-size:10px; letter-spacing:1px;">ONE-STOP LOCATION</div></div>
            <div><div style="color:#C1272D; font-size:22px; font-weight:900;">1000s</div><div style="font-size:10px; letter-spacing:1px;">HAPPY CUSTOMERS</div></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<p style='color:#C1272D; letter-spacing:2px; font-weight:bold; font-size:12px; margin-top:18px;'>— WHAT WE OFFER</p><h2 style='margin:0;'>Our Services</h2><p>Six departments, one roof, one trip. Now one delivery.</p>", unsafe_allow_html=True)

    # DEPARTMENTS - cards like website
    depts = ["All", "Supermarket", "Bakery", "Eatery", "Pharmacy", "Electronics", "Home & Furniture", "Beauty"]
    dept = st.selectbox("Choose Department:", depts)
    search = st.text_input("🔍 Search products... e.g. cornflakes, bread, fan", "")

    st.markdown("<p style='color:#C1272D; letter-spacing:2px; font-weight:bold; font-size:12px; margin-top:10px;'>— SHOP NOW</p><h2 style='margin:0;'>New Arrivals & Bestsellers</h2><p>A taste of what's on our shelves this week.</p>", unsafe_allow_html=True)

    for p in PRODUCTS:
        if dept != "All" and p["dept"] != dept:
            continue
        if search and search.lower() not in p["name"].lower():
            continue
        tag_html = f"<span style='background:#C1272D; color:white; padding:2px 8px; border-radius:12px; font-size:11px; font-weight:bold;'>{p['tag']}</span>" if p["tag"] else ""
        old_html = f"<span style='text-decoration:line-through; color:#999; font-size:13px;'> ₦{p['old']:,}</span>" if p["old"] else ""
        st.markdown(f"""
        <div style="background:white; padding:14px; border-radius:12px; margin-bottom:10px; border:1px solid #eee;">
            <div style="display:flex; justify-content:space-between;"><span style="font-size:32px;">{p['emoji']}</span><span>{tag_html}</span></div>
            <b style="font-size:16px;">{p['name']}</b><br>
            <span style="color:#666; font-size:13px;">{p['dept']}</span><br>
            <span style="color:#C1272D; font-weight:900; font-size:18px;">₦{p['price']:,}</span>{old_html}
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"+ List  -  {p['name']}", key=f"add_{p['name']}"):
            st.session_state.cart.append(p)
            st.success(f"Added {p['name']} to list")

    # BASKET + CHECKOUT - DELIVERY LAYOUT
    st.markdown("---")
    st.markdown("### 🧺 Your List / Basket")
    total = sum(i["price"] for i in st.session_state.cart)
    if not st.session_state.cart:
        st.info("Your list is empty. Tap '+ List' on products above.")
    for item in st.session_state.cart:
        st.markdown(f"- {item['emoji']} {item['name']} - ₦{item['price']:,}")

    if st.session_state.cart:
        st.markdown(f"**Items Total: ₦{total:,}**")
        area = st.selectbox("Delivery Area:", list(FEES.keys()))
        fee = FEES[area]
        st.markdown(f"Delivery Fee ({area}): **₦{fee:,}**")
        st.markdown(f"### Grand Total: ₦{total+fee:,}")
        name = st.text_input("Your Full Name")
        phone = st.text_input("Your Phone e.g. 0803...")
        address = st.text_area("Delivery Address - house no, street, landmark")
        if st.button("✅ Order On WhatsApp →", type="primary"):
            if not name or not phone or not address:
                st.error("Please fill name, phone and address")
            else:
                lines = [f"NEW LI-M ORDER - {name}", f"Phone: {phone}", f"Address: {address}", f"Area: {area} (Fee ₦{fee:,})", "", "ITEMS:"]
                for it in st.session_state.cart:
                    lines.append(f"- {it['name']} - ₦{it['price']:,}")
                lines.append(f"")
                lines.append(f"Items: ₦{total:,} + Delivery ₦{fee:,} = TOTAL ₦{total+fee:,}")
                msg = urllib.parse.quote("\n".join(lines))
                st.markdown(f"[📲 Click Here To Send Order On WhatsApp](https://wa.me/{WHATSAPP}?text={msg})")
                st.success("Tap the green WhatsApp link above to send!")
        if st.button("Clear Basket"):
            st.session_state.cart = []
            st.rerun()

    # WHY CHOOSE + FOOTER - like website
    st.markdown("""
    <div style="background:white; padding:18px; border-radius:12px; margin-top:20px;">
        <p style="color:#C1272D; letter-spacing:2px; font-size:12px; font-weight:bold; margin:0;">— WHY SHOP WITH US</p>
        <h3 style="margin:4px 0;">Why Choose LI-M</h3>
        <p><b>01 Everything In One Trip</b><br>Groceries, bakery, pharmacy and more — no need to drive across town.</p>
        <p><b>02 Fair Pricing</b><br>Clearly marked shelf prices in Naira, honoured at the till.</p>
        <p><b>03 Friendly Staff</b><br>Our team knows the shelves and is always ready to help.</p>
        <p><b>04 Easy To Reach</b><br>Right along Ijoko Road, Sango Ota — with parking out front.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:#111111; color:white; padding:20px; border-radius:12px; margin-top:12px;">
        <h3 style="color:white !important;">Li.m Supermarket</h3>
        <p style="color:#ccc; font-size:13px;">Your one-stop supermarket in Sango Ota — groceries, bakery, restaurant, pharmacy, electronics, furniture, home & fashion accessories, all in one place.</p>
        <p style="color:#C9A227; letter-spacing:1px; font-weight:bold; font-size:12px;">GET IN TOUCH</p>
        <p style="font-size:13px;">Km 3, Gasline Bus-stop, Ijoko Road, Sango Ota, Ogun State<br>0703 732 0393 / 0810 604 9245<br>Mon-Sun: 8:00AM - 9:00PM<br>@limsupermarket1 on Instagram & TikTok</p>
        <p style="font-size:11px; color:#888;">© 2026 LI-M Stores Nig. Ltd. All Rights Reserved. Sango Ota, Ogun State</p>
    </div>
    """, unsafe_allow_html=True)

elif menu == "🧑‍🍳 Staff":
    st.markdown("""<div style="background:#111111; padding:20px; border-radius:12px; text-align:center;"><h1 style="color:white !important;">🧑‍🍳 LI-M STAFF</h1><p style="color:#C9A227;">Staff Portal</p></div>""", unsafe_allow_html=True)
    pin = st.text_input("Enter Staff PIN:", type="password")
    if pin == "1234":
        st.success("Welcome Staff!")
        st.info("Orders will appear here after customer orders on WhatsApp - Step 4")
    elif pin != "":
        st.error("Wrong PIN")

else:
    st.markdown("""<div style="background:#111111; padding:20px; border-radius:12px; text-align:center;"><h1 style="color:white !important;">🏍️ LI-M RIDER</h1><p style="color:#C9A227;">Rider Portal</p></div>""", unsafe_allow_html=True)
    pin2 = st.text_input("Enter Rider PIN:", type="password")
    if pin2 == "4321":
        st.success("Welcome Rider!")
        st.info("Deliveries will appear here - Step 4")
        code = st.text_input("4-digit code from customer:")
        if st.button("Confirm Delivery"):
            st.success(f"Delivery {code} Confirmed!")
    elif pin2 != "":
        st.error("Wrong PIN")
