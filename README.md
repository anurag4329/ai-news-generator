# 🚀 AI Research & Content Generator

Transform any topic into comprehensive, well-researched articles using advanced AI agents powered by CrewAI and GPT-4.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.43%2B-red.svg)

## ✨ Features

### 🤖 **Multi-Agent AI System**
- **Senior Research Analyst**: Conducts comprehensive web research with fact-checking
- **Content Writer**: Creates engaging, SEO-optimized articles

### 📊 **Advanced Research Capabilities**
- Real-time web search using SerperDev API
- Source verification and credibility assessment
- Current developments and trend analysis
- Expert opinion gathering and statistical data collection

### 📝 **Professional Content Generation**
- Multiple writing styles (Professional, Conversational, Academic, Technical)
- Customizable content length (500-2500 words)
- SEO optimization and mobile-friendly formatting
- Publication-ready markdown output

### 🎨 **Modern User Interface**
- Elegant, responsive design
- Real-time progress tracking
- Content quality metrics
- One-click download functionality

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- Poetry (recommended) or pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd ai-news
   ```

2. **Install dependencies**
   ```bash
   # Using Poetry (recommended)
   poetry install
   poetry shell

   # Or using pip
   pip install -r requirements.txt  # if you have one
   ```

3. **Set up environment variables**
   Create a `.env` file in the project root:
   ```env
   # Required API Keys
   OPENAI_API_KEY=your_openai_api_key_here
   SERPER_API_KEY=your_serper_api_key_here

   # Optional
   LOG_LEVEL=info
   ```

4. **Get API Keys**
   - **OpenAI API Key**: [Get it here](https://platform.openai.com/api-keys)
   - **SerperDev API Key**: [Get it here](https://serper.dev/) (Free tier: 2,500 searches/month)

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

## 📖 Usage Guide

### Basic Usage
1. Enter your research topic in the sidebar
2. Adjust settings (temperature, content length, writing style)
3. Click "🚀 Generate Article"
4. Wait for the AI agents to research and write
5. Download your publication-ready article

### Advanced Tips

#### 🎯 **Optimizing Topic Selection**
- **Be specific**: "Latest developments in AI chatbot technology" vs "AI"
- **Include context**: "Impact of remote work on productivity in 2024"
- **Mention timeframes**: "Recent advances in quantum computing (2023-2024)"

#### ⚙️ **Settings Guide**
- **Temperature**:
  - `0.0-0.3`: Focused, factual content
  - `0.4-0.6`: Balanced approach
  - `0.7-1.0`: Creative, varied writing
  
- **Content Length**:
  - Short (500-1000 words): Quick reads, social media
  - Medium (1000-1500 words): Standard blog posts
  - Long (1500-2500 words): In-depth articles, whitepapers

- **Writing Style**:
  - **Professional**: Business articles, industry reports
  - **Conversational**: Blog posts, social media content
  - **Academic**: Research papers, educational content
  - **Technical**: Documentation, technical guides

## 🏗️ Architecture

### Technology Stack
- **Framework**: CrewAI for multi-agent orchestration
- **LLM**: OpenAI GPT-4o-mini for intelligence
- **Search**: SerperDev API for web research
- **UI**: Streamlit for web interface
- **Language**: Python 3.10+

### Development Setup
```bash
# Clone and install
git clone <repo-url>
cd ai-news
poetry install
poetry shell

# Run in development mode
streamlit run app.py --server.runOnSave true
```