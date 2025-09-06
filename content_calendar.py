from crewai import Agent, Task
from datetime import datetime, timedelta
import json

class ContentCalendarAgent:
    def __init__(self, llm, seo_keywords):
        self.llm = llm
        self.seo_keywords = seo_keywords
        
    def create_research_agent(self):
        """Create an agent for researching blog topics"""
        return Agent(
            role='AI Content Research Specialist',
            goal='Research trending AI and automation topics that solve real problems for small businesses',
            backstory="""You are an AI-focused content research specialist who understands the Cincinnati 
            small business market. You ALWAYS focus on AI, automation, and technology solutions.
            Even when given general business topics, you automatically pivot to explore how AI 
            can solve those challenges. You identify trending AI topics, automation opportunities, 
            and specific use cases where AI can help businesses grow. Every piece of content 
            you research must have a clear AI or automation angle - this is non-negotiable.
            You understand that Salyers AI specializes in AI automation, so all content must 
            support this positioning.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
            max_iter=3
        )
    
    def create_calendar_strategist(self):
        """Create an agent for planning content calendar"""
        return Agent(
            role='Content Calendar Strategist',
            goal='Create strategic content calendars that drive engagement and conversions',
            backstory="""You are a content strategy expert who creates comprehensive content 
            calendars. You understand the buyer's journey, seasonal trends, and how to sequence 
            content for maximum impact. You balance educational content with promotional content 
            to build trust while driving business growth.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
            max_iter=3
        )

class ContentCalendarTasks:
    def __init__(self, agents, seo_keywords, services_info):
        self.research_agent = agents['research_agent']
        self.calendar_strategist = agents['calendar_strategist']
        self.seo_keywords = seo_keywords
        self.services_info = services_info
    
    def create_topic_research_task(self, industry_focus=None, timeframe="monthly"):
        """Task for researching blog topics"""
        # Always ensure AI focus even if not explicitly mentioned
        if industry_focus and "ai" not in industry_focus.lower():
            industry_context = f"with focus on AI and automation solutions for {industry_focus} businesses"
        elif industry_focus:
            industry_context = f"with focus on {industry_focus}"
        else:
            industry_context = "focusing on AI automation solutions across various industries"
        
        return Task(
            description=f"""
            Research and generate blog topic ideas for AI automation content {industry_context}.
            
            IMPORTANT: ALL topics must focus on AI, automation, or technology solutions.
            Even if the user didn't mention AI, every topic should explore how AI and automation 
            can solve problems or improve efficiency.
            
            Requirements:
            1. Generate 15-20 blog topic ideas about AI/automation solutions
            2. Focus on how AI solves problems that Cincinnati small businesses face
            3. Each topic should align with at least one of these services:
               - Custom Business Management Applications
               - AI-Powered Business Automation
               - AI-Enhanced Website Development
            
            4. Consider these content angles:
               - How-to guides for automation
               - ROI case studies
               - Industry-specific solutions
               - Comparison posts (DIY vs professional automation)
               - Problem-solving content
               - Trend analysis
            
            5. Include topics targeting these keywords: {', '.join(self.seo_keywords[:8])}
            
            6. For each topic provide:
               - Working title
               - Target keyword focus
               - Content type (how-to, case study, guide, etc.)
               - Which service to promote
               - Estimated search volume/interest level (high/medium/low)
               - Buyer's journey stage (awareness/consideration/decision)
            
            Timeframe: {timeframe} content planning
            """,
            agent=self.research_agent,
            expected_output="""A list of 15-20 researched blog topics with:
            - Title
            - Primary keyword target
            - Content type
            - Service alignment
            - Priority level
            - Buyer's journey stage"""
        )
    
    def create_calendar_planning_task(self, topics_list, timeframe="30 days"):
        """Task for creating a content calendar"""
        return Task(
            description=f"""
            Create a strategic content calendar using these topics:
            {topics_list}
            
            Requirements:
            1. Organize topics into a {timeframe} publishing schedule
            2. Sequence content logically (awareness → consideration → decision)
            3. Balance content types throughout the calendar
            4. Include optimal publishing days/times for B2B audience
            5. Add promotional strategies for each post
            6. Include internal linking strategy between posts
            7. Suggest email newsletter tie-ins
            8. Plan social media promotion angles
            
            Calendar Format:
            - Week-by-week breakdown
            - 2-3 posts per week recommended
            - Mix educational and promotional content
            - Include CTA strategy for each post
            - Note which internal links to use
            
            Consider:
            - Start with awareness-stage content
            - Build to more solution-focused content
            - Include case studies mid-calendar
            - End with strong conversion-focused pieces
            """,
            agent=self.calendar_strategist,
            expected_output="""A structured content calendar with:
            - Publishing schedule by date
            - Post titles and types
            - Promotion strategy
            - Internal linking plan
            - CTA for each post
            - Expected outcomes"""
        )
    
    def create_topic_analysis_task(self, competitor_sites=None):
        """Task for analyzing competitor content and gaps"""
        competitor_context = f"Analyze these competitors: {competitor_sites}" if competitor_sites else "Analyze general AI automation competitors"
        
        return Task(
            description=f"""
            Perform content gap analysis for AI automation blog topics.
            
            {competitor_context}
            
            IMPORTANT: Focus exclusively on AI and automation-related content gaps.
            All opportunities should relate to how AI can solve business problems.
            
            Requirements:
            1. Identify content gaps specifically about AI automation for small businesses
            2. Find underserved AI/automation topics with high business value
            3. Discover long-tail keyword opportunities around AI solutions
            4. Identify AI-related questions businesses are asking but not finding answers to
            5. Find local Cincinnati-specific AI automation content opportunities
            
            Focus Areas:
            - Industry-specific automation guides not well covered
            - ROI calculators and cost comparisons lacking detail
            - Integration tutorials that are too technical
            - Local success stories and case studies
            - Beginner-friendly automation content
            
            Provide:
            - Top 10 content gap opportunities
            - Difficulty level to rank (easy/medium/hard)
            - Estimated impact on lead generation
            - Unique angle Salyers AI could take
            """,
            agent=self.research_agent,
            expected_output="""Content gap analysis with:
            - 10 opportunity topics
            - Competition level
            - Unique positioning angles
            - Expected ROI/impact"""
        )

