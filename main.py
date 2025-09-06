#!/usr/bin/env python3
"""
Salyers AI Blog Agent - Main Script
Automated blog content generation with SEO optimization for AI automation services
"""

from blog_crew import BloggingCrew
from content_calendar import ContentCalendar
from blog_agent import BlogAgent
import argparse
import json

def main():
    parser = argparse.ArgumentParser(description='Salyers AI Blog Agent')
    parser.add_argument('action', choices=['generate', 'calendar', 'research', 'quick'],
                       help='Action to perform')
    parser.add_argument('--topic', type=str, help='Blog topic for generation')
    parser.add_argument('--timeframe', type=str, default='30 days',
                       help='Timeframe for content calendar')
    parser.add_argument('--industry', type=str, help='Industry focus for content')
    parser.add_argument('--output', type=str, help='Output filename')
    parser.add_argument('--workflow', type=str, default='full',
                       choices=['full', 'quick', 'outline_only'],
                       help='Workflow type for blog generation')
    
    args = parser.parse_args()
    
    if args.action == 'generate':
        if not args.topic:
            print("Error: --topic is required for generate action")
            return
        
        print(f"\n[GENERATING] Blog post about: {args.topic}")
        print(f"Workflow type: {args.workflow}\n")
        
        crew = BloggingCrew()
        result = crew.generate_blog_post(args.topic, args.workflow)
        
        # Save the blog post
        filename = crew.save_blog_post(result, args.output)
        
        print(f"\n[SUCCESS] Blog post generated successfully!")
        print(f"[FILE] Saved to: {filename}")
        if result.get('category'):
            print(f"[CATEGORY] {result['category']}")
        if result.get('summary'):
            print(f"[SUMMARY] {result['summary'][:100]}...")
        print(f"[LINKS] Internal links used: {len(result['metadata']['internal_links_used'])}")
        print(f"[SEO] Keywords included: {len(result['metadata']['seo_keywords_found'])}")
    
    elif args.action == 'calendar':
        print(f"\n[CALENDAR] Generating content calendar for {args.timeframe}")
        if args.industry:
            print(f"Industry focus: {args.industry}")
        
        blog_agent = BlogAgent()
        calendar = ContentCalendar(blog_agent)
        result = calendar.generate_calendar(args.timeframe, args.industry)
        
        # Save calendar
        filename = calendar.save_calendar(result, args.output)
        
        print(f"\n[SUCCESS] Content calendar generated successfully!")
        print(f"[FILE] Saved to: {filename}")
    
    elif args.action == 'research':
        print("\n[RESEARCH] Researching blog topics...")
        if args.industry:
            print(f"Industry focus: {args.industry}")
        
        blog_agent = BlogAgent()
        calendar = ContentCalendar(blog_agent)
        topics = calendar.research_topics(args.industry, include_gap_analysis=True)
        
        # Save research results
        filename = args.output or f"topic_research_{args.industry or 'general'}.txt"
        with open(filename, 'w') as f:
            f.write(str(topics))
        
        print(f"\n[SUCCESS] Topic research completed!")
        print(f"[FILE] Saved to: {filename}")
    
    elif args.action == 'quick':
        # Quick example generation
        print("\n[Quick Generation] Running quick example generation...")
        
        crew = BloggingCrew()
        
        # Example topic
        topic = args.topic or "How AI Automation Can Save Cincinnati Small Businesses 20 Hours Per Week"
        
        print(f"Generating blog post about: {topic}\n")
        
        result = crew.generate_blog_post(topic, 'quick')
        filename = crew.save_blog_post(result)
        
        print(f"\n[SUCCESS] Quick blog post generated!")
        print(f"[SAVED] Saved to: {filename}")

def run_examples():
    """Run example blog generations to test the system"""
    print("\n[EXAMPLES] Running Blog Agent Examples\n")
    print("=" * 50)
    
    crew = BloggingCrew()
    
    # Example topics
    topics = [
        "5 Ways AI Automation Transforms Small Business Customer Service",
        "ROI Calculator: What's Your Business Automation Worth?",
        "Cincinnati Small Business Guide to AI Implementation"
    ]
    
    for i, topic in enumerate(topics, 1):
        print(f"\n[Example {i}] {topic}")
        print("-" * 40)
        
        try:
            # Generate with quick workflow for testing
            result = crew.generate_blog_post(topic, 'quick')
            filename = crew.save_blog_post(result)
            
            print(f"[SUCCESS] Generated: {filename}")
            print(f"   Links used: {', '.join(result['metadata']['internal_links_used'][:2])}")
            print(f"   Keywords: {len(result['metadata']['seo_keywords_found'])} included")
        
        except Exception as e:
            print(f"[ERROR] {str(e)}")
    
    print("\n" + "=" * 50)
    print("[COMPLETE] Examples finished!\n")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) == 1:
        # No arguments provided, show help
        print("\n[Salyers AI Blog Agent]")
        print("=" * 40)
        print("\nUsage examples:")
        print('  python main.py generate --topic "How to Automate Lead Generation"')
        print('  python main.py calendar --timeframe "60 days"')
        print('  python main.py research --industry "construction"')
        print('  python main.py quick  # Run quick example')
        print("\nFor full help: python main.py -h\n")
    else:
        main()