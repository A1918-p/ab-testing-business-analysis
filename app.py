import streamlit as st
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Set the page configuration
st.set_page_config(page_title="A/B Test Dashboard", layout="wide")

# 2. Inject FontAwesome CDN and Custom CSS
st.markdown("""
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<style>
    .metric-card {
        background-color: rgba(128, 128, 128, 0.1); border-radius: 10px; padding: 20px; text-align: center; border: 1px solid rgba(128, 128, 128, 0.2);
    }
    .metric-icon { font-size: 36px; color: #4CAF50; margin-bottom: 10px; }
    .metric-icon-blue { color: #008CBA; }
    .metric-value { font-size: 32px; font-weight: bold; }
    .metric-title { font-size: 16px; opacity: 0.8; margin-top: 5px; }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1><i class="fa-solid fa-chart-line"></i> A/B Testing Results Dashboard</h1>', unsafe_allow_html=True)
st.markdown("---")

try:
    # 3. Load Data
    df = pd.read_csv('data/raw/ab_test_data.csv')
    
    # Calculate KPIs
    total_users = len(df)
    control_conv = df[df['group'] == 'Control']['converted'].mean() * 100
    variant_conv = df[df['group'] == 'Variant']['converted'].mean() * 100

    # 4. Display KPIs
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f'<div class="metric-card"><i class="fa-solid fa-users metric-icon"></i><div class="metric-value">{total_users:,}</div><div class="metric-title">Total Users Tested</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="metric-card"><i class="fa-solid fa-mouse-pointer metric-icon metric-icon-blue"></i><div class="metric-value">{control_conv:.1f}%</div><div class="metric-title">Control (Blue)</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div class="metric-card"><i class="fa-solid fa-bolt metric-icon"></i><div class="metric-value">{variant_conv:.1f}%</div><div class="metric-title">Variant (Green)</div></div>', unsafe_allow_html=True)

    st.markdown("---")

    # ---------------- NEW SECTION ----------------
    
    # 5. Statistical Analysis (Z-Test)
    st.markdown('<h3><i class="fa-solid fa-calculator"></i> Statistical Significance</h3>', unsafe_allow_html=True)
    
    control_results = df[df['group'] == 'Control']['converted']
    variant_results = df[df['group'] == 'Variant']['converted']
    
    successes = [control_results.sum(), variant_results.sum()]
    nobs = [control_results.count(), variant_results.count()]
    
    z_stat, pval = proportions_ztest(successes, nobs=nobs)

    # 6. Dynamic Business Recommendation Box
    if pval < 0.05:
        st.success(f"**Significant Result! (p-value: {pval:.4f})** The Green button performs better. We recommend deploying the change.")
    else:
        st.warning(f"**Not Significant (p-value: {pval:.4f})** We cannot prove the Green button is better. The difference is likely due to chance. Do not deploy yet.")

    st.markdown("---")

    # 7. Visualization and Data Layout
    st.markdown('<h3><i class="fa-solid fa-chart-bar"></i> Conversion Rate Visualization</h3>', unsafe_allow_html=True)
    
    # Split the bottom into two columns: Chart on left, Data on right
    bottom_col1, bottom_col2 = st.columns((2, 1)) # Make the chart column twice as wide
    
    with bottom_col1:
        # Create a Matplotlib Figure
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.barplot(x='group', y='converted', data=df, errorbar=None, palette=['#008CBA', '#4CAF50'], ax=ax)
        ax.set_ylabel('Conversion Rate')
        ax.set_xlabel('Group')
        ax.set_title('Control vs Variant Performance')
        # Display it in Streamlit
        st.pyplot(fig)
        
    with bottom_col2:
        st.write("**Raw Data Preview**")
        st.dataframe(df.head(10))

except FileNotFoundError:
    st.error("🚨 Oops! Could not find the data file.")