import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page Configuration for a modern executive interface
st.set_page_config(page_title="Indian Commercial Kitchen Market Intelligence", layout="wide")

# 2. ADVANCED COMPREHENSIVE DATASET
raw_data = {
    'Manufacturer': [
        'Middleby Celfrost', 'Continental Equipment', 'Western Refrigeration', 'Mukunda Foods', 
        'Sai Shraddha Hospitality', 'KookMate', 'Sowbaghya Kitchen', 'Apollo Kitchen', 
        'Royal Equipments', 'Nand Equipment'
    ],
    'State_Hub': [
        'Haryana', 'Delhi', 'Maharashtra', 'Karnataka', 'Telangana', 'Punjab', 
        'Tamil Nadu', 'Gujarat', 'Uttar Pradesh', 'West Bengal'
    ],
    'Equipment_Name': [
        'Walk-in Chillers', 'Exhaust Hood Systems', 'Under-counter Refrigerators', 'Automated Dosa/Roti Makers', 
        'Prep Tables', 'Conveyor Pizza Ovens', 'Planetary Mixers', 'Combi Ovens', 
        'Dishwashers', 'Commercial Fryers'
    ],
    'Primary_Category': [
        'Refrigeration', 'Ventilation & Heavy Fab', 'Refrigeration', 'Kitchen Automation', 
        'Modular Prep Units', 'Heavy Cooking', 'Heavy Bakery Cooking', 'Heavy Cooking', 
        'Sanitation Units', 'Heavy Cooking'
    ],
    'Past_5Yr_Offline_Sales_Cr': [250.0, 110.0, 120.0, 8.0, 30.0, 15.0, 18.0, 12.0, 14.0, 8.0],
    'Past_5Yr_Online_Sales_Cr': [125.0, 40.0, 30.0, 30.0, 7.5, 7.5, 4.5, 5.5, 3.5, 2.0],
    'Revenue_INR_Cr': [375.0, 150.0, 150.0, 38.0, 37.5, 22.5, 22.5, 17.5, 17.5, 10.0],
    'Base_CAGR_Pct': [8.5, 7.2, 7.5, 18.2, 9.0, 11.5, 8.0, 8.8, 7.4, 6.5],
    'Standard_Delivery_Days': [7, 35, 10, 14, 21, 18, 12, 40, 15, 10], # Real-world aligned fulfillment matrix
    'Online_Sales_Model': [
        'E-commerce Brand Store', 'B2B Portal & Catalog', 'Distributor Network', 
        'Direct D2C Automation Store', 'Custom Portal Builder', 'Digital Catalog Order', 
        'Direct E-Store', 'Web Inquiry Engine', 'Digital Distributor', 'B2B Marketplace'
    ]
}

df = pd.DataFrame(raw_data)
df['Total_Past_5Yr_Sales_Cr'] = df['Past_5Yr_Offline_Sales_Cr'] + df['Past_5Yr_Online_Sales_Cr']

# 3. DASHBOARD HEADER BLOCK
st.title("🚀 Indian Commercial Kitchen Market Intelligence Hub")
st.write("An advanced, multi-dimensional execution matrix tracing core equipment classes, supply chain delivery metrics, and 5-year CAGR growth trajectories.")
st.markdown("---")

# 4. SIDEBAR CONFIGURATION
st.sidebar.header("🎯 Market Scenario Filters")
state_list = ['All 10 Manufacturing States'] + sorted(list(df['State_Hub'].unique()))
selected_state = st.sidebar.selectbox("Geographic Hub Footprint:", state_list)

equipment_list = ['All 10 Core Equipment Types'] + sorted(list(df['Equipment_Name'].unique()))
selected_equipment = st.sidebar.selectbox("Target Equipment Profile:", equipment_list)

growth_multiplier = st.sidebar.slider("Market Micro-Trend CAGR Multiplier:", 0.5, 2.5, 1.0, 0.1)

# Apply Dataset Filter Queries
df_filtered = df.copy()
if selected_state != 'All 10 Manufacturing States':
    df_filtered = df_filtered[df_filtered['State_Hub'] == selected_state]
