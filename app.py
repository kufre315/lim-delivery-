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
img { border-radius: 14px !important; }
</style>
""", unsafe_allow_html=True)

WHATSAPP = "2347037320393"
FEES = {"Ijoko": 500, "Sango Ota": 800, "Ota": 1200, "Ifo": 1500, "Other": 2000}
ORDERS_FILE = "orders.csv"

# ========== OLD PRODUCTS - ALL - WITH OLD PRICE, TAG, EMOJI, DESC ==========
PRODUCTS = [
    {"id": "cornflakes", "name": "Nasco Cornflakes 500g", "price": 5180, "old": 5990, "dept": "Supermarket", "emoji": "🥣", "img": "https://images.unsplash.com/photo-1517684601621-7f5a1a0b1b0e?w=600&q=80", "desc": "Crunchy breakfast, 500g pack. Best with cold milk. Family favourite.", "tag": "SALE"},
    {"id": "rice50", "name": "Rice 50kg - Mama Gold", "price": 95000, "old": 97000, "dept": "Supermarket", "emoji": "🍚", "img": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=600&q=80", "desc": "Premium long grain, 50kg bag. Stone-free, cooks fluffy.", "tag": "BESTSELLER"},
    {"id": "indomie", "name": "Indomie Super Pack x5", "price": 4500, "old": 0, "dept": "Supermarket", "emoji": "🍜", "img": "https://images.unsplash.com/photo-1585032226651-759b368d7246?w=600&q=80", "desc": "Chicken flavour, pack of 5. Quick 3-min meal.", "tag": ""},
    {"id": "lotion", "name": "Enchanteur Lotion 500ml", "price": 8400, "old": 0, "dept": "Beauty", "emoji": "🧴", "img": "https://images.unsplash.com/photo-1556228720-195a672e8a03?w=600&q=80", "desc": "Rose Oud, soft skin, long lasting fragrance.", "tag": "NEW"},
    {"id": "bread", "name": "Fresh Agege Bread", "price": 2500, "old": 0, "dept": "Bakery", "emoji": "🍞", "img": "https://images.unsplash.com/photo-1509440159596-0249088772ff?w=600&q=80", "desc": "Baked today, soft & fresh. Best with tea, beans or akara.", "tag": ""},
    {"id": "meatpie", "name": "Meat Pie (Fresh)", "price": 1500, "old": 0, "dept": "Bakery", "emoji": "🥧", "img": "https://images.unsplash.com/photo-1601004890684-d8cbf643f5f4?w=600&q=80", "desc": "Hot, flaky, beef filling. Baked fresh daily.", "tag": ""},
    {"id": "jollof", "name": "Jollof Rice + Chicken", "price": 4500, "old": 0, "dept": "Eatery", "emoji": "🍗", "img": "https://images.unsplash.com/photo-1603360946369-dc9bb6258143?w=600&q=80", "desc": "Smoky party jollof + 1 big chicken. Served hot.", "tag": "HOT"},
    {"id": "peppersoup", "name": "Pepper Soup + Catfish", "price": 5500, "old": 0, "dept": "Eatery", "emoji": "🍲", "img": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=600&q=80", "desc": "Spicy, fresh catfish. Good for cold weather.", "tag": ""},
    {"id": "para", "name": "Paracetamol x10", "price": 1200, "old": 0, "dept": "Pharmacy", "emoji": "💊", "img": "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=600&q=80", "desc": "Pain relief, 10 tablets. For headache & fever.", "tag": ""},
    {"id": "vitc", "name": "Vitamin C 1000mg", "price": 3500, "old": 0, "dept": "Pharmacy", "emoji": "💊", "img": "https://images.unsplash.com/photo-1471864190281-a93a3070b6de?w=600&q=80", "desc": "Immunity boost, 1000mg.", "tag": ""},
    {"id": "sandwich", "name": "Sandwich Maker Binatone", "price": 17500, "old": 0, "dept": "Electronics", "emoji": "🥪", "img": "https://images.unsplash.com/photo-1521305916504-4a1121188589?w=600&q=80", "desc": "5-in-1, non-stick, easy clean.", "tag": ""},
    {"id": "fan", "name": "Standing Fan - Ox", "price": 45000, "old": 0, "dept": "Electronics", "emoji": "🌀", "img": "https://images.unsplash.com/photo-1565151443833-29bfb3e4d1e2?w=600&q=80", "desc": "18 inch, 3 speed, quiet, strong wind.", "tag": ""},
    {"id": "kettle", "name": "Electric Kettle 1.8L", "price": 18000, "old": 0, "dept": "Electronics", "emoji": "⚡", "img": "https://images.unsplash.com/photo-1594213114663-d94db9b17125?w=600&q=80", "desc": "Fast boil, auto off, 1.8L.", "tag": ""},
    {"id": "box", "name": "Storage Box - Prime Lock", "price": 6400, "old": 0, "dept": "Home & Furniture", "emoji": "📦", "img": "https://images.unsplash.com/photo-1595428774223-ef52624120d2?w=600&q=80", "desc": "Large, airtight, stackable.", "tag": ""},
    {"id": "cutlery", "name": "Cutlery Set 22-pc", "price": 22500, "old": 0, "dept": "Home & Furniture", "emoji": "🍴", "img": "https://images.unsplash.com/photo-1583394293214-28ded15ee548?w=600&q=80", "desc": "Stainless steel, 22 pieces.", "tag": ""},
    {"id": "sofa", "name": "3-Seater Sofa", "price": 185000, "old": 0, "dept": "Home & Furniture", "emoji": "🛋️", "img": "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=600&q=80", "desc": "Comfort, modern grey, strong frame.", "tag": ""},
    {"id": "chair", "name": "Plastic Chair", "price": 12000, "old": 0, "dept": "Home & Furniture", "emoji": "🪑", "img": "https://images.unsplash.com/photo-1503602642458-232111445657?w=600&q=80", "desc": "Strong, stackable, easy clean.", "tag": ""},
    {"id": "hairoil", "name": "Hair Oil - Mega Growth", "price": 6500, "old": 0, "dept": "Beauty", "emoji": "💇‍♀️", "img": "https://images.unsplash.com/photo-1522337660859-02fbefca4702?w=600&q=80", "desc": "Growth & shine, for all hair types.", "tag": ""},
]

# ========== FOOD MENU - ALL 90 ITEMS FROM VIDEO ==========
FOOD_PRODUCTS = [
    {"id": "f_5alive_big", "name": "5Alive Pulpy Drink Pet Big", "price": 1600, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=600&q=80"},
    {"id": "f_5alive_small", "name": "5Alive Pulpy Drink Pet Small", "price": 650, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=600&q=80"},
    {"id": "f_7up_small", "name": "7Up Pet Small", "price": 450, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1625772452859-1c03d5bf1137?w=600&q=80"},
    {"id": "f_american_cola", "name": "American Cola 60cl", "price": 400, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1554866585-cd94860890b7?w=600&q=80"},
    {"id": "f_amstel", "name": "Amstel Malta 33cl", "price": 750, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1535958636474-b021ee887b13?w=600&q=80"},
    {"id": "f_aquafina_big", "name": "Aquafina Water Big", "price": 550, "cat": "Drinks", "desc": "Chilled bottled water", "img": "https://images.unsplash.com/photo-1548839140-29a749e1cf4d?w=600&q=80"},
    {"id": "f_aquafina_small", "name": "Aquafina Water Small", "price": 300, "cat": "Drinks", "desc": "Chilled bottled water", "img": "https://images.unsplash.com/photo-1548839140-29a749e1cf4d?w=600&q=80"},
    {"id": "f_bigi_75", "name": "Bigi Table Water 75cl", "price": 250, "cat": "Drinks", "desc": "Chilled bottled water", "img": "https://images.unsplash.com/photo-1523362628745-0c100150b504?w=600&q=80"},
    {"id": "f_bigi_15", "name": "Bigi Water 1.5L", "price": 500, "cat": "Drinks", "desc": "Chilled bottled water", "img": "https://images.unsplash.com/photo-1523362628745-0c100150b504?w=600&q=80"},
    {"id": "f_chi_1l", "name": "Chi Exotic 1L", "price": 1850, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=600&q=80"},
    {"id": "f_chi_315", "name": "Chi Exotic 315ml Small", "price": 800, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=600&q=80"},
    {"id": "f_chi_500", "name": "Chi Exotic 500ml Medium", "price": 1000, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=600&q=80"},
    {"id": "f_chi_can", "name": "Chi Exotic Can 330ml", "price": 800, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1581636625402-29b2a704ef13?w=600&q=80"},
    {"id": "f_chivita100", "name": "Chivita 100% 1 Litre", "price": 2200, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=600&q=80"},
    {"id": "f_chivita_active", "name": "Chivita Active 1L", "price": 1850, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=600&q=80"},
    {"id": "f_chivita_zest1", "name": "Chivita Active Zest 1Ltr", "price": 1450, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=600&q=80"},
    {"id": "f_chivita_zest350", "name": "Chivita Active Zest 350ml Pet", "price": 650, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=600&q=80"},
    {"id": "f_chivita_zestcan", "name": "Chivita Active Zest Can", "price": 750, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1581636625402-29b2a704ef13?w=600&q=80"},
    {"id": "f_coke_big", "name": "Coca Cola Big 1Ltr", "price": 800, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1554866585-cd94860890b7?w=600&q=80"},
    {"id": "f_coke_pet", "name": "Coca Cola Pet", "price": 500, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1554866585-cd94860890b7?w=600&q=80"},
    {"id": "f_cway", "name": "Cway Water 75ml", "price": 300, "cat": "Drinks", "desc": "Chilled bottled water", "img": "https://images.unsplash.com/photo-1548839140-29a749e1cf4d?w=600&q=80"},
    {"id": "f_eva150", "name": "Eva Water 150cl", "price": 500, "cat": "Drinks", "desc": "Chilled bottled water", "img": "https://images.unsplash.com/photo-1548839140-29a749e1cf4d?w=600&q=80"},
    {"id": "f_eva75", "name": "Eva Water 75cl", "price": 350, "cat": "Drinks", "desc": "Chilled bottled water", "img": "https://images.unsplash.com/photo-1548839140-29a749e1cf4d?w=600&q=80"},
    {"id": "f_fanta_can", "name": "Fanta Can", "price": 500, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1581636625402-29b2a704ef13?w=600&q=80"},
    {"id": "f_fanta_big", "name": "Fanta Pet Big", "price": 800, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1624517452488-04869289c4ca?w=600&q=80"},
    {"id": "f_fanta_small", "name": "Fanta Pet Small", "price": 500, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1624517452488-04869289c4ca?w=600&q=80"},
    {"id": "f_hollandia_small", "name": "Hollandia Yoghurt 315ml Small", "price": 800, "cat": "Drinks", "desc": "Chilled, drinking yoghurt", "img": "https://images.unsplash.com/photo-1488477181946-6428a0291777?w=600&q=80"},
    {"id": "f_hollandia_big", "name": "Hollandia Yoghurt Big", "price": 2000, "cat": "Drinks", "desc": "Chilled, drinking yoghurt", "img": "https://images.unsplash.com/photo-1488477181946-6428a0291777?w=600&q=80"},
    {"id": "f_malta_can", "name": "Malta Guinness Can", "price": 850, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1535958636474-b021ee887b13?w=600&q=80"},
    {"id": "f_malta_pet", "name": "Malta Guinness Pet", "price": 450, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1535958636474-b021ee887b13?w=600&q=80"},
    {"id": "f_maltina_can", "name": "Maltina Classic Can", "price": 700, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1535958636474-b021ee887b13?w=600&q=80"},
    {"id": "f_maltina_pet", "name": "Maltina Pet", "price": 650, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1535958636474-b021ee887b13?w=600&q=80"},
    {"id": "f_nestle", "name": "Nestle Water Big", "price": 400, "cat": "Drinks", "desc": "Chilled bottled water", "img": "https://images.unsplash.com/photo-1548839140-29a749e1cf4d?w=600&q=80"},
    {"id": "f_pepsi", "name": "Pepsi 50cl Pet", "price": 450, "cat": "Drinks", "desc": "Chilled bottle/can", "img": "https://images.unsplash.com/photo-1629203851122-3726ecdf080e?w=600&q=80"},
    {"id": "f_amala", "name": "Amala", "price": 500, "cat": "Swallow", "desc": "Per portion", "img": "https://images.unsplash.com/photo-1603360946369-dc9bb6258143?w=600&q=80"},
    {"id": "f_cassava", "name": "Cassava Swallow Mix", "price": 300, "cat": "Swallow", "desc": "Per portion", "img": "https://images.unsplash.com/photo-1585032226651-759b368d7246?w=600&q=80"},
    {"id": "f_eba", "name": "Eba Swallow", "price": 500, "cat": "Swallow", "desc": "Per portion", "img": "https://images.unsplash.com/photo-1603360946369-dc9bb6258143?w=600&q=80"},
    {"id": "f_poundo", "name": "Poundo Yam", "price": 1000, "cat": "Swallow", "desc": "Per portion", "img": "https://images.unsplash.com/photo-1603360946369-dc9bb6258143?w=600&q=80"},
    {"id": "f_semo", "name": "Semo", "price": 500, "cat": "Swallow", "desc": "Per portion", "img": "https://images.unsplash.com/photo-1603360946369-dc9bb6258143?w=600&q=80"},
    {"id": "f_assorted", "name": "Assorted Beef", "price": 4000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1544025162-d76694265947?w=600&q=80"},
    {"id": "f_asun", "name": "Asun 1 Portion", "price": 5000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1544025162-d76694265947?w=600&q=80"},
    {"id": "f_jombo_beef2000", "name": "Jombo Beef 2000", "price": 2000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1544025162-d76694265947?w=600&q=80"},
    {"id": "f_beef_skin", "name": "Beef With Skin", "price": 500, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1544025162-d76694265947?w=600&q=80"},
    {"id": "f_big_egg", "name": "Big Egg", "price": 500, "cat": "Protein", "desc": "Per piece", "img": "https://images.unsplash.com/photo-1582722872445-44dc5f7e3c8f?w=600&q=80"},
    {"id": "f_big_jumbo_chicken", "name": "Big Jumbo Chicken", "price": 5000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1562967914-608f82629710?w=600&q=80"},
    {"id": "f_big_turkey", "name": "Big Turkey", "price": 4500, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1544025162-d76694265947?w=600&q=80"},
    {"id": "f_gizzard", "name": "Gizzard", "price": 500, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1544025162-d76694265947?w=600&q=80"},
    {"id": "f_chicken_big", "name": "Chicken Big", "price": 3000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1562967914-608f82629710?w=600&q=80"},
    {"id": "f_chicken_lap", "name": "Chicken Lap Big", "price": 2500, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1562967914-608f82629710?w=600&q=80"},
    {"id": "f_crispy_big", "name": "Crispy Chicken Big", "price": 4000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1562967914-608f82629710?w=600&q=80"},
    {"id": "f_crispy_small", "name": "Crispy Chicken Small", "price": 3000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1562967914-608f82629710?w=600&q=80"},
    {"id": "f_extra_fish", "name": "Extra Large Fish", "price": 3000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1535399831218-d5bd36d1a6b3?w=600&q=80"},
    {"id": "f_extreme_chicken", "name": "Extremely Small Chicken", "price": 1500, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1562967914-608f82629710?w=600&q=80"},
    {"id": "f_grill_turkey", "name": "Grill Turkey", "price": 5000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1544025162-d76694265947?w=600&q=80"},
    {"id": "f_jumbo_hake", "name": "Jumbo Hake Fish", "price": 5000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1535399831218-d5bd36d1a6b3?w=600&q=80"},
    {"id": "f_jumbo_beef", "name": "Jumbo Beef", "price": 2000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1544025162-d76694265947?w=600&q=80"},
    {"id": "f_jumbo_chicken", "name": "Jumbo Chicken", "price": 7000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1562967914-608f82629710?w=600&q=80"},
    {"id": "f_spiced", "name": "Spiced chicken", "price": 5000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1562967914-608f82629710?w=600&q=80"},
    {"id": "f_jumbo_spiced", "name": "Jumbo Spiced chicken", "price": 7000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1562967914-608f82629710?w=600&q=80"},
    {"id": "f_jumbo_grill", "name": "Jumbo Grill Chicken", "price": 5000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1562967914-608f82629710?w=600&q=80"},
    {"id": "f_ogunfe", "name": "Ogunfe", "price": 4000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1544025162-d76694265947?w=600&q=80"},
    {"id": "f_ogunfe_stew", "name": "Ogunfe In Stew", "price": 4000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1544025162-d76694265947?w=600&q=80"},
    {"id": "f_ponmo", "name": "Ponmo", "price": 1500, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1544025162-d76694265947?w=600&q=80"},
    {"id": "f_jumbo_snail", "name": "Jumbo Snail", "price": 5000, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1544025162-d76694265947?w=600&q=80"},
    {"id": "f_pasta_salad", "name": "Pasta Salad", "price": 800, "cat": "Protein", "desc": "Well-seasoned, per portion", "img": "https://images.unsplash.com/photo-1563379926898-05f4575a45d8?w=600&q=80"},
    {"id": "f_asun_rice", "name": "Asun Rice 1 Portion", "price": 3500, "cat": "Food", "desc": "Freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_asun_rice_half", "name": "Asun Rice Half Portion", "price": 1500, "cat": "Food", "desc": "Half plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_beans_full", "name": "Beans Porridge Full Portion", "price": 1000, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_beans_half", "name": "Beans Porridge Half Portion", "price": 500, "cat": "Food", "desc": "Half plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_boiled_yam", "name": "Boiled Yam", "price": 1000, "cat": "Food", "desc": "Freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_caribbean_full", "name": "Caribbean Rice Full Portion", "price": 2500, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_caribbean_half", "name": "Caribbean Rice Half Portion", "price": 1250, "cat": "Food", "desc": "Half plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_coconut_full", "name": "Coconut Rice Full Portion", "price": 2000, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_coconut_half", "name": "Coconut Rice Half Portion", "price": 1000, "cat": "Food", "desc": "Half plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_egg_sauce", "name": "Egg Sauce Full Portion", "price": 1000, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_fiesta_full", "name": "Fiesta Cooked Rice Full Portion", "price": 2000, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_fiesta_half", "name": "Fiesta Cooked Rice Half Portion", "price": 1000, "cat": "Food", "desc": "Half plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_lim_fried", "name": "Lim Fried Rice 1 Portion", "price": 1000, "cat": "Food", "desc": "Freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_lim_jollof", "name": "Lim Jollof Rice Full Portion", "price": 1500, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_lim_jollof_spag", "name": "Lim Jollof Spaghetti Full Portion", "price": 1200, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1563379926898-05f4575a45d8?w=600&q=80"},
    {"id": "f_lim_plantain", "name": "Lim Plantain", "price": 1000, "cat": "Food", "desc": "Freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_lim_special", "name": "Lim Special Rice Full Portion", "price": 2000, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_lim_stir", "name": "Lim Stir Spaghetti Full Portion", "price": 1500, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1563379926898-05f4575a45d8?w=600&q=80"},
    {"id": "f_lim_village", "name": "Lim Village Rice Full Portion", "price": 1200, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_rice_beans", "name": "Rice & Beans Full Portion", "price": 1200, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_special_fiesta", "name": "Special Fiesta Rice Full Portion", "price": 2500, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_stockfish", "name": "Stock Fish Rice Full Portion", "price": 1200, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_turkey_rice", "name": "Turkey Rice Full Portion", "price": 4500, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_yam_porridge", "name": "Yam Porridge Full Portion", "price": 1500, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
    {"id": "f_yamarita", "name": "Yamarita Full Portion", "price": 1200, "cat": "Food", "desc": "Full plate, freshly prepared", "img": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600&q=80"},
]

DEPT_IMG = {
    "Supermarket": "https://images.unsplash.com/photo-1578916171728-46686eac8d58?w=600&q=80",
    "Bakery": "https://images.unsplash.com/photo-1509440159596-0249088772ff?w=600&q=80",
    "Eatery": "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=600&q=80",
    "Pharmacy": "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?w=600&q=80",
    "Electronics": "https://images.unsplash.com/photo-1498049794561-7780e7231661?w=600&q=80",
    "Home & Furniture": "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=600&q=80",
    "Beauty": "https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=600&q=80",
}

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

qp = st.query_params
page = qp.get("page", "home")
dept_param = qp.get("dept", "All")
prod_param = qp.get("product", "")
track_param = qp.get("code", "")
foodcat = qp.get("foodcat", "All")

def link(page_name, dept="All", product="", code="", foodcat_param="All"):
    q = f"?page={page_name}"
    if dept != "All": q += f"&dept={urllib.parse.quote(dept)}"
    if product: q += f"&product={product}"
    if code: q += f"&code={code}"
    if foodcat_param != "All": q += f"&foodcat={urllib.parse.quote(foodcat_param)}"
    return q

def get_price(name):
    for p in PRODUCTS:
        if p["name"]==name: return p["price"]
    for p in FOOD_PRODUCTS:
        if p["name"]==name: return p["price"]
    return 0
def get_id(name):
    for p in PRODUCTS:
        if p["name"]==name: return p["id"]
    for p in FOOD_PRODUCTS:
        if p["name"]==name: return p["id"]
    return ""
def get_img(name):
    for p in PRODUCTS:
        if p["name"]==name: return p["img"]
    for p in FOOD_PRODUCTS:
        if p["name"]==name: return p["img"]
    return ""

# --- FULL LOGO AT VERY TOP - FULL IMAGE ---
if os.path.exists("logo.png"):
    st.image("logo.png", use_container_width=True)
elif os.path.exists("logo.jpg"):
    st.image("logo.jpg", use_container_width=True)
elif os.path.exists("logo.jpeg"):
    st.image("logo.jpeg", use_container_width=True)
else:
    st.markdown("""<div style="background:#C1272D; padding:14px; border-radius:14px; text-align:center;"><span style="color:white; font-size:28px; font-weight:900; font-style:italic;">Li.m</span><br><span style="color:white; font-size:11px;">Upload logo.png to GitHub to show full logo</span></div>""", unsafe_allow_html=True)

# TOP NAV - ALL LINKS INSIDE LINK
st.markdown(f"""
<div style="background:white; padding:10px; border-radius:12px; border-bottom:3px solid #C1272D; text-align:center;">
<a href="{link('home')}">Home</a> &nbsp;|&nbsp;
<a href="{link('foodmenu')}">Food Delivery</a> &nbsp;|&nbsp;
<a href="{link('dept', dept='Supermarket')}">Supermarket</a> &nbsp;|&nbsp;
<a href="{link('dept', dept='Bakery')}">Bakery</a> &nbsp;|&nbsp;
<a href="{link('dept', dept='Eatery')}">Eatery</a> &nbsp;|&nbsp;
<a href="{link('dept', dept='Pharmacy')}">Pharmacy</a>
<br>
<a href="{link('promo')}">Promo</a> &nbsp;|&nbsp;
<a href="{link('basket')}">Basket ({sum(st.session_state.cart.values())})</a> &nbsp;|&nbsp;
<a href="{link('track')}">Track</a> &nbsp;|&nbsp;
<a href="{link('staff')}">Staff</a> &nbsp;|&nbsp;
<a href="{link('rider')}">Rider</a>
</div>
""", unsafe_allow_html=True)

if page == "foodmenu":
    st.markdown("""<div style="background:#111111; padding:20px; border-radius:12px; margin-top:10px;"><p style="color:#ccc; font-size:12px; margin:0;">Home / Food Menu</p><h1 style="color:white !important; margin:4px 0;">Eat In, Or Order Ahead</h1></div>""", unsafe_allow_html=True)
    search = st.text_input("Search the menu...", placeholder="Search the menu...")
    st.markdown(f"""
    <div style="display:flex; gap:16px; padding:10px 0; font-size:16px; overflow-x:auto;">
    <a href="{link('foodmenu', foodcat_param='All')}">All</a>
    <a href="{link('foodmenu', foodcat_param='Drinks')}">Drinks</a>
    <a href="{link('foodmenu', foodcat_param='Swallow')}">Swallow</a>
    <a href="{link('foodmenu', foodcat_param='Protein')}">Protein</a>
    <a href="{link('foodmenu', foodcat_param='Food')}">Food</a>
    </div>
    """, unsafe_allow_html=True)
    filtered = [p for p in FOOD_PRODUCTS if (foodcat=="All" or p["cat"]==foodcat) and (not search or search.lower() in p["name"].lower())]
    total_in_cat = len([x for x in FOOD_PRODUCTS if foodcat=="All" or x["cat"]==foodcat])
    st.markdown(f"Showing 1-{len(filtered)} of {total_in_cat} - {foodcat}")
    for p in filtered:
        qty = st.session_state.cart.get(p["name"], 0)
        st.markdown(f"""<div style="background:white; padding:10px; border-radius:12px; margin-bottom:8px; border:1px solid #eee;"><img src="{p['img']}" style="width:100%; height:160px; object-fit:cover;"><div style="padding:8px;"><b>{p['name']}</b><br><span style="color:#666; font-size:12px;">{p['desc']}</span><br><span style="color:#C1272D; font-weight:900;">N{p['price']:,}</span></div></div>""", unsafe_allow_html=True)
        c1, c2 = st.columns([1,1])
        with c1:
            st.markdown(f"""<a href="{link('product_food', product=p['id'])}">View Detail</a>""", unsafe_allow_html=True)
        with c2:
            if qty == 0:
                if st.button(f"Add - {p['name']}", key=f"fadd_{p['id']}"):
                    st.session_state.cart[p["name"]] = 1; st.rerun()
            else:
                cc1, cc2, cc3 = st.columns(3)
                with cc1:
                    if st.button("Minus", key=f"fm_{p['id']}"):
                        st.session_state.cart[p["name"]] = qty-1
                        if st.session_state.cart[p["name"]]<=0: del st.session_state.cart[p["name"]]
                        st.rerun()
                with cc2: st.markdown(f"<b>{qty}</b>", unsafe_allow_html=True)
                with cc3:
                    if st.button("Plus", key=f"fp_{p['id']}"):
                        st.session_state.cart[p["name"]] = qty+1; st.rerun()
    st.markdown(f"""<a href="{link('basket')}"><div style="background:#C1272D; color:white; padding:14px; border-radius:14px; text-align:center; margin-top:12px;">Go to Basket ({sum(st.session_state.cart.values())} items) - Checkout</div></a>""", unsafe_allow_html=True)

elif page == "product_food":
    p = next((x for x in FOOD_PRODUCTS if x["id"]==prod_param), None)
    if not p:
        st.error("Product not found")
    else:
        st.markdown(f"""<a href="{link('foodmenu', foodcat_param=p['cat'])}">Back to {p['cat']}</a>""", unsafe_allow_html=True)
        st.markdown(f"""<div style="background:white; padding:10px; border-radius:16px; margin-top:10px;"><img src="{p['img']}" style="width:100%; height:280px; object-fit:cover;"><div style="padding:12px; text-align:center;"><h2>{p['name']}</h2><p style="color:#666;">{p['desc']} | Category: {p['cat']}</p><p style="color:#C1272D; font-size:24px; font-weight:900;">N{p['price']:,}</p><p>4.8 stars | 30-45 mins | Chilled / Freshly prepared</p></div></div>""", unsafe_allow_html=True)
        st.markdown(f"Share link: `?page=product_food&product={p['id']}`")
        if st.button(f"Add {p['name']} to Basket", type="primary"):
            st.session_state.cart[p["name"]] = st.session_state.cart.get(p["name"], 0)+1
            st.success("Added!")
        st.markdown(f"""<a href="{link('basket')}"><div style="background:#111; color:white; padding:14px; border-radius:14px; text-align:center; margin-top:10px;">View Basket</div></a>""", unsafe_allow_html=True)
        st.markdown("### You May Also Like")
        for other in [x for x in FOOD_PRODUCTS if x["cat"]==p["cat"] and x["id"]!=p["id"]][:3]:
            st.markdown(f"""<a href="{link('product_food', product=other['id'])}"><div style="background:white; padding:8px; border-radius:12px; margin-bottom:6px;"><img src="{other['img']}" style="width:100%; height:120px; object-fit:cover;"><div style="padding:6px;"><b>{other['name']}</b> - N{other['price']:,}</div></div></a>""", unsafe_allow_html=True)

elif page == "home":
    st.markdown("""<div style="background:white; padding:12px; border-radius:12px; margin-top:10px;"><span style="font-size:13px;">Deliver to: <b>Sango Ota</b> | Mon-Sun 8AM-9PM</span></div>""", unsafe_allow_html=True)
    st.markdown(f"""<a href="{link('foodmenu')}"><div style="background:#C1272D; padding:20px; border-radius:16px; margin-top:12px; color:white;"><p style="color:#FFD700; font-weight:bold; font-size:12px; margin:0;">NEW - FOOD DELIVERY - TAP HERE</p><h2 style="color:white !important; margin:4px 0;">Eat In, Or Order Ahead</h2><p style="margin:0;">Drinks - Swallow - Protein - Food - 90+ items</p></div></a>""", unsafe_allow_html=True)
    st.markdown(f"""<a href="{link('promo')}"><div style="background:#111; padding:16px; border-radius:14px; margin-top:10px; color:white;"><b>Buy 2 Bread, Get 1 Meat Pie FREE</b> - Tap for Promo</div></a>""", unsafe_allow_html=True)
    st.markdown("### Shop By Department - Tap Photo")
    for d in ["Supermarket","Bakery","Eatery","Pharmacy","Electronics","Home & Furniture","Beauty"]:
        count = len([p for p in PRODUCTS if p["dept"]==d])
        st.markdown(f"""<a href="{link('dept', dept=d)}"><div style="background:white; padding:8px; border-radius:14px; margin-bottom:10px; border:1px solid #eee;"><img src="{DEPT_IMG[d]}" style="width:100%; height:140px; object-fit:cover;"><div style="padding:8px;"><b>{d}</b> - {count} items - Open</div></div></a>""", unsafe_allow_html=True)
    st.markdown("### Popular Near You")
    for p in PRODUCTS[:6]:
        old_txt = f" <s>N{p['old']:,}</s>" if p["old"] else ""
        tag_txt = f" [{p['tag']}]" if p["tag"] else ""
        st.markdown(f"""<a href="{link('product', product=p['id'])}"><div style="background:white; padding:8px; border-radius:14px; margin-bottom:10px;"><img src="{p['img']}" style="width:100%; height:180px; object-fit:cover;"><div style="padding:8px;"><b>{p['emoji']} {p['name']}{tag_txt}</b><br><span style="color:#C1272D; font-weight:900;">N{p['price']:,}</span>{old_txt} - {p['dept']} - View</div></div></a>""", unsafe_allow_html=True)
    st.markdown("### Food Menu Preview")
    for p in FOOD_PRODUCTS[:4]:
        st.markdown(f"""<a href="{link('product_food', product=p['id'])}"><div style="background:white; padding:8px; border-radius:14px; margin-bottom:8px;"><img src="{p['img']}" style="width:100%; height:140px; object-fit:cover;"><div style="padding:8px;"><b>{p['name']}</b> - N{p['price']:,} - {p['cat']}</div></div></a>""", unsafe_allow_html=True)

elif page == "dept":
    st.markdown(f"### {dept_param} Department")
    st.markdown(f"""<a href="{link('home')}">Back to Home</a>""", unsafe_allow_html=True)
    if dept_param in DEPT_IMG:
        st.markdown(f"""<img src="{DEPT_IMG[dept_param]}" style="width:100%; height:160px; object-fit:cover; margin-top:8px;">""", unsafe_allow_html=True)
    search = st.text_input("Search in this department...")
    for p in PRODUCTS:
        if p["dept"] != dept_param: continue
        if search and search.lower() not in p["name"].lower(): continue
        qty = st.session_state.cart.get(p["name"], 0)
        old_txt = f" <s>N{p['old']:,}</s>" if p["old"] else ""
        tag_txt = f" [{p['tag']}]" if p["tag"] else ""
        st.markdown(f"""<a href="{link('product', product=p['id'])}"><div style="background:white; padding:8px; border-radius:14px; margin-bottom:6px;"><img src="{p['img']}" style="width:100%; height:170px; object-fit:cover;"><div style="padding:8px;"><b>{p['emoji']} {p['name']}{tag_txt}</b><br><span style="color:#666; font-size:12px;">{p['desc'][:60]}...</span><br><span style="color:#C1272D; font-weight:900;">N{p['price']:,}</span>{old_txt} - View Detail</div></div></a>""", unsafe_allow_html=True)
        if qty == 0:
            if st.button(f"Add {p['name']}", key=f"add_{p['id']}"):
                st.session_state.cart[p["name"]] = 1; st.rerun()
        else:
            c1,c2,c3 = st.columns(3)
            with c1:
                if st.button("Minus", key=f"m_{p['id']}"):
                    st.session_state.cart[p["name"]] = qty-1
                    if st.session_state.cart[p["name"]] <=0: del st.session_state.cart[p["name"]]
                    st.rerun()
            with c2: st.markdown(f"<b>{qty} in basket</b>", unsafe_allow_html=True)
            with c3:
                if st.button("Plus", key=f"p_{p['id']}"):
                    st.session_state.cart[p["name"]] = qty+1; st.rerun()
    st.markdown(f"""<a href="{link('basket')}"><div style="background:#111; color:white; padding:14px; border-radius:14px; text-align:center; margin-top:12px;">Go to Basket ({sum(st.session_state.cart.values())} items)</div></a>""", unsafe_allow_html=True)

elif page == "product":
    p = next((x for x in PRODUCTS if x["id"]==prod_param), None)
    if not p:
        st.error("Product not found"); st.markdown(f"<a href='{link('home')}'>Home</a>", unsafe_allow_html=True)
    else:
        st.markdown(f"""<a href="{link('dept', dept=p['dept'])}">Back to {p['dept']}</a>""", unsafe_allow_html=True)
        st.markdown(f"""<div style="background:white; padding:10px; border-radius:16px; margin-top:10px;"><img src="{p['img']}" style="width:100%; height:280px; object-fit:cover;"><div style="padding:12px; text-align:center;"><h2>{p['emoji']} {p['name']}</h2><p style="color:#666;">{p['desc']}</p><p style="color:#C1272D; font-size:24px; font-weight:900;">N{p['price']:,}</p><p>Department: {p['dept']} | 4.8 stars | 30-45 mins</p></div></div>""", unsafe_allow_html=True)
        st.markdown(f"Share this product: `?page=product&product={p['id']}`")
        if st.button(f"Add {p['name']} to Basket", type="primary"):
            st.session_state.cart[p["name"]] = st.session_state.cart.get(p["name"], 0)+1
            st.success("Added!")
        st.markdown(f"""<a href="{link('basket')}"><div style="background:#111; color:white; padding:14px; border-radius:14px; text-align:center; margin-top:10px;">View Basket</div></a>""", unsafe_allow_html=True)
        st.markdown("### You May Also Like")
        for other in [x for x in PRODUCTS if x["dept"]==p["dept"] and x["id"]!=p["id"]][:3]:
            st.markdown(f"""<a href="{link('product', product=other['id'])}"><div style="background:white; padding:8px; border-radius:12px; margin-bottom:6px;"><img src="{other['img']}" style="width:100%; height:120px; object-fit:cover;"><div style="padding:6px;"><b>{other['name']}</b> - N{other['price']:,}</div></div></a>""", unsafe_allow_html=True)

elif page == "promo":
    st.markdown("### LI-M Promos")
    st.markdown(f"<a href='{link('home')}'>Home</a>", unsafe_allow_html=True)
    st.markdown("""<div style="background:#C1272D; color:white; padding:20px; border-radius:16px; margin-top:10px;"><h2 style="color:white !important;">Buy 2 Bread, Get 1 Meat Pie FREE</h2><p>Add 2 Bread + 1 Meat Pie to basket, we give pie free on delivery. Show this page.</p></div>""", unsafe_allow_html=True)
    st.markdown("""<div style="background:white; padding:16px; border-radius:14px; margin-top:10px;"><h3>Rice 50kg - Save N2,000</h3><p>Was N97,000 - Now N95,000</p></div>""", unsafe_allow_html=True)
    st.markdown(f"""<a href="{link('dept', dept='Bakery')}"><div style="background:#111; color:white; padding:14px; border-radius:14px; text-align:center; margin-top:10px;">Shop Bakery Promo</div></a>""", unsafe_allow_html=True)

elif page == "basket":
    st.markdown("### Your Basket - Delivery Basket")
    st.markdown(f"<a href='{link('home')}'>Continue Shopping</a> | <a href='{link('foodmenu')}'>Add Food Menu</a>", unsafe_allow_html=True)
    if not st.session_state.cart:
        st.info("Basket empty. Go to Home or Food Delivery and add items.")
    else:
        total = sum(get_price(k)*v for k,v in st.session_state.cart.items())
        for k,v in st.session_state.cart.items():
            pr = get_price(k); pid = get_id(k); img = get_img(k)
            is_food = any(x["name"]==k for x in FOOD_PRODUCTS)
            prod_link = link('product_food', product=pid) if is_food else link('product', product=pid)
            st.markdown(f"""<div style="background:white; padding:8px; border-radius:12px; margin-bottom:6px;"><img src="{img}" style="width:70px; height:70px; object-fit:cover; margin-right:10px;"><span><a href='{prod_link}'>{k}</a> x{v} = N{pr*v:,}</span></div>""", unsafe_allow_html=True)
            if st.button(f"Remove {k}", key=f"rem_{pid}"):
                del st.session_state.cart[k]; st.rerun()
        area = st.selectbox("Delivery Area:", list(FEES.keys()))
        fee = FEES[area]
        st.markdown(f"Items: N{total:,} + Delivery N{fee:,} = **Grand Total: N{total+fee:,}**")
        name = st.text_input("Full Name"); phone = st.text_input("Phone"); address = st.text_area("Address + Landmark")
        note = st.text_input("Note (optional)")
        pay = st.radio("Payment:", ["Pay on Delivery (Cash)", "Transfer on Delivery"], horizontal=True)
        if st.button("Place Order"):
            if not name or not phone or not address: st.error("Fill name, phone, address")
            else:
                code = str(random.randint(1000,9999)); st.session_state.last_code = code
                items_str = "; ".join([f"{k} x{v}" for k,v in st.session_state.cart.items()])
                save_order({"code": code, "name": name, "phone": phone, "address": address, "area": area, "items": items_str, "total": str(total+fee), "status": "New", "time": datetime.now().strftime("%H:%M %d/%m")})
                lines = [f"NEW LI-M ORDER #{code}", f"Name: {name}", f"Phone: {phone}", f"Address: {address}", f"Area: {area} Fee N{fee:,} Pay: {pay} Note: {note}", "", "ITEMS:"]
                for k,v in st.session_state.cart.items():
                    pr = get_price(k)
                    lines.append(f"- {k} x{v} = N{pr*v:,}")
                lines.append(f"TOTAL N{total+fee:,} CODE {code}")
                msg = urllib.parse.quote("\n".join(lines))
                st.success(f"Order #{code} Placed!")
                st.markdown(f"[Send on WhatsApp](https://wa.me/{WHATSAPP}?text={msg})")
                st.markdown(f"""<a href="{link('track', code=code)}"><div style="background:#111; color:white; padding:12px; border-radius:12px; text-align:center; margin-top:10px;">Track This Order</div></a>""", unsafe_allow_html=True)
                st.session_state.cart = {}

elif page == "track":
    st.markdown("### Track Order")
    st.markdown(f"<a href='{link('home')}'>Home</a>", unsafe_allow_html=True)
    track_code = st.text_input("Enter Code", value=track_param if track_param else (st.session_state.last_code or ""))
    if st.button("Track Order") or track_code:
        found = [o for o in load_orders() if o["code"]==track_code]
        if found:
            o = found[0]
            st.markdown(f"### Order #{o['code']} - **{o['status']}**")
            steps = ["New","Preparing","Ready for Rider","Out for Delivery","Delivered"]
            for s in steps:
                icon = "Done" if steps.index(s) <= steps.index(o["status"]) else "Waiting"
                st.markdown(f"{icon} - {s}")
            st.markdown(f"**{o['name']}** | {o['address']} | **N{o['total']}**")
            st.markdown(f"Share tracking link: `?page=track&code={o['code']}`")
        elif track_code: st.error("Code not found")

elif page == "staff":
    st.markdown("### Staff - PIN 1234")
    pin = st.text_input("PIN:", type="password")
    if pin=="1234":
        orders = load_orders()
        st.markdown(f"**Total Orders: {len(orders)}**")
        for o in reversed(orders):
            st.markdown(f"""<div style="background:white; padding:12px; border-radius:12px; margin-top:8px;"><b>#{o['code']} - {o['status']}</b><br>{o['name']} - {o['phone']}<br>{o['address']} ({o['area']})<br>{o['items']}<br><b>N{o['total']}</b> - <a href="{link('track', code=o['code'])}">View Tracking</a></div>""", unsafe_allow_html=True)
            c1,c2,c3 = st.columns(3)
            with c1:
                if st.button(f"Prep {o['code']}", key=f"p_{o['code']}"): update_status(o['code'],"Preparing"); st.rerun()
            with c2:
                if st.button(f"Ready {o['code']}", key=f"r_{o['code']}"): update_status(o['code'],"Ready for Rider"); st.rerun()
            with c3:
                if st.button(f"Out {o['code']}", key=f"o_{o['code']}"): update_status(o['code'],"Out for Delivery"); st.rerun()
    elif pin!="": st.error("Wrong PIN")

