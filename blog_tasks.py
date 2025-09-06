from crewai import Task

class BlogTasks:
    def __init__(self, agents, blog_agent_instance):
        self.seo_expert = agents['seo_expert']
        self.content_writer = agents['content_writer']
        self.editor = agents['editor']
        self.summarizer = agents.get('summarizer', None)
        self.blog_agent = blog_agent_instance
    
    def create_seo_research_task(self, topic):
        """Task for SEO keyword research and strategy"""
        return Task(
            description=f"""
            Research and develop an SEO strategy for a blog post about: {topic}
            
            Requirements:
            1. Identify the most relevant keywords from this list: {', '.join(self.blog_agent.seo_keywords)}
            2. Suggest 3-5 long-tail keyword variations
            3. Create an SEO-optimized title and meta description
            4. Recommend which internal links to include from: {', '.join(self.blog_agent.internal_links)}
            5. Suggest H2 and H3 heading structure for optimal SEO
            
            Focus on keywords related to AI automation for small businesses in Cincinnati.
            """,
            agent=self.seo_expert,
            expected_output="""A comprehensive SEO strategy including:
            - Primary and secondary keywords
            - SEO-optimized title (60 characters max)
            - Meta description (155 characters max)
            - Recommended internal links
            - Suggested heading structure"""
        )
    
    def create_content_writing_task(self, topic, seo_strategy=None):
        """Task for writing the blog content"""
        context = f"SEO Strategy: {seo_strategy}" if seo_strategy else ""
        
        return Task(
            description=f"""
            Write a comprehensive blog post about: {topic}
            
            {context}
            
            Requirements:
            1. 800-1200 words of engaging, valuable content
            2. Naturally incorporate SEO keywords throughout
            3. Include at least 2-3 internal links from: {', '.join(self.blog_agent.internal_links)}
            4. Reference specific services from Salyers AI when relevant
            5. Include practical examples and ROI-focused benefits
            6. Add a compelling CTA directing readers to schedule a consultation
            
            Company Services to Highlight:
            - Custom Business Management Applications
            - AI-Powered Business Automation  
            - AI-Enhanced Website Development
            
            Target Audience: Small to medium Cincinnati businesses looking to leverage AI for growth
            
            Tone: Professional yet approachable, focusing on practical value and ROI
            """,
            agent=self.content_writer,
            expected_output="""A complete blog post in MARKDOWN format with:
            - Engaging headline (using # for H1)
            - Introduction hook
            - Well-structured body with subheadings (## for H2, ### for H3)
            - Natural keyword integration with **bold** for emphasis
            - Internal links using [text](url) format
            - Strong CTA
            - Conclusion summarizing key benefits
            
            IMPORTANT: Output must be in proper Markdown format ready for web publishing."""
        )
    
    def create_editing_task(self, content):
        """Task for editing and polishing the blog post"""
        return Task(
            description=f"""
            Edit and polish the following blog post content:
            
            {content}
            
            Requirements:
            1. Check for grammar, spelling, and clarity
            2. Ensure all internal links are properly formatted and relevant
            3. Verify SEO keywords are naturally integrated (not forced)
            4. Confirm services are accurately described
            5. Strengthen CTAs and value propositions
            6. Ensure consistent brand voice for Salyers AI
            7. Add any missing elements that would improve conversion
            8. Format with proper markdown for web publishing
            
            Final output should be publication-ready with:
            - Clear value proposition for Cincinnati businesses
            - Strong ROI focus
            - Natural internal linking
            - Compelling CTAs to schedule consultation
            """,
            agent=self.editor,
            expected_output="""A polished, publication-ready blog post in MARKDOWN format with:
            - Proper formatting: # for H1, ## for H2, ### for H3
            - All links properly formatted as [text](url)
            - Bold **keywords** for emphasis
            - Bullet points using - or *
            - Optimized CTAs
            - Consistent brand voice
            - SEO elements properly integrated
            
            MUST be valid Markdown syntax ready for web publishing."""
        )
    
    def create_outline_task(self, topic):
        """Task for creating a blog post outline"""
        return Task(
            description=f"""
            Create a detailed outline for a blog post about: {topic}
            
            Include:
            1. Proposed title with SEO keywords
            2. Introduction approach
            3. Main sections (3-5 H2 headings)
            4. Key points for each section
            5. Which Salyers AI services to highlight
            6. Internal links to incorporate
            7. CTA strategy
            
            Focus on AI automation benefits for small businesses in Cincinnati.
            """,
            agent=self.seo_expert,
            expected_output="""A structured outline including:
            - Working title
            - Introduction hook
            - Section headings with bullet points
            - Service integration points
            - Link placement suggestions
            - CTA approach"""
        )
    
    def create_summary_task(self, previous_task):
        """Task for creating blog summary and categorization"""
        return Task(
            description=f"""
            Analyze the blog post that was just created and provide:
            1. A concise 2-3 sentence summary
            2. The most appropriate category from this list:
               - Business Automation
               - Case Studies
               - Workflow Automation
               - AI Strategy
               - Business Strategy
               - AI Tools
               - Industry Insights
               - How-to Guides
            
            Use the output from the previous task to analyze the blog content.
            
            Requirements:
            - Summary should highlight the main value proposition
            - Summary should mention the key benefit or solution provided
            - Category should reflect the primary focus of the content
            - Consider the content structure when categorizing (tutorials = How-to Guides, success stories = Case Studies, etc.)
            
            IMPORTANT: Append your summary and category AFTER the blog content.
            """,
            agent=self.summarizer,
            context=[previous_task],
            expected_output="""The blog content followed by:
            
            SUMMARY: [2-3 sentence summary here]
            
            CATEGORY: [One category from the list]"""
        )