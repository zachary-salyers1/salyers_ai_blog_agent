#!/usr/bin/env python3
"""
Test script for Salyers AI Blog Agent
"""

from blog_crew import BloggingCrew
from content_calendar import ContentCalendar
from blog_agent import BlogAgent
import json

def test_basic_generation():
    """Test basic blog post generation"""
    print("\n🧪 Testing Basic Blog Generation")
    print("=" * 50)
    
    crew = BloggingCrew()
    
    # Test topic
    topic = "How Small Cincinnati Businesses Can Automate Customer Support with AI"
    
    print(f"Generating blog post about: {topic}\n")
    
    try:
        # Use quick workflow for testing
        result = crew.generate_blog_post(topic, 'quick')
        
        print("\n✅ Blog generation successful!")
        print(f"Content length: {len(result['content'])} characters")
        print(f"Internal links used: {result['metadata']['internal_links_used']}")
        print(f"Services mentioned: {result['metadata']['services_mentioned']}")
        print(f"SEO keywords found: {len(result['metadata']['seo_keywords_found'])}")
        
        # Save the test result
        filename = crew.save_blog_post(result, "test_blog_output.md")
        print(f"\n📄 Test blog saved to: {filename}")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed: {str(e)}")
        return False

def test_topic_research():
    """Test topic research functionality"""
    print("\n🧪 Testing Topic Research")
    print("=" * 50)
    
    blog_agent = BlogAgent()
    calendar = ContentCalendar(blog_agent)
    
    print("Researching topics for construction industry...\n")
    
    try:
        topics = calendar.research_topics("construction", include_gap_analysis=False)
        
        print("\n✅ Topic research successful!")
        print(f"Research output length: {len(str(topics))} characters")
        
        # Save research results
        with open("test_topic_research.txt", 'w') as f:
            f.write(str(topics))
        
        print("📄 Research saved to: test_topic_research.txt")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed: {str(e)}")
        return False

def test_outline_generation():
    """Test outline-only generation"""
    print("\n🧪 Testing Outline Generation")
    print("=" * 50)
    
    crew = BloggingCrew()
    
    topic = "AI vs Human: When to Automate Your Business Processes"
    
    print(f"Generating outline for: {topic}\n")
    
    try:
        result = crew.generate_blog_post(topic, 'outline_only')
        
        print("\n✅ Outline generation successful!")
        print(f"Outline length: {len(result['content'])} characters")
        
        # Save outline
        with open("test_outline.md", 'w') as f:
            f.write(f"# Outline: {topic}\n\n")
            f.write(result['content'])
        
        print("📄 Outline saved to: test_outline.md")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("\n🚀 Salyers AI Blog Agent - Test Suite")
    print("=" * 60)
    print("\nThis will test the blog agent's core functionality.")
    print("Note: Make sure you have installed dependencies with:")
    print("  pip install -r requirements.txt\n")
    
    input("Press Enter to start tests...")
    
    tests = [
        ("Basic Generation", test_basic_generation),
        ("Topic Research", test_topic_research),
        ("Outline Generation", test_outline_generation)
    ]
    
    results = []
    
    for name, test_func in tests:
        print(f"\n\n{'='*60}")
        print(f"Running: {name}")
        print('='*60)
        
        success = test_func()
        results.append((name, success))
    
    # Print summary
    print("\n\n" + "="*60)
    print("📊 TEST SUMMARY")
    print("="*60)
    
    for name, success in results:
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"{name}: {status}")
    
    passed = sum(1 for _, s in results if s)
    total = len(results)
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! The blog agent is ready to use.")
        print("\nNext steps:")
        print("1. Run: python main.py generate --topic 'Your Topic Here'")
        print("2. Or run: python streamlit_app.py  (for web interface)")
    else:
        print("\n⚠️ Some tests failed. Please check the errors above.")

if __name__ == "__main__":
    main()