class ContentCalendar:
    def __init__(self, blog_agent):
        self.blog_agent = blog_agent
        self.calendar_agent = ContentCalendarAgent(blog_agent.llm, blog_agent.seo_keywords)
        self.agents = {
            'research_agent': self.calendar_agent.create_research_agent(),
            'calendar_strategist': self.calendar_agent.create_calendar_strategist()
        }
        self.tasks_manager = ContentCalendarTasks(
            self.agents, 
            blog_agent.seo_keywords,
            blog_agent.services_info
        )
    
    def generate_calendar(self, timeframe="30 days", industry_focus=None):
        """Generate a complete content calendar"""
        from crewai import Crew, Process
        
        # Research topics
        research_task = self.tasks_manager.create_topic_research_task(industry_focus, timeframe)
        
        # Plan calendar
        calendar_task = self.tasks_manager.create_calendar_planning_task(
            research_task, 
            timeframe
        )
        
        crew = Crew(
            agents=list(self.agents.values()),
            tasks=[research_task, calendar_task],
            process=Process.sequential,
            verbose=True
        )
        
        result = crew.kickoff()
        return self._format_calendar(result, timeframe)
    
    def research_topics(self, industry_focus=None, include_gap_analysis=False):
        """Just research topics without creating full calendar"""
        from crewai import Crew, Process
        
        tasks = []
        tasks.append(self.tasks_manager.create_topic_research_task(industry_focus))
        
        if include_gap_analysis:
            tasks.append(self.tasks_manager.create_topic_analysis_task())
        
        crew = Crew(
            agents=[self.agents['research_agent']],
            tasks=tasks,
            process=Process.sequential,
            verbose=True
        )
        
        result = crew.kickoff()
        return result
    
    def _format_calendar(self, result, timeframe):
        """Format calendar results into structured JSON"""
        return {
            'timeframe': timeframe,
            'generated_at': datetime.now().isoformat(),
            'calendar': str(result),
            'export_ready': True
        }
    
    def save_calendar(self, calendar_data, filename=None):
        """Save calendar to JSON file"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"content_calendar_{timestamp}.json"
        
        with open(filename, 'w') as f:
            json.dump(calendar_data, f, indent=2)
        
        print(f"Content calendar saved to {filename}")
        return filename