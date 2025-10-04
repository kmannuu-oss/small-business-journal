import streamlit as st
import pandas as pd
from datetime import datetime
import json

# Page configuration
st.set_page_config(
    page_title="My Business Journal",
    page_icon="📖",
    layout="wide"
)

# Custom CSS for cozy journal theme
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #fef3c7 0%, #fafaf9 50%, #fed7aa 100%);
    }
    .stButton>button {
        background: linear-gradient(to right, #f59e0b, #ea580c);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .stButton>button:hover {
        background: linear-gradient(to right, #d97706, #c2410c);
    }
    h1 {
        font-family: Georgia, serif;
        color: #78350f;
    }
    h2, h3 {
        font-family: Georgia, serif;
        color: #92400e;
    }
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        border: 2px solid #fbbf24;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'products' not in st.session_state:
    st.session_state.products = []
if 'income_entries' not in st.session_state:
    st.session_state.income_entries = []
if 'expense_entries' not in st.session_state:
    st.session_state.expense_entries = []

# Header
st.markdown("# 📖 My Business Journal")
st.markdown("*Your cozy space for pricing & bookkeeping*")
st.markdown("---")

# Sidebar navigation
st.sidebar.title("📚 Contents")
page = st.sidebar.radio(
    "",
    ["🏠 Home", "✨ New Product", "📦 My Products", "💰 Income", "📊 Expenses", "📈 Summary"]
)

# HOME PAGE
if page == "🏠 Home":
    st.markdown("## ☕ Welcome to Your Journal")
    st.markdown("*This is your personal space to track products, pricing, and finances. Take your time, enjoy the process.*")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Dashboard metrics
    col1, col2, col3 = st.columns(3)
    
    total_income = sum(float(e['amount']) for e in st.session_state.income_entries)
    total_expenses = sum(float(e['amount']) for e in st.session_state.expense_entries)
    profit = total_income - total_expenses
    
    with col1:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #fef3c7, #fed7aa); padding: 1.5rem; border-radius: 12px; border: 2px solid #fbbf24;'>
            <p style='color: #92400e; font-size: 0.9rem; margin: 0;'>📦 Products</p>
            <p style='color: #78350f; font-size: 2.5rem; font-weight: bold; margin: 0;'>{}</p>
        </div>
        """.format(len(st.session_state.products)), unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #d1fae5, #a7f3d0); padding: 1.5rem; border-radius: 12px; border: 2px solid #34d399;'>
            <p style='color: #065f46; font-size: 0.9rem; margin: 0;'>💰 Total Income</p>
            <p style='color: #047857; font-size: 2.5rem; font-weight: bold; margin: 0;'>${:.2f}</p>
        </div>
        """.format(total_income), unsafe_allow_html=True)
    
    with col3:
        profit_color = "#047857" if profit >= 0 else "#dc2626"
        profit_bg = "#d1fae5" if profit >= 0 else "#fee2e2"
        st.markdown("""
        <div style='background: linear-gradient(135deg, {}, #bfdbfe); padding: 1.5rem; border-radius: 12px; border: 2px solid {};'>
            <p style='color: #1e3a8a; font-size: 0.9rem; margin: 0;'>📈 Profit/Loss</p>
            <p style='color: {}; font-size: 2.5rem; font-weight: bold; margin: 0;'>${:.2f}</p>
        </div>
        """.format(profit_bg, profit_color, profit_color, profit), unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Quick start guide
    st.info("""
    **🏷️ Quick Start Guide**
    
    ✨ Create your first product with materials and pricing  
    📸 Add details to remember your creation  
    💰 Track income when you make sales  
    📊 Monitor expenses to see your profit
    """)

# NEW PRODUCT PAGE
elif page == "✨ New Product":
    st.markdown("## ✨ Create New Product")
    
    with st.form("product_form"):
        product_name = st.text_input("Product Name", placeholder="e.g., Handmade Candle")
        
        product_image = st.text_input("📸 Product Photo (optional)", placeholder="Describe your product or paste image URL")
        
        st.markdown("### 🧵 Materials & Costs")
        
        num_materials = st.number_input("How many materials?", min_value=1, max_value=10, value=2)
        
        materials = []
        material_costs = []
        
        for i in range(int(num_materials)):
            col1, col2 = st.columns(2)
            with col1:
                mat = st.text_input(f"Material {i+1}", key=f"mat_{i}", placeholder="e.g., Wax")
            with col2:
                cost = st.number_input(f"Cost ($)", key=f"cost_{i}", min_value=0.0, step=0.01)
            materials.append(mat)
            material_costs.append(cost)
        
        col1, col2 = st.columns(2)
        with col1:
            labor_hours = st.number_input("Labor Hours", min_value=0.0, step=0.5, value=0.0)
        with col2:
            hourly_rate = st.number_input("Hourly Rate ($)", min_value=0.0, step=1.0, value=15.0)
        
        unique_features = st.text_area("Unique Features", placeholder="What makes your product special?")
        
        col1, col2 = st.columns(2)
        with col1:
            competitor_price = st.number_input("Competitor Price ($)", min_value=0.0, step=0.01, value=0.0)
        with col2:
            desired_margin = st.number_input("Desired Margin (%)", min_value=0, max_value=200, value=30)
        
        submitted = st.form_submit_button("💾 Save Product")
        
        if submitted:
            if not product_name:
                st.error("Please add a product name!")
            else:
                # Calculate pricing
                material_cost = sum(material_costs)
                labor_cost = labor_hours * hourly_rate
                total_cost = material_cost + labor_cost
                cost_plus_price = total_cost * (1 + desired_margin / 100)
                value_premium = competitor_price * 1.15 if competitor_price > 0 else 0
                
                product = {
                    'name': product_name,
                    'image': product_image,
                    'materials': list(zip(materials, material_costs)),
                    'labor_hours': labor_hours,
                    'hourly_rate': hourly_rate,
                    'unique_features': unique_features,
                    'competitor_price': competitor_price,
                    'desired_margin': desired_margin,
                    'material_cost': material_cost,
                    'labor_cost': labor_cost,
                    'total_cost': total_cost,
                    'cost_plus_price': cost_plus_price,
                    'value_premium': value_premium
                }
                
                st.session_state.products.append(product)
                st.success(f"✅ Product '{product_name}' saved successfully!")
                st.balloons()

# MY PRODUCTS PAGE
elif page == "📦 My Products":
    st.markdown("## 📦 My Products")
    
    if len(st.session_state.products) == 0:
        st.info("No products yet. Create your first one!")
        if st.button("➕ Create Product"):
            st.switch_page
    else:
        for idx, product in enumerate(st.session_state.products):
            with st.expander(f"📦 {product['name']}", expanded=True):
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    if product.get('unique_features'):
                        st.markdown(f"*✨ {product['unique_features']}*")
                    
                    st.markdown("**Cost Breakdown:**")
                    st.write(f"• Materials: ${product['material_cost']:.2f}")
                    st.write(f"• Labor: ${product['labor_cost']:.2f}")
                    st.markdown(f"**Total Cost: ${product['total_cost']:.2f}**")
                    
                    st.markdown("---")
                    st.markdown("**💰 Pricing Options:**")
                    
                    col_a, col_b, col_c = st.columns(3)
                    with col_a:
                        st.metric(
                            "Cost-Plus",
                            f"${product['cost_plus_price']:.2f}",
                            delta=f"{product['desired_margin']}% margin"
                        )
                    with col_b:
                        if product['competitor_price'] > 0:
                            st.metric("Market Price", f"${product['competitor_price']:.2f}")
                        else:
                            st.metric("Market Price", "N/A")
                    with col_c:
                        if product['value_premium'] > 0:
                            st.metric("Premium Price", f"${product['value_premium']:.2f}", delta="+15%")
                        else:
                            st.metric("Premium Price", "N/A")
                
                with col2:
                    st.markdown("**Materials Used:**")
                    for mat, cost in product['materials']:
                        if mat:
                            st.write(f"• {mat}: ${cost:.2f}")
                
                # Delete button
                if st.button(f"🗑️ Delete", key=f"del_{idx}"):
                    st.session_state.products.pop(idx)
                    st.rerun()

# INCOME PAGE
elif page == "💰 Income":
    st.markdown("## 💰 Income Journal")
    
    with st.form("income_form"):
        st.markdown("### Add Income Entry")
        col1, col2 = st.columns(2)
        
        with col1:
            income_date = st.date_input("Date", datetime.now())
            income_desc = st.text_input("Description", placeholder="e.g., Sold 3 Candles")
        
        with col2:
            income_customer = st.text_input("Customer/Client", placeholder="e.g., Jane Doe")
            income_amount = st.number_input("Amount ($)", min_value=0.0, step=0.01)
        
        submitted = st.form_submit_button("💰 Add Income")
        
        if submitted:
            if income_desc and income_amount > 0:
                entry = {
                    'date': str(income_date),
                    'description': income_desc,
                    'customer': income_customer,
                    'amount': income_amount
                }
                st.session_state.income_entries.append(entry)
                st.success(f"✅ Added ${income_amount:.2f} from {income_customer}")
            else:
                st.error("Please fill all fields!")
    
    st.markdown("---")
    st.markdown("### Recent Entries")
    
    if len(st.session_state.income_entries) == 0:
        st.info("No income entries yet")
    else:
        for idx, entry in enumerate(reversed(st.session_state.income_entries)):
            col1, col2, col3 = st.columns([3, 2, 1])
            with col1:
                st.write(f"**{entry['description']}**")
                st.caption(f"{entry['customer']} • {entry['date']}")
            with col2:
                st.write(f"**${float(entry['amount']):.2f}**")
            with col3:
                if st.button("🗑️", key=f"del_income_{idx}"):
                    st.session_state.income_entries.pop(len(st.session_state.income_entries) - 1 - idx)
                    st.rerun()
        
        total = sum(float(e['amount']) for e in st.session_state.income_entries)
        st.success(f"**Total Income: ${total:.2f}**")

# EXPENSES PAGE
elif page == "📊 Expenses":
    st.markdown("## 📊 Expense Journal")
    
    with st.form("expense_form"):
        st.markdown("### Add Expense Entry")
        col1, col2 = st.columns(2)
        
        with col1:
            expense_date = st.date_input("Date", datetime.now())
            expense_desc = st.text_input("Description", placeholder="e.g., Bought Wax")
            expense_vendor = st.text_input("Vendor", placeholder="e.g., Supplier ABC")
        
        with col2:
            expense_amount = st.number_input("Amount ($)", min_value=0.0, step=0.01)
            expense_category = st.selectbox("Category", [
                "Materials",
                "Tools",
                "Marketing",
                "Shipping",
                "Packaging",
                "Other"
            ])
        
        submitted = st.form_submit_button("📊 Add Expense")
        
        if submitted:
            if expense_desc and expense_amount > 0:
                entry = {
                    'date': str(expense_date),
                    'description': expense_desc,
                    'vendor': expense_vendor,
                    'amount': expense_amount,
                    'category': expense_category
                }
                st.session_state.expense_entries.append(entry)
                st.success(f"✅ Added ${expense_amount:.2f} expense")
            else:
                st.error("Please fill all fields!")
    
    st.markdown("---")
    st.markdown("### Recent Entries")
    
    if len(st.session_state.expense_entries) == 0:
        st.info("No expense entries yet")
    else:
        for idx, entry in enumerate(reversed(st.session_state.expense_entries)):
            col1, col2, col3 = st.columns([3, 2, 1])
            with col1:
                st.write(f"**{entry['description']}**")
                st.caption(f"{entry['vendor']} • {entry['category']} • {entry['date']}")
            with col2:
                st.write(f"**${float(entry['amount']):.2f}**")
            with col3:
                if st.button("🗑️", key=f"del_expense_{idx}"):
                    st.session_state.expense_entries.pop(len(st.session_state.expense_entries) - 1 - idx)
                    st.rerun()
        
        total = sum(float(e['amount']) for e in st.session_state.expense_entries)
        st.error(f"**Total Expenses: ${total:.2f}**")

# SUMMARY PAGE
elif page == "📈 Summary":
    st.markdown("## 📈 Financial Summary")
    
    total_income = sum(float(e['amount']) for e in st.session_state.income_entries)
    total_expenses = sum(float(e['amount']) for e in st.session_state.expense_entries)
    profit = total_income - total_expenses
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("💰 Total Income", f"${total_income:.2f}")
    with col2:
        st.metric("📊 Total Expenses", f"${total_expenses:.2f}")
    with col3:
        st.metric("📈 Profit/Loss", f"${profit:.2f}", delta=f"${profit:.2f}")
    
    st.markdown("---")
    
    # Insights
    st.info(f"""
    **💡 Insights**
    
    • You have {len(st.session_state.products)} product(s) in your catalog  
    • {len(st.session_state.income_entries)} income entries recorded  
    • {len(st.session_state.expense_entries)} expense entries tracked  
    
    {('✨ You are profitable! Keep up the great work!' if profit >= 0 else '💪 Focus on increasing sales or reducing costs')}
    """)
    
    # Expenses by category
    if len(st.session_state.expense_entries) > 0:
        st.markdown("### Expenses by Category")
        
        category_totals = {}
        for entry in st.session_state.expense_entries:
            cat = entry['category']
            category_totals[cat] = category_totals.get(cat, 0) + float(entry['amount'])
        
        df = pd.DataFrame(list(category_totals.items()), columns=['Category', 'Amount'])
        st.bar_chart(df.set_index('Category'))

# Footer
st.sidebar.markdown("---")
st.sidebar.caption("Simple Business Journal v1.0")
st.sidebar.caption("Made with ❤️ and Python")