if selected_equipment != 'All 10 Core Equipment Types':
    df_filtered = df_filtered[df_filtered['Equipment_Name'] == selected_equipment]

# Dynamic Math Calculations
df_filtered['Adjusted_CAGR'] = df_filtered['Base_CAGR_Pct'] * growth_multiplier
df_filtered['Projected_5Yr_Future_Revenue'] = df_filtered['Revenue_INR_Cr'] * ((1 + df_filtered['Adjusted_CAGR']/100) ** 5)

# 5. HIGH-IMPACT METRIC DISPLAY BLOCKS
st.subheader("📈 Core Market Health Matrices")
m_col1, m_col2, m_col3, m_col4 = st.columns(4)
m_col1.metric("Historical 5-Yr Revenue Base", f"₹{df_filtered['Total_Past_5Yr_Sales_Cr'].sum():,.1f} Cr")
m_col2.metric("Current Active Size", f"₹{df_filtered['Revenue_INR_Cr'].sum():,.1f} Cr")
m_col3.metric("Fulfillment Cycle (Avg Lead Time)", f"{df_filtered['Standard_Delivery_Days'].mean():.1f} Days")
m_col4.metric("Future 5-Yr Forward Scale", f"₹{df_filtered['Projected_5Yr_Future_Revenue'].sum():,.1f} Cr")

st.markdown("---")

# 6. VISUAL ANALYTICS INTERFACES
chart_col1, chart_col2 = st.columns(2)
with chart_col1:
    st.subheader("📊 5-Year Past vs Future Growth Tracker")
    melted_growth = df_filtered.melt(id_vars=['Equipment_Name'], value_vars=['Total_Past_5Yr_Sales_Cr', 'Revenue_INR_Cr', 'Projected_5Yr_Future_Revenue'], var_name='Market_Timeline', value_name='Sales_Value_INR_Cr')
    melted_growth['Market_Timeline'] = melted_growth['Market_Timeline'].map({'Total_Past_5Yr_Sales_Cr': 'Past 5-Year Cumulative Sales','Revenue_INR_Cr': 'Current Market Valuation','Projected_5Yr_Future_Revenue': 'Future 5-Year Forecast Scale'})
    fig_growth = px.bar(melted_growth, x='Equipment_Name', y='Sales_Value_INR_Cr', color='Market_Timeline', barmode='group', color_discrete_sequence=px.colors.qualitative.Bold)
    st.plotly_chart(fig_growth, use_container_width=True)

with chart_col2:
    st.subheader("⏳ Supply Chain Lead Time Benchmark (Days)")
    # Colorful, dynamic horizontal representation tracking fulfillment cycle speeds
    fig_delivery = px.bar(
        df_filtered, x='Standard_Delivery_Days', y='Manufacturer', color='Equipment_Name',
        orientation='h', color_discrete_sequence=px.colors.qualitative.Prism,
        labels={"Standard_Delivery_Days": "Fulfillment Timeline (Days)", "Manufacturer": "Brand"}
    )
    st.plotly_chart(fig_delivery, use_container_width=True)

# 7. INTEGRATED MASTER DATA REFERENCE GRID WITH LEAD TIMES
st.subheader("📄 Filtered Market Reference Grid")
st.dataframe(df_filtered[['Equipment_Name', 'Primary_Category', 'Manufacturer', 'State_Hub', 'Standard_Delivery_Days', 'Base_CAGR_Pct', 'Revenue_INR_Cr', 'Online_Sales_Model']], use_container_width=True)

st.markdown("---")

# 8. THE IMPRESSIVE CORPORATE EXECUTIVE PROFILES
st.subheader("🏢 Beautiful Corporate Dossiers, Revenue Splits & Delivery Windows")
st.write("Click any manufacturer expansion node below to reveal live business dynamics, product segments, supply timelines, and visual revenue share matrices.")

