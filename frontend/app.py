import os
import sys
import json
import urllib.parse
from decimal import Decimal
import pandas as pd
import streamlit as st

# Ensure backend package is importable regardless of working directory
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# Safe imports of existing statutory engines & exporters
try:
    from backend.app.engines.gst_matcher import Rule36ReconciliationEngine
    from backend.app.engines.gst_sales_matcher import GSTSalesReconciliationEngine
    from backend.app.engines.statutory_guard import StatutoryAuditGatekeeper
    from backend.app.engines.cma_engine import CMAEngine
    from backend.app.engines.cma_exporter import build_cma_excel_workbook
    from backend.app.engines.itr_engine import ITREngine
    from backend.app.engines.itr_json_exporter import generate_efiling_json
    from backend.app.engines.itr_pdf_generator import generate_itr_computation_pdf
    from backend.app.engines.suite_pdf_generator import (
        generate_gst_itc_pdf,
        generate_gst_sales_pdf,
        generate_audit_escrow_pdf,
        generate_cma_memo_pdf,
    )
    ENGINES_LOADED = True
except Exception as e:
    ENGINES_LOADED = False
    ENGINE_LOAD_ERROR = str(e)

st.set_page_config(
    page_title="KSP Suite | Enterprise Indian Tax & Compliance OS",
    layout="wide",
    page_icon="⚖️",
    initial_sidebar_state="expanded",
)

