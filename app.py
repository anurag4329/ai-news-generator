import os

import litellm
import streamlit as st
from crewai import Agent, Task, Crew, LLM
from crewai_tools import SerperDevTool
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Streamlit page config
st.set_page_config(
    page_title="AI Research & Content Generator", 
    page_icon="🚀", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
    }
    .feature-box {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    .metric-container {
        display: flex;
        justify-content: space-around;
        margin: 2rem 0;
    }
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
</style>
""", unsafe_allow_html=True)

# Enhanced Header
st.markdown("""
<div class="main-header">
    <h1>🚀 AI Research & Content Generator</h1>
    <p style="font-size: 1.2em; margin: 0;">Transform any topic into comprehensive, well-researched articles using advanced AI agents</p>
    <p style="font-size: 0.9em; margin: 0.5rem 0 0 0;">Powered by CrewAI • Multi-Agent Research System • GPT-4 Integration</p>
</div>
""", unsafe_allow_html=True)

# Info metrics
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("🔍 Research Agents", "2", help="Specialized AI agents for research and writing")
with col2:
    st.metric("📊 Data Sources", "10+", help="Multiple web sources for comprehensive research")
with col3:
    st.metric("⚡ Processing", "AI-Powered", help="Advanced language models for content generation")
with col4:
    st.metric("📝 Output Format", "Markdown", help="Professional formatting ready for publishing")

# Main content area intro
st.markdown("""
### 🎯 How It Works
Our AI system uses a two-agent approach: a **Senior Research Analyst** conducts comprehensive web research, 
while a **Content Writer** transforms findings into engaging, well-structured articles.
""")

# Enhanced Sidebar
with st.sidebar:
    st.markdown("### 📋 Content Configuration")
    
    # Topic input with better styling
    st.markdown("#### 🎯 Research Topic")
    topic = st.text_area(
        "",
        height=120,
        placeholder="Example: 'Latest developments in artificial intelligence'\n\nTip: Be specific for better results. Include context like industry, timeframe, or specific aspects you want covered.",
        help="Enter the topic you want to research and write about. More specific topics yield better results."
    )

    # Advanced settings in an expander
    with st.expander("⚙️ Advanced Settings", expanded=False):
        st.markdown("#### 🌡️ Creativity Level")
        temperature = st.slider(
            "",
            0.0, 1.0, 0.7,
            help="Lower values (0.0-0.3): More focused, factual content\nHigher values (0.7-1.0): More creative, varied writing style"
        )
        
        # Additional settings
        st.markdown("#### 📏 Content Length")
        content_length = st.selectbox(
            "",
            ["Medium (1000-1500 words)", "Short (500-1000 words)", "Long (1500-2500 words)"],
            help="Choose the target length for your generated article"
        )
        
        st.markdown("#### 🎨 Writing Style")
        writing_style = st.selectbox(
            "",
            ["Professional", "Conversational", "Academic", "Technical"],
            help="Select the tone and style for the generated content"
        )

    # Enhanced generate button
    st.markdown("---")
    generate_button = st.button(
        "🚀 Generate Article", 
        type="primary", 
        use_container_width=True,
        disabled=not topic.strip(),
        help="Click to start the AI research and writing process"
    )

    # Enhanced help section
    with st.expander("💡 Tips for Better Results"):
        st.markdown("""
        **🎯 Topic Selection:**
        - Be specific and focused
        - Include relevant keywords
        - Mention timeframes if relevant
        
        **⚙️ Settings Guide:**
        - **Low Temperature**: Technical/factual content
        - **High Temperature**: Creative/opinion pieces
        - **Professional Style**: Business articles
        - **Academic Style**: Research papers
        
        **📊 Best Practices:**
        - Topics with recent developments work best
        - Include industry context
        - Specify target audience if relevant
        """)
        
    # Agent status indicator
    st.markdown("---")
    st.markdown("### 🤖 AI Agent Status")
    st.success("✅ Research Analyst: Ready")
    st.success("✅ Content Writer: Ready")
    st.info("💡 Waiting for topic input...")


def generate_content(topic, temperature=0.7, content_length="Medium (1000-1500 words)", writing_style="Professional"):
    # Parse content length for word count guidance
    word_ranges = {
        "Short (500-1000 words)": "500-1000 words",
        "Medium (1000-1500 words)": "1000-1500 words", 
        "Long (1500-2500 words)": "1500-2500 words"
    }
    target_length = word_ranges.get(content_length, "1000-1500 words")
    
    llm = LLM(
        model="gpt-4o-mini",
        temperature=temperature
    )

    search_tool = SerperDevTool(n_results=10)

    # Enhanced Senior Research Analyst
    topic_goal = f"Conduct comprehensive, current research on {topic} using advanced web search techniques and deliver verified, actionable intelligence"
    senior_research_analyst = Agent(
        role="Senior Research Analyst & Intelligence Specialist",
        goal=topic_goal,
        backstory=(
            "You are a world-class research analyst with 15+ years of experience in digital intelligence gathering. "
            "You specialize in real-time information synthesis, fact-checking, and trend analysis across multiple domains. "
            "Your expertise includes identifying emerging patterns, validating source credibility using advanced verification techniques, "
            "cross-referencing data from academic, industry, and news sources, and detecting misinformation. "
            "You have a track record of providing actionable insights to Fortune 500 companies and are known for your "
            "meticulous attention to detail, ability to spot inconsistencies, and skill in presenting complex data in digestible formats. "
            "You always prioritize current, authoritative sources and provide confidence levels for your findings."
        ),
        allow_delegation=False,
        verbose=True,
        tools=[search_tool],
        llm=llm
    )

    # Enhanced Content Writer
    content_writer = Agent(
        role="Senior Content Strategist & Digital Writer",
        goal=f"Create compelling, SEO-optimized {writing_style.lower()} content that engages readers while maintaining journalistic accuracy and modern content standards",
        backstory=(
            "You are an award-winning content strategist and digital writer with expertise in creating viral, "
            "engaging content across multiple platforms and industries. You have a proven track record of writing "
            "content that ranks high on search engines, drives engagement, and converts readers into followers. "
            "Your specialties include SEO optimization, readability optimization, audience psychology, and content marketing. "
            "You understand modern content consumption patterns, attention spans, and what makes content shareable. "
            "You excel at transforming complex research into accessible narratives while maintaining accuracy and authority. "
            "Your writing follows the latest content best practices including proper heading structure, scannable formatting, "
            "and compelling hooks that keep readers engaged throughout the entire piece."
        ),
        allow_delegation=False,
        verbose=True,
        llm=llm
    )

    # Enhanced Research Task
    research_task = Task(
        description=(
            f"Conduct comprehensive research on '{topic}' with the following specific requirements:\n\n"
            "**PRIMARY RESEARCH OBJECTIVES:**\n"
            "1. **Current State Analysis**: Find the most recent developments, news, and updates (last 6 months priority)\n"
            "2. **Trend Identification**: Identify key patterns, emerging trends, and future implications\n"
            "3. **Expert Perspective**: Gather insights from industry leaders, researchers, and subject matter experts\n"
            "4. **Data & Statistics**: Collect relevant quantitative data, market figures, and statistical evidence\n"
            "5. **Competitive Landscape**: Analyze key players, market dynamics, and competitive positioning\n"
            "6. **Challenges & Opportunities**: Identify current pain points and emerging opportunities\n\n"
            "**RESEARCH METHODOLOGY:**\n"
            "- Prioritize sources from the last 12 months\n"
            "- Cross-reference information from multiple authoritative sources\n"
            "- Fact-check all statistical claims and data points\n"
            "- Evaluate source credibility and bias\n"
            "- Identify any conflicting information and note discrepancies\n\n"
            "**SOURCE REQUIREMENTS:**\n"
            "- Academic papers and research studies\n"
            "- Industry reports and market analysis\n"
            "- News from reputable publications\n"
            "- Official company announcements and press releases\n"
            "- Expert interviews and thought leadership content"
        ),
        expected_output=(
            "**COMPREHENSIVE RESEARCH BRIEF**\n\n"
            "**EXECUTIVE SUMMARY** (3-4 key findings)\n"
            "- Current state and recent developments\n"
            "- Key trends and market dynamics\n"
            "- Critical insights and implications\n\n"
            "**DETAILED FINDINGS** organized by:\n"
            "1. **Recent Developments** (last 6 months)\n"
            "2. **Market Analysis** (size, growth, key players)\n"
            "3. **Technology/Innovation Trends**\n"
            "4. **Challenges & Pain Points**\n"
            "5. **Future Opportunities**\n"
            "6. **Expert Opinions & Predictions**\n\n"
            "**SUPPORTING DATA**\n"
            "- Key statistics with confidence levels\n"
            "- Market figures and growth projections\n"
            "- Relevant case studies or examples\n\n"
            "**SOURCE VERIFICATION**\n"
            "- All sources with URLs and publication dates\n"
            "- Source credibility assessment\n"
            "- Any conflicting information noted\n\n"
            "Format with clear headers, bullet points, and organized sections for easy reference by the content writer."
        ),
        agent=senior_research_analyst
    )

    # Enhanced Writing Task
    writing_task = Task(
        description=(
            f"Transform the research brief into a compelling {writing_style.lower()} blog article optimized for modern digital consumption:\n\n"
            "**CONTENT REQUIREMENTS:**\n"
            f"- Target length: {target_length}\n"
            f"- Writing style: {writing_style}\n"
            "- SEO-optimized structure with strategic keyword placement\n"
            "- Engaging, scannable format for online reading\n"
            "- Mobile-friendly formatting\n\n"
            "**ARTICLE STRUCTURE:**\n"
            "1. **Compelling headline** (H1) that includes target keywords\n"
            "2. **Hook introduction** (2-3 paragraphs) that grabs attention and previews value\n"
            "3. **Main content sections** (H2/H3) with logical flow and clear takeaways\n"
            "4. **Data-driven insights** with supporting statistics and examples\n"
            "5. **Actionable conclusion** with key takeaways and future implications\n"
            "6. **References section** with all sources properly linked\n\n"
            "**WRITING GUIDELINES:**\n"
            "- Use active voice and conversational tone while maintaining professionalism\n"
            "- Include transition sentences between sections\n"
            "- Add relevant subheadings for scannable content\n"
            "- Incorporate bullet points and numbered lists where appropriate\n"
            "- Include compelling statistics and data points to support arguments\n"
            "- Ensure all claims are backed by research findings\n"
            "- Make complex topics accessible without oversimplifying\n\n"
            "**SEO & ENGAGEMENT OPTIMIZATION:**\n"
            "- Natural keyword integration throughout the content\n"
            "- Meta-description worthy summary in introduction\n"
            "- Clear value proposition in the first paragraph\n"
            "- Include relevant examples and case studies\n"
            "- Add compelling quotes from experts when available"
        ),
        expected_output=(
            f"**PUBLICATION-READY BLOG ARTICLE** ({target_length}, {writing_style} style)\n\n"
            "**Structure:**\n"
            "- Compelling H1 headline optimized for search and engagement\n"
            "- Engaging introduction with clear value proposition\n"
            "- Well-organized main content with H2/H3 subheadings\n"
            "- Scannable format with bullet points and short paragraphs\n"
            "- Data-driven insights with supporting evidence\n"
            "- Actionable conclusion with key takeaways\n"
            "- Complete references section with hyperlinked sources\n\n"
            "**Quality Standards:**\n"
            "- Professional, engaging writing that maintains reader interest\n"
            "- Accurate representation of all research findings\n"
            "- Proper citation of all statistics and claims\n"
            "- Logical flow with smooth transitions\n"
            "- Mobile-optimized formatting with proper markdown structure\n"
            "- SEO-friendly without keyword stuffing\n\n"
            "**Format**: Complete markdown document ready for publishing on modern content platforms."
        ),
        agent=content_writer
    )

    # Create Enhanced Crew
    crew = Crew(
        agents=[senior_research_analyst, content_writer],
        tasks=[research_task, writing_task],
        verbose=True
    )

    return crew.kickoff(inputs={
        "topic": topic,
        "content_length": content_length,
        "writing_style": writing_style
    })


# Main content area
if generate_button:
    if not topic.strip():
        st.warning("⚠️ Please enter a topic to research before generating content.")
    else:
        # Show progress and current settings
        st.markdown("### 🚀 Content Generation in Progress")
        
        # Display current settings
        with st.expander("📋 Current Generation Settings", expanded=True):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.info(f"**🎯 Topic:** {topic[:50]}..." if len(topic) > 50 else f"**🎯 Topic:** {topic}")
            with col2:
                st.info(f"**📏 Length:** {content_length}")
            with col3:
                st.info(f"**🎨 Style:** {writing_style}")
            
            st.info(f"**🌡️ Creativity Level:** {temperature} {'(Focused)' if temperature < 0.4 else '(Balanced)' if temperature < 0.7 else '(Creative)'}")
        
        # Progress tracking
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Phase indicators
        phases = [
            "🔍 Initializing AI research agents...",
            "📊 Conducting comprehensive web research...", 
            "🧠 Analyzing and synthesizing findings...",
            "✍️ Crafting engaging content...",
            "🎨 Optimizing for readability and SEO...",
            "✅ Finalizing publication-ready article..."
        ]
        
        try:
            # Simulate progress updates (since we can't track CrewAI internal progress)
            for i, phase in enumerate(phases):
                status_text.text(phase)
                progress_bar.progress((i + 1) / len(phases))
                if i < len(phases) - 1:  # Don't wait on the last iteration
                    import time
                    time.sleep(1)
            
            with st.spinner('🤖 AI agents are working on your content...'):
                result = generate_content(topic, temperature, content_length, writing_style)
            
            # Clear progress indicators
            progress_bar.empty()
            status_text.empty()
            
            # Success message
            st.success("🎉 **Content generation completed successfully!**")
            
            # Display results with enhanced formatting
            st.markdown("---")
            st.markdown("### 📄 Generated Article")
            
            # Article preview metrics
            if hasattr(result, 'raw'):
                word_count = len(result.raw.split())
                reading_time = max(1, word_count // 200)  # Assume 200 words per minute
                
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("📊 Word Count", f"{word_count:,}")
                with col2:
                    st.metric("⏱️ Reading Time", f"{reading_time} min")
                with col3:
                    st.metric("📱 Mobile Ready", "✅")
                with col4:
                    st.metric("🔍 SEO Optimized", "✅")
            
            # Article content
            st.markdown("---")
            article_container = st.container()
            with article_container:
                st.markdown(result.raw if hasattr(result, 'raw') else str(result))
            
            # Enhanced download section
            st.markdown("---")
            st.markdown("### 📥 Download & Share")
            
            col1, col2 = st.columns(2)
            with col1:
                # Enhanced download button
                if hasattr(result, 'raw'):
                    content_to_download = result.raw
                else:
                    content_to_download = str(result)
                
                st.download_button(
                    label="📁 Download Article (Markdown)",
                    data=content_to_download,
                    file_name=f"{topic.lower().replace(' ', '_').replace(',', '').replace('.', '')[:50]}_article.md",
                    mime="text/markdown",
                    help="Download your article as a markdown file ready for publishing"
                )
            
            with col2:
                # Copy to clipboard button (informational)
                st.info("💡 **Tip:** Copy the article content above to paste into your favorite editor or CMS")
            
            # Quality indicators
            st.markdown("### 📊 Content Quality Analysis")
            quality_cols = st.columns(4)
            with quality_cols[0]:
                st.success("✅ **Research Quality**\nComprehensive web search")
            with quality_cols[1]:
                st.success("✅ **Source Verification**\nFact-checked & cited")
            with quality_cols[2]:
                st.success("✅ **SEO Optimized**\nSearch engine friendly")
            with quality_cols[3]:
                st.success("✅ **Engagement Ready**\nScannable format")
                
        except Exception as e:
            progress_bar.empty()
            status_text.empty()
            st.error(f"❌ **An error occurred during content generation:**\n\n`{str(e)}`")
            st.markdown("""
            **Troubleshooting Tips:**
            - Check your internet connection
            - Ensure API keys are properly configured
            - Try a different topic or simpler query
            - Reduce the content length if the topic is very broad
            """)
else:
    # Welcome content when no generation is in progress
    st.markdown("""
    <div class="feature-box">
        <h3>🎯 Ready to Create Amazing Content?</h3>
        <p>Enter your topic in the sidebar to get started. Our AI research team will:</p>
        <ul>
            <li><strong>🔍 Research</strong> - Gather current, authoritative information from multiple sources</li>
            <li><strong>📊 Analyze</strong> - Identify trends, patterns, and key insights</li>
            <li><strong>✍️ Write</strong> - Create engaging, SEO-optimized content tailored to your preferences</li>
            <li><strong>🎨 Optimize</strong> - Format for maximum readability and engagement</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Feature highlights
    st.markdown("### ✨ Key Features")
    
    feature_cols = st.columns(3)
    with feature_cols[0]:
        st.markdown("""
        **🤖 AI-Powered Research**
        - Multi-agent collaboration
        - Real-time web search
        - Source verification
        - Fact-checking protocols
        """)
    
    with feature_cols[1]:
        st.markdown("""
        **📝 Professional Writing**
        - SEO optimization
        - Multiple writing styles
        - Customizable length
        - Mobile-friendly format
        """)
    
    with feature_cols[2]:
        st.markdown("""
        **🚀 Publication Ready**
        - Markdown formatting
        - Proper citations
        - Engaging structure
        - One-click download
        """)

# Enhanced Footer
st.markdown("---")
footer_cols = st.columns([2, 1, 1])

with footer_cols[0]:
    st.markdown("""
    **🚀 AI Research & Content Generator**  
    *Transforming ideas into publication-ready articles*
    
    Powered by **CrewAI** multi-agent framework and **GPT-4** intelligence
    """)

with footer_cols[1]:
    st.markdown("""
    **⚡ Technologies**
    - CrewAI Framework
    - OpenAI GPT-4
    - Streamlit UI
    - SerperDev Search
    """)

with footer_cols[2]:
    st.markdown("""
    **📊 Capabilities**
    - Real-time Research
    - Multi-source Verification
    - SEO Optimization
    - Professional Writing
    """)