import streamlit as st
import pandas as pd
import hashlib
import json
import plotly.express as px

st.set_page_config(
    page_title="AI Supply Chain & Model Provenance Assurance Lab",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #101D35;
}
[data-testid="stMetric"] {
    background-color: #173C63;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #3988E8;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ AI Supply Chain & Model Provenance Assurance Lab")
st.caption("Trust the model. Verify the components. Govern the dependencies.")

st.markdown("""
This laboratory simulates AI supply-chain assurance within a fictional
financial institution, Meridian Financial Group.
""")

models = pd.DataFrame([
    {"Model": "AML Transaction Monitor", "Approved Version": "2.1.0",
     "Deployed Version": "2.1.0", "Owner": "Financial Crime",
     "Status": "Verified"},
    {"Model": "Customer Risk Engine", "Approved Version": "1.4.0",
     "Deployed Version": "1.5.0", "Owner": "Compliance",
     "Status": "Version Mismatch"},
    {"Model": "Fraud Detection Engine", "Approved Version": "3.0.0",
     "Deployed Version": "3.0.0", "Owner": "Payments",
     "Status": "Verified"},
    {"Model": "Customer Onboarding AI", "Approved Version": "1.2.0",
     "Deployed Version": "1.2.1", "Owner": "Operations",
     "Status": "Unapproved Change"}
])

vendors = pd.DataFrame([
    {"Vendor": "Meridian AI Systems", "Criticality": "High",
     "Assurance": "Current"},
    {"Vendor": "Vector Analytics", "Criticality": "High",
     "Assurance": "Expired"},
    {"Vendor": "Cloud Intelligence Ltd", "Criticality": "Medium",
     "Assurance": "Current"},
    {"Vendor": "DataSphere Technologies", "Criticality": "High",
     "Assurance": "Incomplete"}
])

dependencies = pd.DataFrame([
    {"Package": "pandas", "Version": "2.2.1", "Severity": "Low",
     "AI System": "AML Transaction Monitor"},
    {"Package": "numpy", "Version": "1.26.0", "Severity": "Medium",
     "AI System": "Customer Risk Engine"},
    {"Package": "requests", "Version": "2.19.0", "Severity": "Critical",
     "AI System": "Fraud Detection Engine"},
    {"Package": "scikit-learn", "Version": "1.3.0", "Severity": "High",
     "AI System": "Customer Onboarding AI"},
    {"Package": "pillow", "Version": "10.0.0", "Severity": "Medium",
     "AI System": "AML Transaction Monitor"},
    {"Package": "streamlit", "Version": "1.30.0", "Severity": "Low",
     "AI System": "Customer Risk Engine"}
])

datasets = pd.DataFrame([
    {"Dataset": "AML Historical Transactions", "Owner": "Financial Crime",
     "Provenance": "Verified"},
    {"Dataset": "Customer Risk Labels", "Owner": "Compliance",
     "Provenance": "Incomplete"},
    {"Dataset": "Fraud Training Records", "Owner": "Payments",
     "Provenance": "Verified"},
    {"Dataset": "Customer Onboarding Corpus", "Owner": "Operations",
     "Provenance": "Unverified"}
])

tabs = st.tabs([
    "AI Asset & Model Registry",
    "Vendor Risk",
    "Model & Dataset Provenance",
    "Dependency Monitoring",
    "Incident Simulator",
    "Board Assurance"
])

with tabs[0]:
    st.header("AI Asset & Model Registry")
    st.dataframe(models, use_container_width=True, hide_index=True)

    st.subheader("Model Version Integrity Checker")

    selected_model = st.selectbox(
        "Select a model",
        models["Model"].tolist()
    )

    record = models[models["Model"] == selected_model].iloc[0]

    approved = record["Approved Version"]
    deployed = record["Deployed Version"]

    st.write("Approved version:", approved)
    st.write("Deployed version:", deployed)

    approved_hash = hashlib.sha256(
        approved.encode()
    ).hexdigest()

    deployed_hash = hashlib.sha256(
        deployed.encode()
    ).hexdigest()

    st.write("Approved SHA-256:", approved_hash)
    st.write("Deployed SHA-256:", deployed_hash)

    if approved_hash == deployed_hash:
        st.success("Integrity check passed. Versions match.")
    else:
        st.error("Integrity exception detected. Versions do not match.")
        st.warning("Recommended action: HOLD pending investigation and approval.")

with tabs[1]:
    st.header("Third-Party Vendor Risk Assessment")
    st.dataframe(vendors, use_container_width=True, hide_index=True)

    expired = (vendors["Assurance"] == "Expired").sum()
    incomplete = (vendors["Assurance"] == "Incomplete").sum()

    c1, c2 = st.columns(2)
    c1.metric("Expired Assurance", int(expired))
    c2.metric("Incomplete Assurance", int(incomplete))

with tabs[2]:
    st.header("Model & Dataset Provenance")

    st.subheader("Dataset Lineage")
    st.dataframe(datasets, use_container_width=True, hide_index=True)

    st.subheader("Model Provenance")
    st.info(
        "Provenance records will be expanded to include model origin, "
        "supplier, owner, version, evidence and approval history."
    )

with tabs[3]:
    st.header("Dependency Vulnerability & Change Monitoring")

    st.dataframe(dependencies, use_container_width=True, hide_index=True)

    counts = dependencies["Severity"].value_counts().reset_index()
    counts.columns = ["Severity", "Count"]

    fig = px.bar(
        counts,
        x="Severity",
        y="Count",
        title="Synthetic Dependency Findings"
    )

    st.plotly_chart(fig, use_container_width=True)

    critical = (dependencies["Severity"] == "Critical").sum()
    high = (dependencies["Severity"] == "High").sum()

    c1, c2 = st.columns(2)
    c1.metric("Critical Dependencies", int(critical))
    c2.metric("High Severity Dependencies", int(high))

with tabs[4]:
    st.header("AI Supply-Chain Incident Simulator")

    scenario = st.selectbox(
        "Choose a simulated incident",
        [
            "Compromised Software Dependency",
            "Unapproved Model Update",
            "Unverified Training Dataset",
            "Third-Party Vendor Assurance Failure"
        ]
    )

    if st.button("Simulate Incident", type="primary"):
        if scenario == "Compromised Software Dependency":
            st.error("CRITICAL: Simulated dependency compromise detected.")
            st.warning("Recommended response: isolate affected AI application.")
        elif scenario == "Unapproved Model Update":
            st.error("Model update does not match the approved registry.")
            st.warning("Recommended response: suspend deployment pending verification.")
        elif scenario == "Unverified Training Dataset":
            st.error("Dataset provenance evidence is insufficient.")
            st.warning("Recommended response: escalate for provenance review.")
        else:
            st.error("Third-party assurance evidence has failed.")
            st.warning("Recommended response: reassess vendor risk and service dependency.")

        st.info("This is a synthetic incident. No real system is affected.")

with tabs[5]:
    st.header("Board Assurance & Risk Dashboard")

    provenance_verified = (
        datasets["Provenance"] == "Verified"
    ).sum()

    version_matches = (
        models["Approved Version"] == models["Deployed Version"]
    ).sum()

    critical_vulnerabilities = (
        dependencies["Severity"] == "Critical"
    ).sum()

    expired_vendor_assurance = (
        vendors["Assurance"] == "Expired"
    ).sum()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Version Compliance", f"{version_matches}/{len(models)}")
    c2.metric("Verified Datasets", f"{provenance_verified}/{len(datasets)}")
    c3.metric("Critical Dependencies", int(critical_vulnerabilities))
    c4.metric("Expired Vendor Assurance", int(expired_vendor_assurance))

    st.subheader("Model Version Exceptions")
    exceptions = models[
        models["Approved Version"] != models["Deployed Version"]
    ]
    st.dataframe(exceptions, use_container_width=True, hide_index=True)

    st.subheader("Governance Priorities")

    st.markdown("""
    - Investigate model version mismatches.
    - Remediate critical dependency exposures.
    - Obtain missing dataset provenance evidence.
    - Renew expired third-party assurance.
    - Maintain documented approval and escalation records.
    """)

st.divider()

st.caption(
    "Synthetic data only | Educational AI Governance Laboratory | "
    "No real systems, vendors, vulnerabilities or transactions are assessed."
)