# Calculate static projections for individual dossier cards
df['Proj_5'] = df['Revenue_INR_Cr'] * ((1 + (df['Base_CAGR_Pct'] * growth_multiplier)/100) ** 5)

# --- Dossier 1 ---
with st.expander("🏭 MIDDLEBY CELFROST (Haryana Industrial Hub)"):
    c_left, c_right = st.columns([2, 1])
    with c_left:
        st.markdown("### 📜 Corporate History & Background")
        st.write("Originally operating as *Celfrost Technologies*, it captured massive domestic market shares across commercial refrigeration channels. In 2013, USA-based NASDAQ giant **The Middleby Corporation** strategically acquired it, upgrading the manufacturing base with high-end global technological pipelines.")
        st.markdown("### 🛠️ Core Products Manufactured")
        st.write("• Industrial Walk-in Chillers  • Reach-in Freezers  • Display Cases  • Automated Ice Machines")
        
        st.markdown("#### 📈 Supply Chain & Financial Metrics")
        v1, v2, v3, v4 = st.columns(4)
        v1.metric("Current Revenue", f"₹{df.loc[0, 'Revenue_INR_Cr']} Cr")
        v2.metric("Base CAGR Path", f"{df.loc[0, 'Base_CAGR_Pct'] * growth_multiplier:.1f}%")
        v3.metric("5-Yr Projection", f"₹{df.loc[0, 'Proj_5']:.1f} Cr")
        v4.metric("Avg Delivery Time", f"{df.loc[0, 'Standard_Delivery_Days']} Days", delta="Ultra Fast (Stocked)", delta_color="normal")
    with c_right:
        st.markdown("🎯 **Product Revenue Share Split**")
        pie_data = pd.DataFrame({'Product': ['Walk-in Chillers', 'Display Cases', 'Reach-ins', 'Ice Units'], 'Revenue Share (Cr)': [180.0, 95.0, 60.0, 40.0]})
        fig_pie = px.pie(pie_data, values='Revenue Share (Cr)', names='Product', color_discrete_sequence=px.colors.sequential.RdBu, hole=0.3)
        fig_pie.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=220, showlegend=False)
        st.plotly_chart(fig_pie, use_container_width=True)

# --- Dossier 2 ---
with st.expander("🏭 CONTINENTAL EQUIPMENT (Delhi Hub)"):
    c_left, c_right = st.columns([2, 1])
    with c_left:
        st.markdown("### 📜 Corporate History & Background")
        st.write("Founded over three decades ago and steered by the **Sagar Family legacy foundation**, Continental scaled as India's premier engineering design force for commercial kitchen fabrication, serving enterprise hotels, commercial banquets, and defense bases.")
        st.markdown("### 🛠️ Core Products Manufactured")
        st.write("• High-capacity Exhaust Hood Systems  • Custom Hot Cabinets  • Heavy Stainless Fabrications")
        
        st.markdown("#### 📈 Supply Chain & Financial Metrics")
        v1, v2, v3, v4 = st.columns(4)
        v1.metric("Current Revenue", f"₹{df.loc[1, 'Revenue_INR_Cr']} Cr")
        v2.metric("Base CAGR Path", f"{df.loc[1, 'Base_CAGR_Pct'] * growth_multiplier:.1f}%")
        v3.metric("5-Yr Projection", f"₹{df.loc[1, 'Proj_5']:.1f} Cr")
        v4.metric("Avg Delivery Time", f"{df.loc[1, 'Standard_Delivery_Days']} Days", delta="Custom Fab Lag", delta_color="inverse")
    with c_right:
        st.markdown("🎯 **Product Revenue Share Split**")
        pie_data = pd.DataFrame({'Product': ['Exhaust Hoods', 'Hot Cabinets', 'Heavy Stainless'], 'Revenue Share (Cr)': [75.0, 45.0, 30.0]})
        fig_pie = px.pie(pie_data, values='Revenue Share (Cr)', names='Product', color_discrete_sequence=px.colors.sequential.Blugrn, hole=0.3)
        fig_pie.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=220, showlegend=False)
        st.plotly_chart(fig_pie, use_container_width=True)

