from crewai import Crew, Process
from blog_agent import BlogAgent
from blog_tasks import BlogTasks
import json
from datetime import datetime

class BloggingCrew:
    def __init__(self):
        self.blog_agent = BlogAgent()
        self.agents = {
            'seo_expert': self.blog_agent.create_seo_expert(),
            'content_writer': self.blog_agent.create_content_writer(),
            'editor': self.blog_agent.create_editor(),
            'summarizer': self.blog_agent.create_summarizer()
        }
        self.tasks_manager = BlogTasks(self.agents, self.blog_agent)
    
    def generate_blog_post(self, topic, workflow_type='full'):
        """
        Generate a blog post using the crew
        
        Args:
            topic: The topic for the blog post
            workflow_type: 'full', 'quick', or 'outline_only'
        """
        tasks = []
        
        if workflow_type == 'outline_only':
            tasks.append(self.tasks_manager.create_outline_task(topic))
        
        elif workflow_type == 'quick':
            writing_task = self.tasks_manager.create_content_writing_task(topic)
            tasks.append(writing_task)
            # Add summarization even for quick workflow
            summary_task = self.tasks_manager.create_summary_task(writing_task)
            tasks.append(summary_task)
            
        else:  # full workflow
            seo_task = self.tasks_manager.create_seo_research_task(topic)
            tasks.append(seo_task)
            
            writing_task = self.tasks_manager.create_content_writing_task(
                topic, 
                seo_strategy=seo_task
            )
            tasks.append(writing_task)
            
            editing_task = self.tasks_manager.create_editing_task(writing_task)
            tasks.append(editing_task)
            
            # Add summarization task
            summary_task = self.tasks_manager.create_summary_task(editing_task)
            tasks.append(summary_task)
        
        crew = Crew(
            agents=list(self.agents.values()),
            tasks=tasks,
            process=Process.sequential,
            verbose=True
        )
        
        result = crew.kickoff()
        
        return self._format_result(result, topic, workflow_type)
    
    def _format_result(self, result, topic, workflow_type):
        """Format the crew output into a structured response"""
        result_str = str(result)
        
        # Extract summary and category if present
        summary = self._extract_summary(result_str)
        category = self._extract_category(result_str)
        
        # Extract the main content (without summary/category metadata)
        content = self._extract_main_content(result_str)
        
        formatted_result = {
            'topic': topic,
            'workflow_type': workflow_type,
            'generated_at': datetime.now().isoformat(),
            'content': content,
            'summary': summary,
            'category': category,
            'metadata': {
                'internal_links_used': self._extract_links(content),
                'services_mentioned': self._extract_services(content),
                'seo_keywords_found': self._extract_keywords(content)
            }
        }
        return formatted_result
    
    def _extract_summary(self, content):
        """Extract summary from the content"""
        if 'SUMMARY:' in content:
            start = content.find('SUMMARY:') + len('SUMMARY:')
            end = content.find('CATEGORY:', start) if 'CATEGORY:' in content else len(content)
            return content[start:end].strip()
        return ""
    
    def _extract_category(self, content):
        """Extract category from the content"""
        if 'CATEGORY:' in content:
            start = content.find('CATEGORY:') + len('CATEGORY:')
            # Find the end of the line
            end = content.find('\n', start) if '\n' in content[start:] else len(content)
            return content[start:end].strip()
        return "Business Automation"  # Default category
    
    def _extract_main_content(self, content):
        """Extract the main blog content, excluding summary and category metadata"""
        # If summary/category markers are present, return content before them
        if 'SUMMARY:' in content:
            return content[:content.find('SUMMARY:')].strip()
        return content
    
    def _extract_links(self, content):
        """Extract which internal links were used in the content"""
        used_links = []
        for link in self.blog_agent.internal_links:
            if link in content:
                used_links.append(link)
        return used_links
    
    def _extract_services(self, content):
        """Extract which services were mentioned"""
        services = []
        service_keywords = [
            'Custom Business Management Applications',
            'AI-Powered Business Automation',
            'AI-Enhanced Website Development',
            'workflow automation',
            'lead generation',
            'CRM automation'
        ]
        for service in service_keywords:
            if service.lower() in content.lower():
                services.append(service)
        return services
    
    def _extract_keywords(self, content):
        """Extract which SEO keywords were used"""
        found_keywords = []
        for keyword in self.blog_agent.seo_keywords:
            if keyword.lower() in content.lower():
                found_keywords.append(keyword)
        return found_keywords
    
    def save_blog_post(self, result, filename=None):
        """Save the generated blog post to a file"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"blog_post_{timestamp}.md"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"# {result['topic']}\n\n")
            f.write(f"*Generated: {result['generated_at']}*\n\n")
            
            # Add summary and category if present
            if result.get('summary'):
                f.write(f"**Summary:** {result['summary']}\n\n")
            if result.get('category'):
                f.write(f"**Category:** {result['category']}\n\n")
            
            f.write("---\n\n")
            f.write(result['content'])
            f.write("\n\n---\n\n")
            f.write("## Metadata\n\n")
            f.write(f"**Internal Links Used:** {', '.join(result['metadata']['internal_links_used'])}\n\n")
            f.write(f"**Services Mentioned:** {', '.join(result['metadata']['services_mentioned'])}\n\n")
            f.write(f"**SEO Keywords:** {', '.join(result['metadata']['seo_keywords_found'])}\n")
        
        print(f"Blog post saved to {filename}")
        return filename