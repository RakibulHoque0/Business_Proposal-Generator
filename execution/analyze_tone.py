import argparse
import sys
import requests
from bs4 import BeautifulSoup

# Note: In a real environment, we'd import an LLM library here (e.g. openai)
# For this implementation, we will perform basic keyword extraction or use a dummy LLM response
# if no API key is present.

def get_website_text(url):
    try:
        if not url.startswith('http'):
            url = 'https://' + url
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Extract title and meta description
        title = soup.title.string if soup.title else ""
        meta_desc = ""
        meta = soup.find('meta', attrs={'name': 'description'})
        if meta:
            meta_desc = meta['content']
            
        # Get some body text
        body_text = ' '.join([p.get_text() for p in soup.find_all('p')])[:1000]
        
        return f"{title}\n{meta_desc}\n\n{body_text}"
    except Exception as e:
        print(f"Error scraping {url}: {e}", file=sys.stderr)
        return ""

def analyze_tone_mock(text):
    """
    Mock analysis if no LLM is available. 
    Heuristic-based tone detection.
    """
    text_lower = text.lower()
    if "save" in text_lower or "budget" in text_lower or "free" in text_lower:
        return "Value-focused, Economical"
    if "enterprise" in text_lower or "solution" in text_lower or "platform" in text_lower:
        return "Professional, Corporate, Authoritative"
    if "help" in text_lower or "community" in text_lower:
        return "Helpful, Community-Driven"
    
    return "Professional and Trustworthy"

def analyze_tone(url):
    print(f"Analyzing tone for: {url}...", file=sys.stderr)
    text = get_website_text(url)
    if not text:
        print("Could not retrieve website content. Defaulting tone.", file=sys.stderr)
        return "Professional"

    return analyze_tone_mock(text)

def main():
    parser = argparse.ArgumentParser(description='Analyze brand tone from website.')
    parser.add_argument('--url', type=str, required=True, help='Website URL')
    args = parser.parse_args()

    tone = analyze_tone(args.url)
    # Output ONLY the tone to stdout for piping
    print(tone)

if __name__ == '__main__':
    main()
