import os
import re
import requests
from django.conf import settings


def search_google(query, num_results=10):
    """Search Google using Custom Search API to find public LinkedIn profiles."""
    api_key = settings.GOOGLE_API_KEY or os.getenv('GOOGLE_API_KEY', '')
    cse_id = settings.GOOGLE_CSE_ID or os.getenv('GOOGLE_CSE_ID', '')

    if not api_key or not cse_id:
        # Return mock/demo data if no API keys configured
        return generate_demo_results(query)

    try:
        url = "https://www.googleapis.com/customsearch/v1"
        params = {
            'key': api_key,
            'cx': cse_id,
            'q': f"site:linkedin.com {query}",
            'num': min(num_results, 10),
        }
        response = requests.get(url, params=params, timeout=15)
        data = response.json()

        results = []
        items = data.get('items', [])
        for item in items:
            parsed = parse_search_result(item)
            if parsed:
                results.append(parsed)
        return results
    except Exception as e:
        print(f"Google search error: {e}")
        return generate_demo_results(query)


def parse_search_result(item):
    """Parse a Google search result into structured profile data."""
    title = item.get('title', '')
    link = item.get('link', '')
    snippet = item.get('snippet', '')

    # Only include linkedin.com results
    if 'linkedin.com' not in link:
        return None

    # Extract name and title from title
    name, job_title = extract_name_title(title)

    # Extract company from snippet
    company = extract_company(snippet, title)

    return {
        'name': name,
        'title': job_title,
        'company': company,
        'linkedin_url': link,
        'summary': snippet,
        'source': 'google_search'
    }


def extract_name_title(title):
    """Extract name and title from search result title."""
    parts = title.split(' - ', 1)
    if len(parts) == 2:
        name = parts[0].strip()
        job_title = parts[1].strip()
        # Remove "| LinkedIn" suffix
        job_title = re.sub(r'\s*\|\s*LinkedIn.*$', '', job_title, flags=re.I)
        return name, job_title
    return title.strip(), ''


def extract_company(snippet, title):
    """Try to extract company name from text."""
    # Common patterns
    patterns = [
        r'at\s+([A-Z][A-Za-z0-9\s&]+?)(?:\s|$|\.|,|;)',
        r'@\s*([A-Z][A-Za-z0-9\s&]+?)(?:\s|$|\.|,|;)',
    ]
    for pattern in patterns:
        match = re.search(pattern, snippet + ' ' + title)
        if match:
            company = match.group(1).strip()
            if len(company) > 1 and len(company) < 50:
                return company
    return ''


def generate_demo_results(query):
    """Generate realistic demo results when no API keys are available."""
    demo_profiles = [
        {"name": "Rahul Sharma", "title": "Senior ML Engineer", "company": "Google", "location": "Bangalore, India"},
        {"name": "Priya Patel", "title": "Staff Software Engineer", "company": "Amazon", "location": "Seattle, WA"},
        {"name": "Amit Kumar", "title": "AI Research Scientist", "company": "Microsoft", "location": "Hyderabad, India"},
        {"name": "Sneha Gupta", "title": "Product Manager", "company": "Meta", "location": "Menlo Park, CA"},
        {"name": "Vikram Singh", "title": "Backend Engineer", "company": "Netflix", "location": "Los Gatos, CA"},
        {"name": "Ananya Reddy", "title": "Data Science Lead", "company": "Uber", "location": "San Francisco, CA"},
        {"name": "Rajesh Verma", "title": "Cloud Architect", "company": "AWS", "location": "Mumbai, India"},
        {"name": "Divya Nair", "title": "Frontend Developer", "company": "Adobe", "location": "Bangalore, India"},
    ]

    query_lower = query.lower()
    results = []

    for p in demo_profiles:
        score = 0
        if p['name'].lower() in query_lower:
            score += 3
        if p['company'].lower() in query_lower:
            score += 2
        if p['title'].lower() in query_lower:
            score += 1
        for word in query_lower.split():
            if len(word) > 2:
                if word in p['name'].lower() or word in p['company'].lower() or word in p['title'].lower():
                    score += 0.5

        if score > 0.5 or query_lower.strip() in ('', '*', 'all'):
            results.append({
                'name': p['name'],
                'title': p['title'],
                'company': p['company'],
                'location': p['location'],
                'linkedin_url': f"https://linkedin.com/in/{p['name'].lower().replace(' ', '-')}",
                'summary': f"{p['name']} is a {p['title']} at {p['company']} based in {p['location']}.",
                'source': 'demo_data'
            })

    return results[:6]

