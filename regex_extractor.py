import streamlit as st
import re
import pandas as pd

st.set_page_config(page_title="Regex Data Sniper", layout="wide", page_icon="🕵️‍♂️")

st.title("🕵️‍♂️ Regex Data Sniper")
st.markdown("Extract structured data (Emails, Phone Numbers, URLs) from messy text blocks instantly.")

text_input = st.text_area("Paste your messy text here:", height=250, placeholder="Contact us at info@example.com or support@company.in. Call 9876543210 or visit https://www.example.com...")

extract_type = st.radio("What do you want to extract?", ["📧 Emails", "📱 Phone Numbers (10-12 digits)", "🔗 URLs / Links"])

if st.button("🚀 Extract Data", type="primary"):
    if text_input:
        extracted_data = []
        
        if extract_type == "📧 Emails":
            # Regex pattern for Email
            pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
            extracted_data = re.findall(pattern, text_input)
            
        elif extract_type == "📱 Phone Numbers (10-12 digits)":
            # Regex pattern for Phones (Basic Indian/International)
            pattern = r'\+?\d{10,12}'
            extracted_data = re.findall(pattern, text_input)
            
        elif extract_type == "🔗 URLs / Links":
            # Regex pattern for URLs
            pattern = r'https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+'
            extracted_data = re.findall(pattern, text_input)

        # Remove duplicates
        extracted_data = list(set(extracted_data))
        
        if extracted_data:
            st.success(f"🎯 Successfully extracted {len(extracted_data)} unique items!")
            df = pd.DataFrame(extracted_data, columns=["Extracted Values"])
            st.dataframe(df, use_container_width=True)
            
            # Download button
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button("⬇️ Download CSV", csv, "extracted_data.csv", "text/csv")
        else:
            st.warning("No matches found in the text based on your selection.")
    else:
        st.error("Please paste some text first!")