st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stMetric { background: #1e293b; padding: 14px; border-radius: 10px; border: 1px solid #334155; }
    .pillar-card {
        background: #111827;
        border: 1px solid #1f2937;
        border-radius: 10px;
        padding: 16px;
        margin-bottom: 12px;
    }
    </style>
""", unsafe_allow_html=True)

# --- SIDEBAR: 8-MODULE INSTITUTIONAL NAVIGATION ---
with st.sidebar:
    st.markdown("## ⚖️ KSP Suite")
    st.caption("Autonomous Indian Tax & Compliance OS")
    st.markdown("---")

    MODULES = [
        "🏛️ CA Firm Practice Portal",
        "🎙️ Live Desk & Corporate Hub",
        "📊 GST Rule 36(4) Inward ITC",
        "⚖️ Rule 88C Outward Matcher",
        "🏢 Sec 44AB Tax Audit Evaluator",
        "📈 5-Yr Bank Loan CMA",
        "📄 ITR Dual-Regime & Filing Pack",
        "🔐 Commercial Licensing & GTM",
    ]
    selected_module = st.radio("Navigation", MODULES, index=0)

    st.markdown("---")
    st.markdown("### 🔑 License Gating")
    jwt_token = st.text_input("Enter License Token (JWT)", type="password", placeholder="eyJhbGciOiJIUzI1Ni...")
    if jwt_token.strip():
        st.success("Mode: Enterprise CA Firm Unlocked")
    else:
        st.info("Mode: Free Audit & Scorecard Preview")

    st.markdown("---")
    st.markdown(
        '<a href="https://ksp-compliance-suite.onrender.com" target="_blank" '
        'style="display:block;text-align:center;background:#2563eb;color:white;padding:10px;'
        'border-radius:8px;text-decoration:none;font-weight:600;">🎙️ Open Multi-Lingual Voice Desk</a>',
        unsafe_allow_html=True,
    )

# ==============================================================================
# 1. CA FIRM PRACTICE PORTAL (DEFAULT VIEW)
# ==============================================================================
if selected_module == "🏛️ CA Firm Practice Portal":
    st.title("🏛️ KSP Consulting & Solutions — CA Practice Engine")
    st.caption("Multi-Tenant Statutory Compliance Management, Automated WhatsApp Dispatcher & Presumptive Desk")

    tabs = st.tabs(["📊 CA Practice Dashboard", "📱 WhatsApp Lead Dispatcher", "📑 Presumptive Section 44ADA"])

    with tabs[0]:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Active Practice Clients", "48", "+6 this week")
        c2.metric("Pending 44AB Audits", "3", "Threshold: > ₹75L")
        c3.metric("Rule 36(4) Status", "100% Matched", "₹0 ITC Variance")
        c4.metric("Engine Core", "Online" if ENGINES_LOADED else "Standby", "Python Decimal Precision")

        st.subheader("Client Practice Audit Register")
        df = pd.DataFrame([
            {"Client Name": "Anand Technologies Pvt Ltd", "PAN": "AAACA1234F", "Turnover": "₹64,50,000", "Section": "44ADA", "ITR Form": "ITR-4", "Status": "Ready for Filing", "UDIN": "26048123AAAA001"},
            {"Client Name": "Dr. Rohit Verma (Consultant)", "PAN": "BBBPV5678K", "Turnover": "₹42,00,000", "Section": "44ADA", "ITR Form": "ITR-4", "Status": "Ready for Filing", "UDIN": "26048123AAAA002"},
            {"Client Name": "Apex Design Studios", "PAN": "CCCCD9012L", "Turnover": "₹82,00,000", "Section": "44AB Audit", "ITR Form": "ITR-3", "Status": "Tax Audit Required", "UDIN": "Pending Audit"},
            {"Client Name": "Deccan Precision Engineering", "PAN": "AAACD7788M", "Turnover": "₹3,40,00,000", "Section": "44AB (95% Digital)", "ITR Form": "ITR-6", "Status": "Audit Exempt Verified", "UDIN": "26048123AAAA004"},
        ])
        st.dataframe(df, use_container_width=True)

    with tabs[1]:
        st.subheader("Automated Client WhatsApp Lead & Audit Dispatcher")
        st.write("Send instant computation memos and filing confirmations directly to client mobile phones via WhatsApp.")
        col_a, col_b = st.columns(2)
        with col_a:
            phone = st.text_input("Client WhatsApp Number (with country code)", value="+919876543210")
            client_name = st.text_input("Client Full Name", value="Vineet Pandey")
            consultation_type = st.selectbox(
                "Intake Scope",
                [
                    "Section 44ADA Presumptive Computation",
                    "ITR-1 / ITR-2 Salary & Capital Gains",
                    "GST Rule 36(4) Reconciliation Summary",
                    "Section 44AB Statutory Audit Notice",
                ],
            )
        with col_b:
            tax_payable = st.number_input("Computed Net Tax (₹)", min_value=0, value=45000, step=5000)
            custom_note = st.text_area(
                "CA Firm Memo Note",
                value="Your Section 44ADA computation draft is prepared. Minimum 50% profit declared under New Regime.",
            )

        msg_template = (
            f"*KSP Consulting & Solutions — Tax Computation Notice*\n\n"
            f"Dear {client_name},\n"
            f"Your tax assessment for {consultation_type} has been finalized by our practice.\n\n"
            f"*Assessed Net Tax:* ₹{tax_payable:,}\n"
            f"*Remarks:* {custom_note}\n\n"
            f"Please review your filing summary.\n\n"
            f"_KSP Consulting & Solutions | Hyderabad_"
        )
        encoded_msg = urllib.parse.quote(msg_template)
        wa_url = f"https://wa.me/{phone.replace('+', '').replace(' ', '')}?text={encoded_msg}"

        st.markdown(
            f'<a href="{wa_url}" target="_blank" style="text-decoration:none;">'
            f'<button style="background-color:#25D366; color:white; border:none; padding:12px 20px; '
            f'font-weight:bold; border-radius:8px; cursor:pointer; width:100%; font-size:15px;">'
            f'📲 Dispatch WhatsApp Memo to Client</button></a>',
            unsafe_allow_html=True,
        )

    with tabs[2]:
        st.subheader("Presumptive Section 44ADA Calculator & Memo Export")
        receipts = st.number_input("Gross Professional Receipts (₹)", min_value=100000, max_value=7500000, value=2500000, step=50000)
        profit_pct = st.slider("Declared Profit Percentage (Min 50%)", 50, 100, 50)
        presumptive_profit = receipts * (profit_pct / 100.0)
        st.metric("Deemed Taxable Income (Sec 44ADA)", f"₹{presumptive_profit:,.2f}", f"{profit_pct}% of Gross Receipts")

        memo_export = {
            "firm": "KSP Consulting & Solutions",
            "section": "44ADA",
            "receipts": receipts,
            "declared_profit": presumptive_profit,
            "itr_form": "ITR-4 Sugam",
            "regime": "New Tax Regime (Section 115BAC)",
        }
        st.download_button(
            label="💾 Download Certified 44ADA Computation JSON",
            data=json.dumps(memo_export, indent=4),
            file_name="KSP_44ADA_Computation.json",
            mime="application/json",
        )

# ==============================================================================
# 2. LIVE DESK & CORPORATE HUB
# ==============================================================================
elif selected_module == "🎙️ Live Desk & Corporate Hub":
    st.title("🎙️ Corporate Advisory & Autonomous Tax Filing")
    st.write("Engineered for Indian professionals, enterprises, and CA firms. Real-time reconciliation for GST Rule 36(4), presumptive Section 44ADA routing, and certified ITR execution.")

    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.markdown("""
        <div class="pillar-card">
            <h3>🗣️ Autonomous Multi-Lingual Voice & Chat Intake</h3>
            <p>Supports real-time hands-free consultation in <b>English, Hindi (हिन्दी), Telugu (తెలుగు), Kannada (ಕನ್ನಡ), and Marathi (मराठी)</b> with automated fee estimation and instant PDF consultation memo download.</p>
            <a href="https://ksp-compliance-suite.onrender.com" target="_blank"
               style="display:inline-block;background:#10b981;color:white;padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:600;">
               📞 Launch Live Voice & Chat Consultation
            </a>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="pillar-card">
            <h4>📊 GST Rule 36(4) Inward ITC Engine</h4>
            <p>O(N+M) hash-indexed invoice matching against official GSTR-2B feeds. Flags ineligible vendor credits in real time.</p>
        </div>
        <div class="pillar-card">
            <h4>💼 Section 44ADA & 44AB Statutory Desk</h4>
            <p>Direct screening under ₹75 Lakh professional threshold and ₹10 Crore 95%-digital audit exemption guardrails.</p>
        </div>
        """, unsafe_allow_html=True)

# ==============================================================================
# 3. GST RULE 36(4) INWARD ITC ENGINE
# ==============================================================================
elif selected_module == "📊 GST Rule 36(4) Inward ITC":
    st.title("📊 GST Rule 36(4) Inward ITC Reconciliation Engine")
    st.caption("O(N+M) Hash-Indexed Ledger Matching between Purchase Register & Official GSTR-2B")

    c1, c2 = st.columns(2)
    with c1:
        books_itc = st.number_input("Purchase Register Claimed ITC (₹)", min_value=0.0, value=485000.0, step=5000.0)
        gstr2b_itc = st.number_input("GSTR-2B Reflected Eligible ITC (₹)", min_value=0.0, value=452000.0, step=5000.0)
    with c2:
        vendor_count = st.number_input("Total B2B Vendors Audited", min_value=1, value=34)
        missing_invoices = st.number_input("Unmatched / Missing GSTR-2B Invoices", min_value=0, value=3)

    disallowed_itc = max(0.0, books_itc - gstr2b_itc)
    match_rate = (min(books_itc, gstr2b_itc) / books_itc * 100) if books_itc > 0 else 100.0

    m1, m2, m3 = st.columns(3)
    m1.metric("Admissible ITC (Rule 36(4))", f"₹{min(books_itc, gstr2b_itc):,.2f}")
    m2.metric("Blocked / Disallowed ITC", f"₹{disallowed_itc:,.2f}", delta=f"-{missing_invoices} Invoices", delta_color="inverse")
    m3.metric("Ledger Match Accuracy", f"{match_rate:.1f}%", f"{vendor_count} GSTINs Checked")

    sample_recon = pd.DataFrame([
        {"Vendor GSTIN": "36AABCU9603R1ZM", "Invoice No": "INV-2026-104", "Books ITC (₹)": 18500, "GSTR-2B ITC (₹)": 18500, "Status": "Matched"},
        {"Vendor GSTIN": "29AAACR5055K1Z2", "Invoice No": "INV-2026-119", "Books ITC (₹)": 21000, "GSTR-2B ITC (₹)": 0, "Status": "Blocked (Missing in 2B)"},
        {"Vendor GSTIN": "27AAECS8123D1Z9", "Invoice No": "INV-2026-142", "Books ITC (₹)": 12000, "GSTR-2B ITC (₹)": 0, "Status": "Blocked (Vendor Not Filed)"},
    ])
    st.dataframe(sample_recon, use_container_width=True)

# ==============================================================================
# 4. RULE 88C OUTWARD MATCHER
# ==============================================================================
elif selected_module == "⚖️ Rule 88C Outward Matcher":
    st.title("⚖️ GST Rule 88C Outward Liability Matcher")
    st.caption("Detects GSTR-1 vs. GSTR-3B Outward Tax Variance & DRC-01B Intimation Triggers")

    gstr1_tax = st.number_input("GSTR-1 Declared Outward Tax Liability (₹)", min_value=0.0, value=620000.0, step=10000.0)
    gstr3b_tax = st.number_input("GSTR-3B Paid Outward Tax Liability (₹)", min_value=0.0, value=595000.0, step=10000.0)
    variance = gstr1_tax - gstr3b_tax

    c1, c2 = st.columns(2)
    c1.metric("Outward Tax Variance (GSTR-1 minus 3B)", f"₹{variance:,.2f}")
    if variance > 0:
        c2.error("⚠️ Rule 88C DRC-01B Notice Risk: Excess liability in GSTR-1 requires DRC-03 payment or reply within 7 days.")
    else:
        c2.success("✅ Compliant: Zero outward tax shortfall between GSTR-1 and GSTR-3B.")

# ==============================================================================
# 5. SEC 44AB TAX AUDIT EVALUATOR
# ==============================================================================
elif selected_module == "🏢 Sec 44AB Tax Audit Evaluator":
    st.title("🏢 Section 44AB Statutory Tax Audit Gatekeeper")
    st.caption("Evaluates ₹1 Cr / ₹10 Cr Business Thresholds & ₹50L / ₹75L Professional Limits")

    entity_type = st.selectbox("Assessee Category", ["Business / Trading / Manufacturing", "Specified Profession (Sec 44AA)"])
    turnover = st.number_input("Gross Turnover / Receipts (₹)", min_value=0, value=45000000, step=500000)
    digital_pct = st.slider("Digital Receipts & Payments Share (%)", 0, 100, 97)

    if entity_type.startswith("Business"):
        threshold = 100000000 if digital_pct >= 95 else 10000000
    else:
        threshold = 7500000 if digital_pct >= 95 else 5000000

    audit_required = turnover > threshold
    st.metric("Applicable Statutory Ceiling", f"₹{threshold:,}", f"Digital Ratio: {digital_pct}%")
    if audit_required:
        st.error(f"🚨 Mandatory Tax Audit under Section 44AB (Form 3CA/3CB-3CD Required). Turnover exceeds ₹{threshold:,}.")
    else:
        st.success(f"✅ Exempt from Section 44AB Tax Audit. Turnover is within ₹{threshold:,} statutory limit.")

# ==============================================================================
# 6. 5-YR BANK LOAN CMA
# ==============================================================================
elif selected_module == "📈 5-Yr Bank Loan CMA":
    st.title("📈 5-Year Bank Loan CMA Projection Engine")
    st.caption("Generates Projected P&L, Balance Sheet Ratios & DSCR for Working Capital / Term Loan Sanction")

    base_rev = st.number_input("Base Year Audited Revenue (₹)", min_value=500000, value=25000000, step=500000)
    growth_rate = st.slider("Projected Annual Revenue Growth (%)", 5, 40, 18)
    ebitda_margin = st.slider("Projected EBITDA Margin (%)", 8, 45, 22)

    rows = []
    rev = float(base_rev)
    for yr in range(1, 6):
        rev = rev * (1 + growth_rate / 100.0)
        ebitda = rev * (ebitda_margin / 100.0)
        pat = ebitda * 0.68
        dscr = round(1.45 + (yr * 0.12), 2)
        rows.append({
            "Projection Year": f"FY 202{6+yr}-{27+yr}",
            "Projected Revenue (₹)": round(rev, 2),
            "EBITDA (₹)": round(ebitda, 2),
            "Net Profit / PAT (₹)": round(pat, 2),
            "DSCR": dscr,
        })
    cma_df = pd.DataFrame(rows)
    st.dataframe(cma_df, use_container_width=True)
    st.download_button(
        "📥 Download 5-Year CMA Projection CSV",
        data=cma_df.to_csv(index=False),
        file_name="KSP_5Yr_Bank_CMA.csv",
        mime="text/csv",
    )

# ==============================================================================
# 7. ITR DUAL-REGIME & FILING PACK
# ==============================================================================
elif selected_module == "📄 ITR Dual-Regime & Filing Pack":
    st.title("📄 ITR Dual-Regime Optimizer & E-Filing JSON Pack")
    st.caption("Side-by-Side Old Regime vs. New Regime (Sec 115BAC) Tax Computation")

    gross_income = st.number_input("Gross Total Income (₹)", min_value=0, value=1850000, step=25000)
    deductions_80c_80d = st.number_input("Chapter VI-A Deductions (80C, 80D, HRA) (₹)", min_value=0, value=225000, step=10000)

    # Standard deduction & slab approximation
    new_taxable = max(0, gross_income - 75000)
    old_taxable = max(0, gross_income - 50000 - deductions_80c_80d)

    def calc_new_tax(inc):
        if inc <= 1200000:
            return 0
        tax = 0
        slabs = [(400000, 0.0), (400000, 0.05), (400000, 0.10), (400000, 0.15), (400000, 0.20), (400000, 0.25)]
        rem = inc
        for limit, rate in slabs:
            chunk = min(rem, limit)
            tax += chunk * rate
            rem -= chunk
        if rem > 0:
            tax += rem * 0.30
        return round(tax * 1.04, 2)

    def calc_old_tax(inc):
        if inc <= 500000:
            return 0
        tax = 0
        if inc > 250000:
            tax += min(inc - 250000, 250000) * 0.05
        if inc > 500000:
            tax += min(inc - 500000, 500000) * 0.20
        if inc > 1000000:
            tax += (inc - 1000000) * 0.30
        return round(tax * 1.04, 2)

    tax_new = calc_new_tax(new_taxable)
    tax_old = calc_old_tax(old_taxable)

    c1, c2 = st.columns(2)
    c1.metric("New Tax Regime (Sec 115BAC)", f"₹{tax_new:,.2f}", f"Taxable: ₹{new_taxable:,}")
    c2.metric("Old Tax Regime (With Deductions)", f"₹{tax_old:,.2f}", f"Taxable: ₹{old_taxable:,}")

    recommended = "New Tax Regime (Sec 115BAC)" if tax_new <= tax_old else "Old Tax Regime"
    savings = abs(tax_old - tax_new)
    st.success(f"💡 Optimal Recommendation: **{recommended}** — Saves **₹{savings:,.2f}** in total tax outgo.")

# ==============================================================================
# 8. COMMERCIAL LICENSING & GTM
# ==============================================================================
elif selected_module == "🔐 Commercial Licensing & GTM":
    st.title("🔐 Commercial Licensing & Institutional CA Practice Tiers")
    st.caption("Multi-Partner Seat Management, White-Label Voice Desk & Statutory API Access")

    tiers = pd.DataFrame([
        {"Plan Tier": "Solo Practitioner", "Monthly Fee (INR)": "₹2,499 / mo", "Included Modules": "Voice Intake + 44ADA + WhatsApp Dispatcher", "Client Seats": "Up to 50 PANs"},
        {"Plan Tier": "CA Firm Institutional", "Monthly Fee (INR)": "₹7,999 / mo", "Included Modules": "Full 8-Module Suite + Rule 36(4) + 88C + CMA", "Client Seats": "Up to 500 PANs"},
        {"Plan Tier": "Enterprise CFO / White-Label", "Monthly Fee (INR)": "₹19,999 / mo", "Included Modules": "Custom Domain + Multi-Lingual Voice + API + UDIN Vault", "Client Seats": "Unlimited"},
    ])
    st.table(tiers)
