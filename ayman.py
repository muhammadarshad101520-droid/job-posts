import os
import streamlit as st
from groq import Groq
from datetime import datetime

# ─── PAGE CONFIG ───────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Groq Content Generator",
    page_icon="🖤",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── ADVANCED STYLES ───────────────────────────────────────────────────────
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .stApp {
         background: linear-gradient(135deg, #722F37 0%, #F8C8DC 100%);

    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Logo container */
    .logo-container {
        background: rgba(105, 105, 105, 0.95); 
     
        backdrop-filter: blur(10px);
        padding: 2rem;
        border-radius: 24px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15);
        text-align: center;
        animation: slideDown 0.5s ease-out;
    }
    
    .logo-container img {
        max-width: 300px;
        height: auto;
        filter: drop-shadow(0 4px 8px rgba(0, 0, 0, 0.1));
    }
    
    .subtitle {
        margin-top: 1rem;
        color: #fff;
        font-size: 1.1rem;
        font-weight: 500;
    }
    
    /* Welcome card */
    .welcome-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(20px);
        border-radius: 24px;
        padding: 3rem;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.2);
        text-align: center;
        animation: fadeIn 0.6s ease-out;
        max-width: 800px;
        margin: 2rem auto;
    }
    
    .welcome-card h2 {
        background: linear-gradient(135deg, #8B0000 0%, #FFB6C1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    
    .welcome-card p {
        color: #666;
        font-size: 1.1rem;
        line-height: 1.6;
        margin: 1rem 0;
    }
    
    /* Feature cards */
    .feature-card {
        background: linear-gradient(135deg, rgba(0, 0, 0, 0.1) 0%, rgba(50, 50, 50, 0.1) 100%);
        padding: 1.5rem;
        border-radius: 16px;
        border: 2px solid rgba(0, 0, 0, 0.3);
        transition: all 0.3s ease;
        text-align: center;
        min-height: 200px;
        backdrop-filter: blur(10px);
    }
    
    .feature-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 12px 25px rgba(0, 0, 0, 0.3);
        background: linear-gradient(135deg, rgba(0, 0, 0, 0.2) 0%, rgba(50, 50, 50, 0.2) 100%);
        border: 2px solid rgba(0, 0, 0, 0.5);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 0.5rem;
        display: block;
    }
    
    .feature-title {
        font-size: 1.2rem;
        font-weight: 600;
        color: #333;
        margin-bottom: 0.5rem;
    }
    
    .feature-desc {
        color: #666;
        font-size: 0.9rem;
    }
    
    /* Output card */
    .output-card {
        background: rgba(255, 255, 255, 0.98);
        backdrop-filter: blur(20px);
        border-radius: 24px;
        padding: 2.5rem;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.2);
        animation: slideUp 0.5s ease-out;
        margin: 2rem auto;
        max-width: 900px;
    }
    
    .output-card h3 {
        background: linear-gradient(135deg, #8B0000 0%, #FFB6C1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: 1.5rem;
        border-bottom: 3px solid rgba(139, 0, 0, 0.3);
        padding-bottom: 0.5rem;
    }
    
    .output-content {
        color: #333 !important;
        font-size: 1.05rem;
        line-height: 1.8;
        white-space: pre-wrap;
    }
    
    .timestamp {
        color: #999;
        font-size: 0.85rem;
        margin-top: 1.5rem;
        text-align: right;
        font-style: italic;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
    }
    
    [data-testid="stSidebar"] > div:first-child {
        background: transparent;
    }
    
    .sidebar-header {
        font-size: 1.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #8B0000 0%, #FFB6C1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1.5rem;
        text-align: center;
    }
    
    .sidebar-section {
        background: linear-gradient(135deg, rgba(139, 0, 0, 0.05) 0%, rgba(255, 182, 193, 0.05) 100%);
        padding: 1rem;
        border-radius: 12px;
        margin: 1rem 0;
        border-left: 4px solid #8B0000;
    }
    
    /* Radio buttons */
    .stRadio > label {
        font-weight: 600;
        font-size: 1.1rem;
        color: #333;
    }
    
    .stRadio > div {
        background: white;
        padding: 0.5rem;
        border-radius: 12px;
    }
    
    /* Text inputs */
    .stTextInput input, .stTextArea textarea, .stNumberInput input {
        border: 2px solid rgba(139, 0, 0, 0.3) !important;
        border-radius: 12px !important;
        padding: 0.75rem !important;
        transition: all 0.3s ease !important;
    }
    
    .stTextInput input:focus, .stTextArea textarea:focus, .stNumberInput input:focus {
        border-color: #8B0000 !important;
        box-shadow: 0 0 0 3px rgba(139, 0, 0, 0.1) !important;
    }
    
    /* Selectbox */
    .stSelectbox > div > div {
        border: 2px solid rgba(139, 0, 0, 0.3) !important;
        border-radius: 12px !important;
    }
    
    /* Buttons */
    .stButton button {
        width: 100%;
        background: linear-gradient(135deg, #8B0000 0%, #FFB6C1 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 1.5rem !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(139, 0, 0, 0.3) !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(139, 0, 0, 0.4) !important;
    }
    
    /* Copy button */
    .copy-button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        margin-top: 1rem;
    }
    
    /* Download button */
    .download-button {
        background: linear-gradient(135deg, #51cf66 0%, #37b24d 100%) !important;
        margin-top: 0.5rem;
    }
    
    /* Animations */
    @keyframes slideDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeIn {
        from {
            opacity: 0;
        }
        to {
            opacity: 1;
        }
    }
    
    /* Spinner */
    .stSpinner > div {
        border-top-color: #8B0000 !important;
    }
    
    /* Error/Success messages */
    .stAlert {
        border-radius: 12px;
        border-left: 4px solid;
    }
    </style>
""", unsafe_allow_html=True)

# ─── LOGO HEADER ───────────────────────────────────────────────────────────
st.markdown("""
    <div class="logo-container">
        <img src="https://img.icons8.com/clouds/100/000000/rocket.png" alt="Rocket Logo" style="width: 80px; height: 80px;">
        <h2 style="margin: 10px 0 0 0; color: #fff;">GROQ AI</h2>
        <p class="subtitle">⚡ Professional Content Generator</p>
    </div>
""", unsafe_allow_html=True)

# ─── SESSION STATE ─────────────────────────────────────────────────────────
if "generated_content" not in st.session_state:
    st.session_state.generated_content = None
if "generation_time" not in st.session_state:
    st.session_state.generation_time = None

# ─── SIDEBAR ───────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<p class="sidebar-header">⚙️ Generator Settings</p>', unsafe_allow_html=True)
    
    # Mode selection
    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    mode = st.radio(
        "Select Content Type",
        ["📈 Marketing Campaign", "💼 LinkedIn Job Post"],
        help="Choose what type of content you want to generate"
    )
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Common inputs
    st.markdown("### 🏢 Company Details")
    company = st.text_input(
        "Company Name",
        placeholder="e.g., TechCorp Inc.",
        help="Enter the name of your company"
    )
    
    st.markdown("---")
    
    # Mode-specific inputs
    if mode.startswith("📈"):
        st.markdown("### 📋 Campaign Parameters")
        
        age_group = st.selectbox(
            "Target Age Group",
            ["18-24", "25-34", "35-44", "45-54", "55+"],
            help="Select your target audience age range"
        )
        
        device_type = st.radio(
            "Device Type",
            ["Mobile", "Laptop"],
            help="Optimize for mobile or desktop viewing"
        )
        
        campaign_type = st.selectbox(
            "Campaign Channel",
            [
                "Social media pages",
                "In-store promotions",
                "Email newsletters",
                "Outdoor ads",
                "TV commercials",
                "Podcast ads"
            ],
            help="Choose your marketing channel"
        )
        
        tone = st.selectbox(
            "Campaign Tone",
            ["Casual", "Professional", "Playful", "Inspirational", "Urgent", "Friendly"],
            help="Set the tone for your campaign"
        )
        
        action_label = "🚀 Generate Campaign"
        
    else:  # LinkedIn Job Post
        st.markdown("### 📝 Job Post Details")
        
        job_title = st.text_input(
            "Job Title",
            placeholder="e.g., Senior Data Scientist",
            help="Enter the position title"
        )
        
        exp = st.number_input(
            "Years of Experience",
            min_value=0,
            max_value=30,
            value=3,
            help="Minimum years of experience required"
        )
        
        location = st.text_input(
            "Location",
            placeholder="e.g., Karachi, Pakistan (Remote)",
            help="Job location or remote"
        )
        
        keywords = st.text_area(
            "Key Responsibilities",
            placeholder="Machine learning, data analysis, Python, SQL...",
            help="Enter comma-separated responsibilities or skills",
            height=100
        )
        
        action_label = "✅ Generate Job Post"
    
    st.markdown("---")
    
    # Generate button
    generate_button = st.button(action_label, type="primary")
    
    if st.session_state.generated_content:
        st.markdown("### 📥 Export Options")
        
        # Copy to clipboard helper text
        st.info("💡 Use the buttons below to copy or download your generated content")

# ─── MAIN CONTENT AREA ─────────────────────────────────────────────────────
if generate_button:
    # Validation
    if not company.strip():
        st.error("⚠️ Please enter a company name!")
        st.stop()
    
    if mode.startswith("💼"):
        if not job_title.strip():
            st.error("⚠️ Please enter a job title!")
            st.stop()
        if not location.strip():
            st.error("⚠️ Please enter a location!")
            st.stop()
    
    # Initialize Groq client
    try:
        client = Groq(api_key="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")
    except Exception as e:
        st.error(f"⚠️ Error initializing Groq client: {e}")
        st.stop()
    
    # Build messages
    messages = []
    if mode.startswith("📈"):
        messages = [
            {
                "role": "system",
                "content": "You are an expert marketing strategist and creative copywriter. Generate compelling, engaging marketing campaigns with emojis and strong calls-to-action."
            },
            {
                "role": "user",
                "content": f"""Create a {tone.lower()} marketing campaign for {company}.

Target Details:
- Age Group: {age_group}
- Channel: {campaign_type}
- Device: {device_type}

Requirements:
1. Create a catchy, attention-grabbing headline (use emojis)
2. Write compelling body copy (2-3 paragraphs)
3. Include a strong call-to-action
4. Add relevant hashtags
5. Optimize for {device_type.lower()} viewing

Make it engaging, modern, and conversion-focused!"""
            }
        ]
    else:
        messages = [
            {
                "role": "system",
                "content": "You are an expert HR professional and recruitment specialist. Create compelling LinkedIn job posts that attract top talent."
            },
            {
                "role": "user",
                "content": f"""Create a professional LinkedIn job post for {company}.

Job Details:
- Position: {job_title}
- Experience Required: {exp}+ years
- Location: {location}
- Key Responsibilities: {keywords}

Requirements:
1. Start with an engaging company introduction
2. Clear job title and overview
3. Detailed responsibilities and requirements
4. Benefits and perks section
5. Strong call-to-apply
6. Use professional emojis
7. Include relevant hashtags

Make it attractive to top candidates!"""
            }
        ]
    
    # Call API with loading spinner
    with st.spinner("⚡ Generating your content with Groq AI..."):
        try:
            start_time = datetime.now()
            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=messages,
                temperature=0.8,
                max_tokens=1500
            )
            end_time = datetime.now()
            
            output = completion.choices[0].message.content
            generation_time = (end_time - start_time).total_seconds()
            
            # Save to session state
            st.session_state.generated_content = output
            st.session_state.generation_time = generation_time
            
        except Exception as e:
            st.error(f"⚠️ API Error: {str(e)}")
            st.info("💡 Please check your API key in the environment variables.")
            st.stop()

# ─── DISPLAY RESULTS ───────────────────────────────────────────────────────
if st.session_state.generated_content:
    st.markdown('<div class="output-card">', unsafe_allow_html=True)
    
    title = "🎉 Your Marketing Campaign" if mode.startswith("📈") else "🚀 Your Job Post"
    st.markdown(f"<h3>{title}</h3>", unsafe_allow_html=True)
    
    # Use st.write instead of markdown for proper text rendering
    st.write(st.session_state.generated_content)
    
    st.markdown(f'<p class="timestamp">⚡ Generated in {st.session_state.generation_time:.2f}s using Groq AI</p>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Action buttons
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="copy-button">', unsafe_allow_html=True)
        if st.button("📋 Copy to Clipboard", use_container_width=True):
            st.code(st.session_state.generated_content, language=None)
            st.success("✅ Content ready to copy!")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="download-button">', unsafe_allow_html=True)
        filename = f"{'campaign' if mode.startswith('📈') else 'job_post'}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        st.download_button(
            label="💾 Download as Text",
            data=st.session_state.generated_content,
            file_name=filename,
            mime="text/plain",
            use_container_width=True
        )
        st.markdown('</div>', unsafe_allow_html=True)

else:
    # Welcome screen - using simple centered layout
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Main welcome message
    st.markdown("""
        <div style="text-align: center; max-width: 800px; margin: 0 auto; background: rgba(255,255,255,0.95); padding: 3rem; border-radius: 24px; box-shadow: 0 20px 60px rgba(0,0,0,0.2);">
            <h1 style="background: linear-gradient(135deg, #8B0000 0%, #FFB6C1 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 2.5rem; margin-bottom: 1rem;">
                🙌 Welcome to Ayman AI!
            </h1>
            <p style="color: #666; font-size: 1.1rem; margin-bottom: 2rem;">
                Create professional marketing campaigns and job posts in seconds using the power of Groq AI.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Feature boxes in columns
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">⚡</div>
                <h3 class="feature-title">Lightning Fast</h3>
                <p class="feature-desc">Generate content in under 2 seconds</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">🎨</div>
                <h3 class="feature-title">Creative Output</h3>
                <p class="feature-desc">AI-powered campaigns that capture attention</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">💼</div>
                <h3 class="feature-title">Professional</h3>
                <p class="feature-desc">LinkedIn-ready job posts that attract talent</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">🎯</div>
                <h3 class="feature-title">Customizable</h3>
                <p class="feature-desc">Tailor tone, audience, and channel</p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
        <p style="text-align: center; font-size: 1.1rem; color: white; text-shadow: 0 2px 4px rgba(0,0,0,0.2);">
            👈 Get started by selecting a generator type in the sidebar and filling in the details!
        </p>
    """, unsafe_allow_html=True)