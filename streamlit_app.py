import streamlit as st
from blog_crew import BloggingCrew
from content_calendar import ContentCalendar
from blog_agent import BlogAgent
import json
from datetime import datetime
import os

# Page configuration
st.set_page_config(
    page_title="Salyers AI Blog Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        background-color: #1E88E5;
        color: white;
        border-radius: 5px;
        padding: 0.5rem 1rem;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #1565C0;
    }
    .success-message {
        padding: 1rem;
        background-color: #E8F5E9;
        border-left: 4px solid #4CAF50;
        margin: 1rem 0;
    }
    .info-box {
        padding: 1rem;
        background-color: #E3F2FD;
        border-radius: 5px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'blog_crew' not in st.session_state:
    st.session_state.blog_crew = None
    st.session_state.blog_agent = None
    st.session_state.calendar_agent = None

if 'generated_content' not in st.session_state:
    st.session_state.generated_content = None

if 'calendar_data' not in st.session_state:
    st.session_state.calendar_data = None

# Header
st.markdown('<h1 class="main-header">🤖 Salyers AI Blog Agent</h1>', unsafe_allow_html=True)
st.markdown("### AI-Powered Content Generation for Business Growth")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    st.markdown("### Quick Links")
    st.markdown("""
    - [AI Automation Services](https://salyersai.com/ai-automation-services)
    - [Application Development](https://salyersai.com/application-development-services)
    - [Workflow Automation](https://salyersai.com/workflow-automation-software)
    - [Contact Us](https://salyersai.com/contact)
    """)
    
    st.markdown("---")
    
    st.markdown("### SEO Keywords")
    st.info("""
    • AI automation for small businesses
    • Business process automation
    • Cincinnati AI solutions
    • Workflow automation software
    • Lead generation automation
    """)
    
    st.markdown("---")
    
    st.markdown("### Services")
    st.success("""
    ✅ Custom Business Applications
    ✅ AI-Powered Automation
    ✅ AI-Enhanced Websites
    """)

# Main content area with tabs
tab1, tab2, tab3, tab4 = st.tabs(["📝 Generate Blog", "📅 Content Calendar", "🔍 Topic Research", "📊 Generated Content"])

# Tab 1: Generate Blog
with tab1:
    st.header("Generate Blog Post")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        topic = st.text_area(
            "Blog Topic",
            placeholder="Enter your blog topic here... (e.g., 'How AI Automation Can Save Cincinnati Small Businesses 20 Hours Per Week')",
            height=100
        )
        
        workflow_type = st.selectbox(
            "Workflow Type",
            ["full", "quick", "outline_only"],
            help="Full: Complete SEO research + writing + editing | Quick: Direct writing | Outline: Structure only"
        )
    
    with col2:
        st.markdown("#### Workflow Options")
        st.markdown("""
        **Full Workflow:**
        - SEO research
        - Content writing
        - Professional editing
        
        **Quick Workflow:**
        - Direct content generation
        - Faster turnaround
        
        **Outline Only:**
        - Content structure
        - Topic planning
        """)
    
    if st.button("🚀 Generate Blog Post", type="primary", use_container_width=True):
        if topic:
            with st.spinner("🤖 AI agents are working on your blog post..."):
                try:
                    # Initialize crew if not already done
                    if st.session_state.blog_crew is None:
                        st.session_state.blog_crew = BloggingCrew()
                    
                    # Generate blog post
                    result = st.session_state.blog_crew.generate_blog_post(topic, workflow_type)
                    st.session_state.generated_content = result
                    
                    # Success message
                    st.success("✅ Blog post generated successfully!")
                    
                    # Display summary and category if available
                    if result.get('summary'):
                        st.info(f"**Summary:** {result['summary']}")
                    if result.get('category'):
                        st.success(f"**Category:** {result['category']}")
                    
                    # Display metrics
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("Category", result.get('category', 'N/A'))
                    with col2:
                        st.metric("Internal Links", len(result['metadata']['internal_links_used']))
                    with col3:
                        st.metric("Services", len(result['metadata']['services_mentioned']))
                    with col4:
                        st.metric("SEO Keywords", len(result['metadata']['seo_keywords_found']))
                    
                    # Show preview
                    with st.expander("📄 View Generated Content", expanded=True):
                        st.markdown(result['content'])
                    
                    # Download button
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"blog_{timestamp}.md"
                    
                    st.download_button(
                        label="📥 Download Blog Post",
                        data=result['content'],
                        file_name=filename,
                        mime="text/markdown"
                    )
                    
                except Exception as e:
                    st.error(f"❌ Error generating blog post: {str(e)}")
        else:
            st.warning("⚠️ Please enter a blog topic")

# Tab 2: Content Calendar
with tab2:
    st.header("Content Calendar Generator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        timeframe = st.selectbox(
            "Timeframe",
            ["30 days", "60 days", "90 days", "quarterly"],
            help="Select the timeframe for your content calendar"
        )
        
        industry = st.text_input(
            "Industry Focus (Optional)",
            placeholder="e.g., construction, healthcare, retail, small business",
            help="Will create AI automation content calendar for this industry"
        )
    
    with col2:
        st.markdown("#### Calendar Features")
        st.markdown("""
        - Strategic topic sequencing
        - SEO-optimized titles
        - Publishing schedule
        - Promotion strategies
        - Internal linking plan
        - CTA recommendations
        """)
    
    if st.button("📅 Generate Content Calendar", type="primary", use_container_width=True):
        with st.spinner("🔍 Researching and planning your content calendar..."):
            try:
                # Initialize calendar agent
                if st.session_state.blog_agent is None:
                    st.session_state.blog_agent = BlogAgent()
                
                if st.session_state.calendar_agent is None:
                    st.session_state.calendar_agent = ContentCalendar(st.session_state.blog_agent)
                
                # Generate calendar
                calendar_result = st.session_state.calendar_agent.generate_calendar(
                    timeframe,
                    industry if industry else None
                )
                st.session_state.calendar_data = calendar_result
                
                st.success("✅ Content calendar generated successfully!")
                
                # Display calendar
                with st.expander("📅 View Content Calendar", expanded=True):
                    st.text(calendar_result['calendar'])
                
                # Download calendar
                st.download_button(
                    label="📥 Download Calendar (JSON)",
                    data=json.dumps(calendar_result, indent=2),
                    file_name=f"content_calendar_{timeframe.replace(' ', '_')}.json",
                    mime="application/json"
                )
                
            except Exception as e:
                st.error(f"❌ Error generating calendar: {str(e)}")

# Tab 3: Topic Research
with tab3:
    st.header("Topic Research & Gap Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        research_industry = st.text_input(
            "Industry for AI Research",
            placeholder="e.g., construction, healthcare, retail, small business",
            help="Will research AI automation topics for this industry"
        )
        
        include_gap_analysis = st.checkbox(
            "Include Content Gap Analysis",
            value=True,
            help="Analyze competitor content and identify opportunities"
        )
    
    with col2:
        st.markdown("#### AI-Focused Research Output")
        st.markdown("""
        - 15-20 AI automation topic ideas
        - AI-related keyword targeting
        - How AI solves industry problems
        - Automation opportunities
        - ROI-focused content angles
        - AI competition analysis
        """)
    
    if st.button("🔍 Research Topics", type="primary", use_container_width=True):
        with st.spinner("🧠 AI is researching blog topics..."):
            try:
                # Initialize agents
                if st.session_state.blog_agent is None:
                    st.session_state.blog_agent = BlogAgent()
                
                if st.session_state.calendar_agent is None:
                    st.session_state.calendar_agent = ContentCalendar(st.session_state.blog_agent)
                
                # Research topics
                research_result = st.session_state.calendar_agent.research_topics(
                    research_industry if research_industry else None,
                    include_gap_analysis
                )
                
                st.success("✅ Topic research completed!")
                
                # Display results
                with st.expander("📋 Research Results", expanded=True):
                    st.text(str(research_result))
                
                # Download results
                st.download_button(
                    label="📥 Download Research",
                    data=str(research_result),
                    file_name=f"topic_research_{research_industry or 'general'}.txt",
                    mime="text/plain"
                )
                
            except Exception as e:
                st.error(f"❌ Error researching topics: {str(e)}")

# Tab 4: Generated Content
with tab4:
    st.header("Previously Generated Content")
    
    if st.session_state.generated_content:
        st.markdown("### Latest Blog Post")
        
        # Display metadata
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Topic", st.session_state.generated_content['topic'][:30] + "...")
        with col2:
            st.metric("Workflow", st.session_state.generated_content['workflow_type'])
        with col3:
            st.metric("Generated", st.session_state.generated_content['generated_at'][:10])
        
        # Display content
        st.markdown("---")
        st.markdown(st.session_state.generated_content['content'])
        
        # Metadata section
        with st.expander("📊 Content Metadata"):
            st.markdown("#### Internal Links Used:")
            for link in st.session_state.generated_content['metadata']['internal_links_used']:
                st.markdown(f"- {link}")
            
            st.markdown("#### Services Mentioned:")
            for service in st.session_state.generated_content['metadata']['services_mentioned']:
                st.markdown(f"- {service}")
            
            st.markdown("#### SEO Keywords Found:")
            keywords = st.session_state.generated_content['metadata']['seo_keywords_found']
            st.markdown(', '.join(keywords[:10]))
    else:
        st.info("No content generated yet. Use the 'Generate Blog' tab to create your first post!")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem;'>
    <p>Powered by Salyers AI | Cincinnati's AI Automation Experts</p>
    <p>🚀 Transform your business with AI automation</p>
    <p><a href='https://salyersai.com/contact'>Schedule a consultation</a></p>
</div>
""", unsafe_allow_html=True)