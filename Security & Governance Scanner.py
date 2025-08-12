import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load your data
@st.cache_data
def load_data():
    # Replace with your actual data source
    return pd.read_csv("security_governance_data.csv")

df = load_data()

st.title("🔐 Security & Governance Scanner Dashboard")

# Sidebar filters
st.sidebar.header("Filters")
selected_role = st.sidebar.selectbox("Select Role", options=df["Role"].unique())
selected_user = st.sidebar.selectbox("Select User", options=df["User"].unique())

# Role-to-user mapping heatmap
st.subheader("Role-to-User Privilege Heatmap")
pivot_table = df.pivot_table(index="Role", columns="User", values="PrivilegeLevel", aggfunc="mean", fill_value=0)

fig, ax = plt.subplots(figsize=(10, 6))
sns.heatmap(pivot_table, cmap="YlGnBu", annot=True, fmt=".1f", ax=ax)
st.pyplot(fig)

# Overly permissive roles
st.subheader("Overly Permissive Roles")
permissive_roles = df[df["PrivilegeLevel"] > 8]  # Threshold can be adjusted
st.dataframe(permissive_roles)

# Unused access
st.subheader("Unused Access")
unused_access = df[df["LastAccessed"].isna()]
st.dataframe(unused_access)

# Missing masking policies or row-level security
st.subheader("Missing Masking or Row-Level Security")
missing_policies = df[(df["MaskingPolicy"].isna()) | (df["RowLevelSecurity"].isna())]
st.dataframe(missing_policies)

# Sensitive data and compliance risks
st.subheader("Sensitive Data & Compliance Risks")
sensitive_data = df[df["ContainsSensitiveData"] == True]
compliance_issues = sensitive_data[sensitive_data["ComplianceStatus"] != "Compliant"]
st.dataframe(compliance_issues)

st.markdown("---")
st.caption("© 2025 Security & Governance Scanner | Streamlit Dashboard")

