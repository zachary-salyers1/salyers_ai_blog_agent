# Salyers AI Blog Agent

An AI-powered blog content generation system using CrewAI and Claude Sonnet for creating SEO-optimized blog posts about AI automation for small businesses.

**Repository:** https://github.com/zachary-salyers1/salyers_ai_blog_agent

## Features

- **AI-Powered Content Generation**: Uses Claude Sonnet model for high-quality content
- **SEO Optimization**: Automatically incorporates targeted keywords for AI automation
- **Internal Link Integration**: Seamlessly includes your service links
- **Content Calendar Planning**: Research and plan topics for months ahead
- **Multiple Workflows**: Full SEO workflow, quick generation, or outline-only
- **Streamlit Web Interface**: User-friendly GUI for easy content generation
- **Automatic Summarization**: 2-3 sentence summaries for each blog post
- **Content Categorization**: Auto-classification into 8 categories (Business Automation, Case Studies, etc.)
- **Markdown Output**: All content generated in web-ready Markdown format

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Ensure your `.env` file contains your Anthropic API key:
```
ANTHROPIC_API_KEY=your_api_key_here
```

## Usage

### Command Line Interface

Generate a blog post:
```bash
python main.py generate --topic "How AI Automation Saves Time for Small Businesses"
```

Create a content calendar:
```bash
python main.py calendar --timeframe "30 days" --industry "construction"
```

Research topics:
```bash
python main.py research --industry "healthcare"
```

Quick example:
```bash
python main.py quick
```

### Web Interface (Streamlit)

Launch the web interface:
```bash
streamlit run streamlit_app.py
```

Then open your browser to `http://localhost:8501`

### Testing

Run the test suite:
```bash
python test_blog_agent.py
```

## Workflow Types

- **Full**: Complete SEO research → Content writing → Professional editing
- **Quick**: Direct content generation for faster turnaround
- **Outline Only**: Generate content structure and planning

## File Structure

- `blog_agent.py` - Core agent definitions using Claude Sonnet
- `blog_tasks.py` - Task configurations for the crew
- `blog_crew.py` - Main crew orchestrator
- `content_calendar.py` - Topic research and calendar planning
- `main.py` - Command-line interface
- `streamlit_app.py` - Web interface
- `test_blog_agent.py` - Test suite
- `internallinks.txt` - Your service URLs for internal linking
- `services.txt` - Detailed service descriptions

## Generated Content

All blog posts are generated in Markdown format with:
- Proper heading hierarchy (# H1, ## H2, ### H3)
- Bold keywords for emphasis
- Internal links in [text](url) format
- Bullet points and lists
- SEO-optimized structure
- Strong CTAs

## Model Configuration

This system uses Claude 3.5 Sonnet (claude-3-5-sonnet-20241022) for optimal content quality.

## Support

For questions or issues, contact Salyers AI or visit https://salyersai.com/contact