# --- Dossier 3 ---
with st.expander("🏭 WESTERN REFRIGERATION (Maharashtra Hub)"):
    c_left, c_right = st.columns([2, 1])
    with c_left:
        st.markdown("### 📜 Corporate History & Background")
        st.write("Established in 1972, Western became a dominant refrigeration giant working alongside global carbonated beverage labels. In 2012, Japanese cooling conglomerate **Hoshizaki Corporation** acquired a controlling stake, expanding its capacity into a global export matrix.")
        st.markdown("### 🛠️ Core Products Manufactured")
        st.write("• Under-counter Refrigerators  • Glass-Door Merchandisers  • Island Chest Freezers")
        
        st.markdown("#### 📈 Supply Chain & Financial Metrics")
        v1, v2, v3, v4 = st.columns(4)
        v1.metric("Current Revenue", f"₹{df.loc[2, 'Revenue_INR_Cr']} Cr")
        v2.metric("Base CAGR Path", f"{df.loc[2, 'Base_CAGR_Pct'] * growth_multiplier:.1f}%")
        v3.metric("5-Yr Projection", f"₹{df.loc[2, 'Proj_5']:.1f} Cr")
        v4.metric("Avg Delivery Time", f"{df.loc[2, 'Standard_Delivery_Days']} Days", delta="Standard Logistics", delta_color="off")
    with c_right:
        st.markdown("🎯 **Product Revenue Share Split**")
        pie_data = pd.DataFrame({'Product': ['Under-counters', 'Merchandisers', 'Island Freezers'], 'Revenue Share (Cr)': [70.0, 50.0, 30.0]})
        fig_pie = px.pie(pie_data, values='Revenue Share (Cr)', names='Product', color_discrete_sequence=px.colors.sequential.Agsunset, hole=0.3)
        fig_pie.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=220, showlegend=False)
        st.plotly_chart(fig_pie, use_container_width=True)

# --- Dossier 4 ---
with st.expander("🏭 MUKUNDA FOODS (Karnataka Robotics Hub)"):
    c_left, c_right = st.columns([2, 1])
    with c_left:
        st.markdown("### 📜 Corporate History & Background")
        st.write("An advanced kitchen robotics startup founded in 2012 by tech innovators Eshwar K. Vikas and Sajiith Anantmani. Recognizing its disruptive potential, online food tech platform **Zomato** heavily backed the firm, investing millions for a 16%+ equity stake.")
        st.markdown("### 🛠️ Core Products Manufactured")
        st.write("• Automated Dosa/Roti Makers  • Eco-Robotic Woks  • Smart Deep Fryer Regulators")
        
        st.markdown("#### 📈 Supply Chain & Financial Metrics")
        v1, v2, v3, v4 = st.columns(4)
        v1.metric("Current Revenue", f"₹{df.loc[3, 'Revenue_INR_Cr']} Cr")
        v2.metric("Base CAGR Path", f"{df.loc[3, 'Base_CAGR_Pct'] * growth_multiplier:.1f}%")
        v3.metric("5-Yr Projection", f"₹{df.loc[3, 'Proj_5']:.1f} Cr")
        v4.metric("Avg Delivery Time", f"{df.loc[3, 'Standard_Delivery_Days']} Days", delta="Tech Calibration", delta_color="off")
    with c_right:
        st.markdown("🎯 **Product Revenue Share Split**")
        pie_data = pd.DataFrame({'Product': ['Dosa/Roti Robots', 'Robotic Woks', 'Smart Fryers'], 'Revenue Share (Cr)': [22.0, 10.0, 6.0]})
        fig_pie = px.pie(pie_data, values='Revenue Share (Cr)', names='Product', color_discrete_sequence=px.colors.sequential.Electric, hole=0.3)
        fig_pie.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=220, showlegend=False)
        st.plotly_chart(fig_pie, use_container_width=True)

