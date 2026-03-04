#!/usr/bin/env python
"""
Local testing script for the tech news function.
This simulates the Azure Function HTTP trigger for local testing.
"""

import sys
import json
import os
from urllib.parse import parse_qs, urlparse

# Add tech_news_function to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'tech_news_function'))

# Import the main function
from __init__ import main

# Mock HttpRequest class for local testing
class MockHttpRequest:
    def __init__(self, query_string='', method='GET'):
        self.params = {}
        self.method = method
        if query_string:
            # Parse query parameters
            params = parse_qs(query_string)
            # Convert lists to single values
            self.params = {k: v[0] if v else '' for k, v in params.items()}

class MockHttpResponse:
    def __init__(self, body, status_code=200, mimetype='text/plain'):
        self.body = body
        self.status_code = status_code
        self.mimetype = mimetype


def test_api():
    """Test the news function with different parameters."""
    
    print("=" * 60)
    print("🧪 Tech Innovation News API - Local Test Suite")
    print("=" * 60)
    
    # Set a test API key (you should set a real one in .env)
    os.environ['NEWS_API_KEY'] = os.getenv('NEWS_API_KEY', 'test-key-demo')
    
    test_cases = [
        {
            'name': 'Test 1: All articles',
            'query': ''
        },
        {
            'name': 'Test 2: AI category',
            'query': 'category=ai'
        },
        {
            'name': 'Test 3: Robotics category',
            'query': 'category=robotics'
        },
        {
            'name': 'Test 4: Search query',
            'query': 'query=quantum%20computing'
        },
        {
            'name': 'Test 5: Green Tech category',
            'query': 'category=green-tech'
        }
    ]
    
    for test_case in test_cases:
        print(f"\n{test_case['name']}")
        print("-" * 60)
        
        # Create mock request
        req = MockHttpRequest(test_case['query'])
        print(f"📝 Parameters: {req.params if req.params else 'None (default)'}")
        
        try:
            # Call the function
            response = main(req)
            
            print(f"✅ Status Code: {response.status_code}")
            
            # Parse and display response
            response_body = json.loads(response.get_body().decode('utf-8'))
            
            if 'error' in response_body:
                print(f"⚠️  Error: {response_body['error']}")
                print("\n💡 Tip: Make sure to set NEWS_API_KEY environment variable")
                print("   Get a free API key from: https://newsapi.org")
            else:
                total_articles = response_body.get('total', 0)
                print(f"📰 Found {total_articles} articles")
                
                if response_body.get('articles'):
                    print("\n📄 Sample Article:")
                    article = response_body['articles'][0]
                    print(f"   Title: {article.get('title', 'N/A')[:70]}...")
                    print(f"   Source: {article.get('source', 'N/A')}")
                    print(f"   Date: {article.get('publishedAt', 'N/A')}")
                    
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            print(f"   Type: {type(e).__name__}")
    
    print("\n" + "=" * 60)
    print("✅ Test suite completed!")
    print("=" * 60)
    print("\n📋 Next Steps:")
    print("1. Set your NewsAPI key in the environment or .env file:")
    print("   export NEWS_API_KEY='your_key_here'")
    print("2. Re-run this test to see live article data")
    print("3. Once working, deploy to Azure Functions!")
    print("\n🚀 For Azure deployment, see README.md")


if __name__ == '__main__':
    test_api()
