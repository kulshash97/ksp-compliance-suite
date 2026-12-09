import streamlit as st
import pandas as pd
import requests
import json
import urllib.parse

st.set_page_config(page_title="KSP Practice Suite", layout="wide", page_icon="⚖️")

st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stMetric { background: #1e293b; padding: 12px; border-radius: 8px; border: 1px solid #334155; }
    </style>
""", unsafe_allow_html=True)

st.title("⚖️ KSP Consulting & Solutions — CA Practice Engine")
st.caption("Statutory Compliance Management, Automated WhatsApp Lead Dispatcher & Presumptive Tax Engine")

tabs = st.tabs(["📊 CA Practice Dashboard", "📱 WhatsApp Lead Dispatcher", "📑 Presumptive Section 44ADA"])

with tabs[0]:
    c1, c2, c3 = st.columns(3)
    c1.metric("Active Practice Clients", "48", "+6 this week")
    c2.metric("Pending 44AB Audits", "3", "Threshold: > ₹75L")
    c3.metric("Rule 36(4) Reconciliation", "100% Matched", "₹0 ITC Variance")

    st.subheader("Client Practice Audit Register")
    df = pd.DataFrame([
        {"Client Name": "Anand Technologies Pvt Ltd", "PAN": "AAACA1234F", "Turnover": "₹64,50,000", "Section": "44ADA", "ITR Form": "ITR-4", "Status": "Ready for Filing", "UDIN": "26048123AAAA001"},
        {"Client Name": "Dr. Rohit Verma (Consultant)", "PAN": "BBBPV5678K", "Turnover": "₹42,00,000", "Section": "44ADA", "ITR Form": "ITR-4", "Status": "Ready for Filing", "UDIN": "26048123AAAA002"},
        {"Client Name": "Apex Design Studios", "PAN": "CCCCD9012L", "Turnover": "₹82,00,000", "Section": "44AB Audit", "ITR Form": "ITR-3", "Status": "Tax Audit Required", "UDIN": "Pending Audit"}
    ])
    st.dataframe(df, use_container_width=True)

with tabs[1]:
    st.subheader("Automated Client WhatsApp Lead & Audit Dispatcher")
    st.write("Send instant computation memos and filing confirmations directly to client mobile phones via WhatsApp Web API.")
    
    col_a, col_b = st.columns(2)
    with col_a:
        phone = st.text_input("Client WhatsApp Number (with country code)", value="+919876543210")
        client_name = st.text_input("Client Full Name", value="Vineet Pandey")
        consultation_type = st.selectbox("Intake Scope", ["Section 44ADA Presumptive Computation", "ITR-1 / ITR-2 Salary & Capital Gains", "GST Rule 36(4) Reconciliation Summary"])
    
    with col_b:
        tax_payable = st.number_input("Computed Net Tax (₹)", min_value=0, value=45000, step=5000)
        custom_note = st.text_area("CA Firm Memo Note", value="Your Section 44ADA computation draft is prepared. Minimum 50% profit declared under New Regime.")

    msg_template = f"*KSP Consulting & Solutions — Tax Computation Notice*\n\nDear {client_name},\nYour tax assessment for {consultation_type} has been finalized by our practice.\n\n*Assessed Net Tax:* ₹{tax_payable:,}\n*Remarks:* {custom_note}\n\nPlease review your filing summary.\n\n_KSP Consulting & Solutions | Hyderabad_"
    encoded_msg = urllib.parse.quote(msg_template)
    wa_url = f"https://wa.me/{phone.replace('+', '').replace(' ', '')}?text={encoded_msg}"

    st.markdown(f"""
        <a href="{wa_url}" target="_blank" style="text-decoration:none;">
            <button style="background-color:#25D366; color:white; border:none; padding:10px 20px; font-weight:bold; border-radius:8px; cursor:pointer; width:100%;">
                <i class="fa fa-whatsapp"></i> Dispatch WhatsApp Memo to Client
            </button>
        </a>
    """, unsafe_allow_html=True)

with tabs[2]:
    st.subheader("Presumptive Section 44ADA Calculator & Memo Export")
    receipts = st.number_input("Gross Professional Receipts (₹)", min_value=100000, max_value=7500000, value=2500000, step=50000)
    profit_pct = st.slider("Declared Profit Percentage (Min 50%)", 50, 100, 50)
    
    presumptive_profit = receipts * (profit_pct / 100.0)
    st.write(f"**Deemed Taxable Income:** ₹{presumptive_profit:,.2f}")
    
    if st.button("Generate & Download Statutory Filing JSON"):
        memo_export = {
            "firm": "KSP Consulting & Solutions",
            "section": "44ADA",
            "receipts": receipts,
            "declared_profit": presumptive_profit,
            "itr_form": "ITR-4 Sugam",
            "regime": "New Tax Regime (Section 115BAC)"
        }
        st.download_button(
            label="💾 Download Certified Tax Computation JSON",
            data=json.dumps(memo_export, indent=4),
            file_name="KSP_44ADA_Computation.json",
            mime="application/json"
        )
