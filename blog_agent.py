from crewai import Agent, Task, Crew
from langchain_anthropic import ChatAnthropic
import os
from dotenv import load_dotenv

load_dotenv()

class BlogAgent:
    def __init__(self):
        self.llm = ChatAnthropic(
            model="claude-sonnet-4-20250514",
            anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"),
            temperature=0.7,
            max_tokens=4000
        )
        
        self.internal_links = self._load_internal_links()
        self.services_info = self._load_services_info()
        self.seo_keywords = self._get_seo_keywords()
    
    def _load_internal_links(self):
        """Load internal links from internallinks.txt"""
        with open('internallinks.txt', 'r', encoding='utf-8') as f:
            links = f.read().strip().split('\n')
        return [link.strip() for link in links if link.strip()]
    
    def _load_services_info(self):
        """Load services information from services.txt"""
        with open('services.txt', 'r', encoding='utf-8') as f:
            return f.read()
    
    def _get_seo_keywords(self):
        """Define SEO keywords for AI automation for small businesses"""
        return [
            "AI automation for small businesses",
            "business process automation",
            "AI solutions Cincinnati",
            "custom business applications",
            "workflow automation software",
            "small business AI tools",
            "automated lead generation",
            "AI-powered CRM",
            "business efficiency solutions",
            "Cincinnati AI consulting",
            "affordable AI automation",
            "ROI-driven automation",
            "no-code automation platforms",
            "AI chatbot development",
            "business management software"
        ]
    
    def create_seo_expert(self):
        """Create an SEO optimization expert agent"""
        return Agent(
            role='SEO Content Strategist',
            goal='Optimize blog content for search engines while maintaining readability and value',
            backstory="""You are an experienced SEO specialist with deep knowledge of 
            AI automation for small businesses. You understand how to naturally incorporate 
            keywords, internal links, and service information into valuable content that 
            ranks well and converts readers into customers.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
            max_iter=3
        )
    
    def create_content_writer(self):
        """Create a content writer agent"""
        return Agent(
            role='Business Blog Content Writer',
            goal='Create engaging, informative blog posts about AI automation for small businesses',
            backstory=f"""You are a skilled content writer specializing in AI and automation 
            topics for small businesses. You have access to the following company information:
            
            Internal Links: {', '.join(self.internal_links)}
            
            Services Overview: {self.services_info[:500]}...
            
            You write in a professional yet approachable tone, focusing on the practical 
            benefits and ROI of AI automation solutions. You always incorporate relevant 
            internal links naturally within the content.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
            max_iter=3
        )
    
    def create_editor(self):
        """Create an editor agent for quality control"""
        return Agent(
            role='Content Editor and Quality Assurance',
            goal='Ensure blog posts are polished, accurate, and effectively promote Salyers AI services',
            backstory="""You are a meticulous editor with expertise in business and technology 
            content. You ensure all blog posts maintain consistent brand voice, include proper 
            CTAs, and effectively showcase Salyers AI's value proposition for Cincinnati businesses.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
            max_iter=2
        )
    
    def create_summarizer(self):
        """Create an agent for generating blog summaries and categorization"""
        return Agent(
            role='Content Summarizer and Categorizer',
            goal='Create concise summaries and accurately categorize blog content',
            backstory="""You are an expert at distilling complex content into clear, compelling 
            summaries. You understand content categorization and can accurately classify blog posts 
            into the following categories:
            1. Business Automation - Posts about automating business processes
            2. Case Studies - Real-world examples and success stories
            3. Workflow Automation - Specific workflow optimization content
            4. AI Strategy - Strategic planning for AI implementation
            5. Business Strategy - General business strategy with AI focus
            6. AI Tools - Reviews and guides about specific AI tools
            7. Industry Insights - Industry-specific analysis and trends
            8. How-to Guides - Step-by-step instructional content
            
            You create 2-3 sentence summaries that capture the key value proposition and main points.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
            max_iter=2
        )