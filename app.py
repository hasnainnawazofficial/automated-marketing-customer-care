import os
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="Marketing & Customer Care AI",
    page_icon="✨",
    layout="wide"
)

st.markdown("""
<style>
.main {background-color: #f7f9fc;}
.block-container {padding-top: 2rem; padding-bottom: 2rem;}
.hero {
  padding: 1.5rem; border-radius: 18px;
  background: linear-gradient(120deg, #172554, #2563eb);
  color: white; margin-bottom: 1.2rem;
}
.hero h1 {color: white; margin-bottom: .25rem;}
.small-note {color: #64748b; font-size: .9rem;}
</style>
""", unsafe_allow_html=True)

def get_client():
    api_key = os.getenv("GROQ_API_KEY", "")
    try:
        if not api_key:
            api_key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        pass
    if not api_key:
        return None
    return Groq(api_key=api_key)

def generate_with_ai(task, details, tone, audience):
    client = get_client()
    if client is None:
        st.error("Groq API key not found. Add GROQ_API_KEY to your environment or Streamlit secrets.")
        st.info("For local use, create a .env file or set the GROQ_API_KEY environment variable. Never publish your API key.")
        return None

    system_prompt = (
        "You are a practical marketing and customer-care assistant for small businesses. "
        "Write clear, useful, original content. Do not invent product specifications, prices, "
        "warranties, delivery promises, or company policies. If information is missing, use "
        "careful wording or state what needs confirmation."
    )
    user_prompt = f"""
Task: {task}
Business/audience: {audience or "General customers"}
Tone: {tone}
User information:
{details}

Create a polished, ready-to-review result. Use headings and bullets where helpful.
For customer replies, be empathetic, concise, professional, and avoid promising actions
that the business has not confirmed.
"""
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=900
        )
        return response.choices[0].message.content
    except Exception as exc:
        st.error(f"AI request failed: {exc}")
        st.caption("Check your API key, internet connection, account limits, and model availability.")
        return None

st.markdown("""
<div class="hero">
  <h1>✨ Marketing & Customer Care AI</h1>
  <p>One simple workspace for product descriptions, social campaigns, and customer replies.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("Business workspace")
    st.write("Choose an AI tool below.")
    st.caption("Academic prototype — review generated content before publishing.")
    tool = st.radio(
        "Select a service",
        ["Product Description", "Social Media Campaign", "Customer Care Reply"]
    )
    st.divider()
    st.write("**Project**")
    st.caption("Automated Marketing & Customer Care Platform")
    st.caption("Project Leader: Hasnain Nawaz")
    st.caption("Roll No: BSM-22-06")

col1, col2 = st.columns([1.25, 0.75])
with col1:
    st.subheader(tool)
    business = st.text_input("Business or target audience", placeholder="e.g. Online clothing store")
    tone = st.selectbox("Writing tone", ["Professional", "Friendly", "Persuasive", "Simple and clear"])

    if tool == "Product Description":
        product = st.text_input("Product name", placeholder="e.g. Classic cotton shirt")
        features = st.text_area("Product features", placeholder="Material, size options, key benefits, intended use...")
        details = f"Product: {product}\nFeatures: {features}"
        task = "Write a product title, an engaging product description, 4 key benefit bullets, and a short call to action."
        ready = bool(product.strip() and features.strip())
    elif tool == "Social Media Campaign":
        product = st.text_input("Product, service, or offer", placeholder="e.g. New summer collection")
        platform = st.selectbox("Platform", ["Facebook", "Instagram", "LinkedIn", "General social media"])
        goal = st.selectbox("Campaign goal", ["Brand awareness", "Product promotion", "Engagement", "New launch"])
        extra = st.text_area("Campaign details", placeholder="Describe the offer, audience, and any confirmed details...")
        details = f"Offer/product: {product}\nPlatform: {platform}\nGoal: {goal}\nDetails: {extra}"
        task = f"Create a {platform} campaign for {goal}. Include 2 post options, captions, relevant hashtags, and a call to action."
        ready = bool(product.strip() and extra.strip())
    else:
        customer_message = st.text_area("Customer message", placeholder="Paste the customer's question, feedback, or complaint...")
        context = st.text_area("Business context or confirmed policy (optional)", placeholder="e.g. Orders usually ship in 2–3 business days...")
        details = f"Customer message: {customer_message}\nConfirmed business context: {context}"
        task = "Draft a helpful customer-care response. Acknowledge the customer's concern, answer using only supplied facts, and give a clear next step."
        ready = bool(customer_message.strip())

    generate = st.button("✨ Generate with AI", type="primary", disabled=not ready, use_container_width=True)

with col2:
    st.subheader("How it works")
    st.markdown("""
    1. Select a service.
    2. Enter the required business information.
    3. Choose a writing tone.
    4. Generate content using the AI model.
    5. Review and copy the result.
    """)
    st.info("Generated text is a draft. Verify facts, prices, policies, and claims before sharing with customers.")
    st.metric("Core AI services", "3")
    st.metric("Designed for", "Small businesses")

if generate:
    with st.spinner("Generating your content..."):
        result = generate_with_ai(task, details, tone, business)
    if result:
        st.divider()
        st.subheader("Generated result")
        st.markdown(result)
        st.download_button(
            "Download result as text",
            data=result,
            file_name="ai_generated_business_content.txt",
            mime="text/plain"
        )

st.divider()
st.caption("Automated Marketing & Customer Care Platform | Academic project prototype")
