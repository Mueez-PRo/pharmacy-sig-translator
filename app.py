import streamlit as st
from translator import parse_prescription_shorthand

st.set_page_config(page_title="Rx Tech Workspace", page_icon="💊", layout="wide")

# UPPER LEFT SIDEBAR: DAY SUPPLY CALCULATOR
# ==============================================================================
with st.sidebar:
    st.header("🧮 Day Supply Calculator")
    st.write("Calculate a prescription's duration based on quantity and dosing.")
    
    # User Inputs
    total_qty = st.number_input("Total Quantity Dispensed:", min_value=0.0, step=1.0, value=30.0)
    qty_per_dose = st.number_input("Quantity per Dose:", min_value=0.0, step=0.5, value=1.0)
    doses_per_day = st.number_input("Doses per Day (Frequency):", min_value=0.0, step=1.0, value=1.0)
    
    # The upper-left trigger button
    if st.button("Calculate Day Supply", type="primary"):
        # Prevent division by zero errors
        if qty_per_dose > 0 and doses_per_day > 0:
            daily_total = qty_per_dose * doses_per_day
            day_supply = total_qty / daily_total
            
            # Display results
            st.metric(label="Calculated Supply", value=f"{int(day_supply)} Days")
            st.caption(f"Based on consuming {daily_total} units per day.")
        else:
            st.error("Dose quantity and frequency must be greater than 0.")
            


# ==============================================================================
# MAIN PAGE AREA: RX SHORTHAND TRANSLATOR
# ==============================================================================
st.title("💊 Rx Shorthand Translator")
st.write("data entry workflows for pharmacy technicians.")

user_query = st.text_input(
    "Enter raw script shorthand:", 
    placeholder="e.g., 2 tabs po tid pc prn"
)

if user_query:
    translated_text = parse_prescription_shorthand(user_query)
    
    st.subheader("Patient Label Output:")
    st.success(translated_text)
else:
    st.caption("Enter a shorthand string above to verify output strings dynamically.")
