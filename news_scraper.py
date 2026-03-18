#!/usr/bin/env python3

import requests
from bs4 import BeautifulSoup
from datetime import datetime
import csv
import json

GREEN = '\033[92m'
BLUE = '\033[94m'
YELLOW = '\033[93m'
RESET = '\033[0m'

def scrape_hacker_news():
    url = "https://news.ycombinator.com/"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        articles = []
        
        story_links = soup.find_all('span', class_='titleline')
        
        for i, story in enumerate(story_links[:10], 1):
            link_tag = story.find('a')
            if link_tag:
                title = link_tag.get_text()
                url = link_tag.get('href', '')
                
                if not url.startswith('http'):
                    url = f"https://news.ycombinator.com/{url}"
                
                articles.append({
                    'rank': i,
                    'title': title,
                    'url': url,
                    'source': 'Hacker News'
                })
        
        return articles
    
    except Exception as e:
        print(f"Error scraping Hacker News: {e}")
        return []

def display_articles(articles):
    print("=" * 80)
    print(f"{BLUE}                    NEWS HEADLINES{RESET}")
    print("=" * 80)
    print(f"Scraped: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total articles: {len(articles)}")
    print()
    
    for article in articles:
        print(f"{GREEN}[{article['rank']}]{RESET} {article['title']}")
        print(f"    {YELLOW}{article['url']}{RESET}")
        print(f"    Source: {article['source']}")
        print()
    
    print("=" * 80)

def save_to_csv(articles, filename="news_headlines.csv"):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Timestamp', 'Rank', 'Title', 'URL', 'Source'])
        
        for article in articles:
            writer.writerow([
                timestamp,
                article['rank'],
                article['title'],
                article['url'],
                article['source']
            ])
    
    print(f"{GREEN}Saved to {filename}{RESET}")

def save_to_json(articles, filename="news_headlines.json"):
    data = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'articles': articles
    }
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"{GREEN}Saved to {filename}{RESET}")

def main():
    print(f"{GREEN}Starting News Scraper...{RESET}\n")
    
    print("Scraping Hacker News...")
    articles = scrape_hacker_news()
    
    if articles:
        display_articles(articles)
        
        save_choice = input("\nSave results? (csv/json/both/n): ").lower()
        
        if save_choice in ['csv', 'both']:
            save_to_csv(articles)
        
        if save_choice in ['json', 'both']:
            save_to_json(articles)
        
        if save_choice == 'n':
            print("Results not saved.")
    else:
        print("No articles found.")

if __name__ == "__main__":
    main()
