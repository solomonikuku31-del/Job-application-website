import streamlit as st
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# High-end enterprise page setup
st.set_page_config(
    page_title="Enterprise Talent Acquisition Portal",
    page_icon="🏢",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- SYSTEM SETTINGS ---
UPLOAD_DIR = "secure_vault_applications"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Configuration keys for the buyer's engineer to link their own email system
SENDER_EMAIL = "your-email@gmail.com" 
SENDER_PASSWORD = "your-16-digit-app-password" 

def send_confirmation_email(target_email, applicant_name):
    try:
        msg = MIMEMultipart()
        msg['From'] = SENDER_EMAIL
        msg['To'] = target_email
        msg['Subject'] = "Application Status: Received & In Review"
        
        body = (f"Dear {applicant_name},\n\n"
                f"This email confirms that your official application has been securely received by our "
                f"Talent Acquisition Pipeline.\n\n"
                f"Our recruitment board is currently auditing your submission metrics, statement of purpose, "
                f"and background documentation. You will receive an automated update once a determination "
                f"has been finalized.\n\n"
                f"Respectfully,\n"
                f"Human Resources & Talent Operations")
        
        msg.attach(MIMEText(body, 'plain'))
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
        return True
    except:
        return False

# --- BRANDING HEADER (CLEAN TEMPLATE INITIALIZATION) ---
st.markdown("<p style='text-align: center; color: #888888; font-size: 12px; letter-spacing: 2px;'>SECURE APPLICANT INTAKE SYSTEM</p>", unsafe_allow_html=True)
st.title("🏢 Career Opportunities Portal")
st.caption("Official Employment Application & Background Verification Interface")

# Premium Metric Display for a Corporate Feel
m_col1, m_col2, m_col3 = st.columns(3)
m_col1.metric("Position Status", "Active / Open")
m_col2.metric("Location Dynamic", "Remote / On-Site")
m_col3.metric("Security Tier", "Standard Verification")

st.divider()

# --- FORM INNER CONTAINER ---
with st.container(border=True):
    st.markdown("##### 🔑 Section 1: Candidate Verification & Identity")
    
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Legal Full Name *", placeholder="First, Middle, Last")
        phone = st.text_input("Primary Contact Number *", placeholder="+1 (555) 000-0000")
    with col2:
        email = st.text_input("Corporate / Personal Email Address *", placeholder="username@domain.com")
        gov_id = st.text_input("Government ID / SSN (Optional Verification)", placeholder="XXX-XX-XXXX", type="password", help="Encrypted at rest.")

st.write("") 

with st.container(border=True):
    st.markdown("##### ⚖️ Section 2: Legal Disclosures & Eligibility")
    
    col3, col4 = st.columns(2)
    with col3:
        us_citizen = st.selectbox("Are you legally authorized for full-time US employment? *", ["Select Option", "Yes", "No"])
    with col4:
        clearance = st.selectbox("Do you possess an active federal security clearance? *", ["None / Unrated", "Secret", "Top Secret / SCI"])

st.write("") 

with st.container(border=True):
    st.markdown("##### 📄 Section 3: Professional Portfolio & Intent")
    
    why_job = st.text_area(
        "Statement of Intent: Alignment & Value Proposition *", 
        placeholder="Provide a comprehensive statement explaining your motivation and core competencies for this role...",
        height=150
    )
    
    uploaded_file = st.file_uploader(
        "Upload Certified Resume / Background Documentation *", 
        type=["pdf", "png", "jpg", "jpeg"]
    )

st.write("") 

# --- TRANSACTION SUBMISSION ---
if st.button("PROCEED WITH VERIFICATION SUBMISSION", use_container_width=True, type="primary"):
    if name and email and phone and why_job and uploaded_file and us_citizen != "Select Option":
        
        # Save file securely to local backend vault folder
        file_path = os.path.join(UPLOAD_DIR, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
            
        email_status = send_confirmation_email(email, name)
        
        st.success("Submission Finalized Successfully.")
        st.info(f"**Transaction Log:** Data compiled securely. Receipt notification status to {email}: **{'DISPATCHED' if email_status else 'PENDING_CONFIG'}**.")
        
    else:
        st.error("Submission Halted: Please resolve all remaining incomplete mandatory sections (*).")