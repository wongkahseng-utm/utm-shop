import streamlit as st
import time

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="UTM Digital Resource Center",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- SESSION STATE INITIALIZATION ---
if 'cart' not in st.session_state:
    st.session_state.cart = []
if 'page' not in st.session_state:
    st.session_state.page = "Home"
if 'selected_product' not in st.session_state:
    st.session_state.selected_product = None

# --- PRODUCT DATABASE ---
# Updated with your EXACT filenames from the screenshot
products = {
    1: {
        "name": "Internship Ready Resume",
        "category": "Templates",
        "price": 5.00,
        "desc": "ATS-friendly Microsoft Word resume template designed specifically for UTM students applying for internships.",
        "front": "images/intern_front.png", 
        "inside": "images/intern_inside.png"
    },
    2: {
        "name": "Semester Master Planner",
        "category": "Productivity",
        "price": 8.00,
        "desc": "Interactive PDF digital planner. Track assignments, CGPA, and exam dates on your iPad or tablet.",
        "front": "images/sem_front.png",
        "inside": "images/sem_inside.png"
    },
    3: {
        "name": "Budget Buddy Tracker",
        "category": "Finance",
        "price": 3.00,
        "desc": "Automated Excel dashboard to track your monthly allowance, food expenses, and savings goals.",
        "front": "images/budget_front.png",
        "inside": "images/budget_inside.png"
    },
    4: {
        "name": "Aesthetic Slides Deck",
        "category": "Templates",
        "price": 4.00,
        "desc": "15+ unique PowerPoint slides with UTM maroon & gold theme. Perfect for FYP presentations.",
        "front": "images/presentation_front.png",
        "inside": "images/presentation_inside.png"
    },
    5: {
        "name": "Assignment Tracker",
        "category": "Productivity",
        "price": 2.00,
        "desc": "Simple but effective Excel sheet with status dropdowns (To Do, Doing, Done) to manage deadlines.",
        "front": "images/assignment_front.png",
        "inside": "images/assignment_inside.png"
    },
    6: {
        "name": "IG Highlight Covers",
        "category": "Social Media",
        "price": 3.00,
        "desc": "Pack of 10 university-themed icons to make your Instagram profile look professional and aesthetic.",
        "front": "images/insta_front.png",
        "inside": "images/insta_inside.png"
    },
    7: {
        "name": "CS Study Notes Bundle",
        "category": "Education",
        "price": 10.00,
        "desc": "Summarized notes for Data Structures, Algorithms, and Software Engineering. PDF Format.",
        "front": "images/notes_front.png",
        "inside": "images/notes_inside.png"
    }
}

# --- NAVIGATION FUNCTIONS ---
def go_home():
    st.session_state.page = "Home"
    st.session_state.selected_product = None

def view_product(p_id):
    st.session_state.selected_product = p_id
    st.session_state.page = "Product"

def add_to_cart(p_id):
    st.session_state.cart.append(products[p_id])
    st.toast(f"Added {products[p_id]['name']} to cart!", icon="🛒")

# --- SIDEBAR (Cart & Info) ---
with st.sidebar:
    try:
        st.image("images/shop_logo.png", use_column_width=True)
    except:
        st.header("🎓 UTM Digital Shop")
    
    st.divider()
    
    if st.button("🏠 Home Page", use_container_width=True):
        go_home()
        
    st.subheader("🛒 Your Cart")
    if len(st.session_state.cart) > 0:
        total = 0
        for item in st.session_state.cart:
            st.text(f"• {item['name']}")
            total += item['price']
        st.divider()
        st.write(f"**Total: RM {total:.2f}**")
        if st.button("Checkout Now", type="primary"):
            st.balloons()
            st.success("Payment Simulation Successful! Files sent to email.")
            st.session_state.cart = [] # Clear cart
    else:
        st.info("Your cart is empty.")

    st.divider()
    st.markdown("### 📞 Contact Us")
    st.text("Group 11 Support")
    st.text("support@utmvirtualshop.com")

# --- MAIN PAGE LOGIC ---

# 1. PRODUCT DETAIL PAGE
if st.session_state.page == "Product" and st.session_state.selected_product:
    p = products[st.session_state.selected_product]
    
    st.button("← Back to Shop", on_click=go_home)
    
    col1, col2 = st.columns([1.2, 1])
    
    with col1:
        # Tabbed view for images
        tab1, tab2 = st.tabs(["🖼️ Front Cover", "📖 Inside Look"])
        with tab1:
            st.image(p['front'], use_column_width=True)
        with tab2:
            st.image(p['inside'], use_column_width=True)
            
    with col2:
        st.title(p['name'])
        st.markdown(f"### RM {p['price']:.2f}")
        st.caption(f"Category: {p['category']}")
        st.write(p['desc'])
        
        st.divider()
        
        st.markdown("#### ✨ Features")
        st.write("- ⚡ Instant Digital Download")
        st.write("- 📄 High Quality Format")
        st.write("- 🎓 Verified by UTM Students")
        
        st.divider()
        
        if st.button("Add to Cart 🛒", key="add_btn", type="primary"):
            add_to_cart(st.session_state.selected_product)

# 2. HOME PAGE (CATALOG)
else:
    # Hero Section
    st.title("🎓 UTM Digital Resource Center")
    st.write("The one-stop shop for premium student resources, templates, and study aids.")
    
    # Filter Tabs
    categories = ["All", "Templates", "Productivity", "Education", "Social Media"]
    selected_cat = st.radio("Filter by:", categories, horizontal=True)
    
    st.divider()
    
    # Product Grid Logic
    col1, col2, col3 = st.columns(3)
    cols = [col1, col2, col3]
    
    # Filter products based on selection
    display_items = []
    if selected_cat == "All":
        display_items = list(products.items())
    else:
        display_items = [(k, v) for k, v in products.items() if v['category'] == selected_cat]
    
    # Render Grid
    for i, (p_id, p) in enumerate(display_items):
        with cols[i % 3]:
            with st.container(border=True):
                # Image
                try:
                    st.image(p['front'], use_column_width=True)
                except:
                    st.error(f"Image not found: {p['front']}")
                
                # Details
                st.subheader(p['name'])
                st.write(f"**RM {p['price']:.2f}**")
                
                # Buttons
                c1, c2 = st.columns(2)
                with c1:
                    if st.button("View", key=f"view_{p_id}"):
                        view_product(p_id)
                        st.rerun()
                with c2:
                    if st.button("Buy", key=f"buy_{p_id}", type="primary"):
                        add_to_cart(p_id)

# Footer
st.divider()
st.caption("© 2026 Group 11 | UECS 6013 IT Project Management Assignment | Dr. Ahmad Fadhil Yusof")