elif page == "rider":
    st.markdown("### Rider - PIN 4321")
    pin2 = st.text_input("PIN:", type="password")
    if pin2=="4321":
        active = [o for o in load_orders() if o["status"] in ["Ready for Rider","Out for Delivery"]]
        for o in active:
            st.markdown(f"""<div style="background:white; padding:12px; border-radius:12px; margin-top:8px;"><b>#{o['code']} - {o['status']}</b><br>{o['name']} - {o['phone']}<br>{o['address']}<br>{o['items']} - N{o['total']}</div>""", unsafe_allow_html=True)
            if st.button(f"Pick Up {o['code']}", key=f"pk_{o['code']}"): update_status(o['code'],"Out for Delivery"); st.rerun()
        code_in = st.text_input("Customer Code:")
        if st.button("Confirm Delivered"):
            if any(o["code"]==code_in for o in load_orders()): update_status(code_in,"Delivered"); st.success("Delivered!"); st.balloons()
            else: st.error("Wrong code")
    elif pin2!="": st.error("Wrong PIN")

st.markdown("""<div style="background:#111; color:white; padding:16px; border-radius:12px; margin-top:20px; text-align:center;"><b>Li.m Supermarket</b><br><span style="font-size:12px; color:#ccc;">Km 3, Gasline, Ijoko Road, Sango Ota | 0703 732 0393 | Mon-Sun 8AM-9PM</span></div>""", unsafe_allow_html=True)
