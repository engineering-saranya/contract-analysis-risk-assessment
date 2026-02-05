import streamlit as st
import warnings
warnings.filterwarnings("ignore")

from core.loader import load_contract
from core.classifier import classify_contract
from core.clause_extractor import extract_clauses
from core.risk_engine import assess_clause_risk, overall_risk, document_risk_score
from core.simplifier import simplify_clause
from core.suggestions import suggest_alternative

st.set_page_config(page_title="Contract Analysis", layout="wide")
st.title("📑 Contract Analysis Bot")

uploaded = st.file_uploader("📄 Upload Contract", type=["pdf", "docx", "txt"])

if uploaded:
    with st.spinner("Analyzing contract..."):
        text = load_contract(uploaded)
        contract_type = classify_contract(text)
        clauses = extract_clauses(text)
        risk = overall_risk(clauses)

    doc_score = document_risk_score(clauses)
    col1, col2, col3 = st.columns([1,1,1])
    with col1:
        st.metric("Contract Type", contract_type)
    with col2:
        st.metric("Overall Risk Level", risk)
    with col3:
        st.metric("Document Risk Score", f"{doc_score}%")

    st.divider()
    st.subheader("📋 Clause Analysis")

    for i, clause in enumerate(clauses[:5]):
        risk_level = assess_clause_risk(clause)
        
        # Risk color coding
        risk_icon = "🔴" if "high" in risk_level.lower() else "🟡" if "medium" in risk_level.lower() else "🟢"
        
        # Show first 2-3 lines only
        clause_preview = " ".join(clause.split()[:30])
        if len(clause.split()) > 30:
            clause_preview += "..."
        
        col1, col2, col3, col4 = st.columns([0.5, 2, 1.5, 1.5])
        with col1:
            st.markdown(f"### {risk_icon}")
        with col2:
            st.markdown(f"**Clause {i+1}**")
            st.write(clause_preview)
        with col3:
            st.info(f"**Risk:**\n{risk_level}")
        with col4:
            st.warning(f"**💡 Tip:**\n{suggest_alternative(clause)[:80]}")