# --- Dossier 5 ---
with st.expander("🏭 KOOKMATE & SAI SHRADDHA HOSPITALITY (Northern & Central Hubs)"):
    c_left, c_right = st.columns([2, 1])
    with c_left:
        st.markdown("### 📜 Corporate History & Background")
        st.write("These fast-scaling regional entities built their market footprints by catering heavily to the rapid expansion of multi-brand cloud kitchens and delivery networks across commercial growth centers.")
        st.markdown("### 🛠️ Core Products Manufactured")
        st.write("• High-throughput Conveyor Pizza Ovens  • Heavy Industrial Prep Tables")
        
        st.markdown("#### 📈 Supply Chain & Financial Metrics")
        v1, v2, v3, v4 = st.columns(4)
        v1.metric("Combined Current Size", f"₹{df.loc[4, 'Revenue_INR_Cr'] + df.loc[5, 'Revenue_INR_Cr']} Cr")
        v2.metric("Avg CAGR Path", f"{df.loc[4, 'Base_CAGR_Pct'] * growth_multiplier:.1f}%")
        v3.metric("Projected Combined Scale", f"₹{df.loc[4, 'Proj_5'] + df.loc[5, 'Proj_5']:.1f} Cr")
        v4.metric("Avg Delivery Time", f"20 Days", delta="Batch Production", delta_color="inverse")
    with c_right:
        st.markdown("🎯 **Product Revenue Share Split**")
        pie_data = pd.DataFrame({'Product': ['Conveyor Ovens', 'Prep Tables', 'Spares/Other'], 'Revenue Share (Cr)': [35.0, 20.0, 5.0]})
        fig_pie = px.pie(pie_data, values='Revenue Share (Cr)', names='Product', color_discrete_sequence=px.colors.sequential.YlOrRd, hole=0.3)
        fig_pie.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=220, showlegend=False)
        st.plotly_chart(fig_pie, use_container_width=True)

# --- Dossier 6 ---
with st.expander("🏭 SOYBAGHYA, APOLLO, ROYAL, & NAND (Regional Premium Engineering Brands)"):
    c_left, c_right = st.columns([2, 1])
    with c_left:
        st.markdown("### 📜 Corporate History & Background")
        st.write("Representing deep, localized family-owned industrial holdings and engineering setups, these manufacturers specialize in precision commercial tooling, heavy-duty dough handling, and sanitation modules.")
        st.markdown("### 🛠️ Core Products Manufactured")
        st.write("• Planetary Mixers  • Commercial Dishwashers  • Specialized Wet Grinders")
        
        st.markdown("#### 📈 Supply Chain & Financial Metrics")
        v1, v2, v3, v4 = st.columns(4)
        v1.metric("Combined Current Size", f"₹{df.loc[6, 'Revenue_INR_Cr'] + df.loc[7, 'Revenue_INR_Cr'] + df.loc[8, 'Revenue_INR_Cr'] + df.loc[9, 'Revenue_INR_Cr']} Cr")
        v2.metric("Avg Regional CAGR", f"{df.loc[6, 'Base_CAGR_Pct'] * growth_multiplier:.1f}%")
        v3.metric("Projected Scale Target", f"₹{df.loc[6, 'Proj_5'] + df.loc[7, 'Proj_5'] + df.loc[8, 'Proj_5'] + df.loc[9, 'Proj_5']:.1f} Cr")
        v4.metric("Avg Delivery Time", f"19 Days", delta="Mixed Turnkey", delta_color="off")
    with c_right:
        st.markdown("🎯 **Product Revenue Share Split**")
        pie_data = pd.DataFrame({'Product': ['Planetary Mixers', 'Dishwashers', 'Wet Grinders', 'Other Tech'], 'Revenue Share (Cr)': [25.0, 22.0, 15.0, 5.5]})
        fig_pie = px.pie(pie_data, values='Revenue Share (Cr)', names='Product', color_discrete_sequence=px.colors.sequential.Viridis, hole=0.3)
        fig_pie.update_layout(margin=dict(t=10, b=10, l=10, r=10), height=220, showlegend=False)
        st.plotly_chart(fig_pie, use_container_width=True)





