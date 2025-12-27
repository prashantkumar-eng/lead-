"""
College & Faculty Lead Generation Workflow
Extracts contact details from college websites and finds faculty on LinkedIn/professional sites
"""

import requests
from bs4 import BeautifulSoup
import re
import json
import time
from urllib.parse import urljoin, urlparse
import csv

class CollegeLeadScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.results = []
    
    def search_college_website(self, college_name):
        """Find the official college website using Google search"""
        print(f"\n🔍 Searching for: {college_name}")
        
        # Use DuckDuckGo HTML search (no API key needed)
        search_url = f"https://html.duckduckgo.com/html/?q={college_name.replace(' ', '+')}+official+website"
        
        try:
            response = requests.get(search_url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract first result link
            result = soup.find('a', class_='result__a')
            if result:
                website = result.get('href')
                print(f"✅ Found website: {website}")
                return website
        except Exception as e:
            print(f"❌ Search error: {e}")
        
        return None
    
    def extract_emails(self, text):
        """Extract email addresses from text"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        return list(set(re.findall(email_pattern, text)))
    
    def extract_phones(self, text):
        """Extract phone numbers from text"""
        phone_patterns = [
            r'\+?91[-.\s]?\d{10}',  # Indian format
            r'\+?\d{1,3}[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',  # International
            r'\d{3}[-.\s]?\d{3}[-.\s]?\d{4}'  # US format
        ]
        phones = []
        for pattern in phone_patterns:
            phones.extend(re.findall(pattern, text))
        return list(set(phones))
    
    def scrape_college_info(self, website):
        """Scrape basic college information and contact details"""
        print(f"\n📄 Scraping college website: {website}")
        
        college_data = {
            'website': website,
            'emails': [],
            'phones': [],
            'faculty_pages': []
        }
        
        try:
            response = requests.get(website, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract all text
            text = soup.get_text()
            
            # Find contact details
            college_data['emails'] = self.extract_emails(text)
            college_data['phones'] = self.extract_phones(text)
            
            # Find faculty/staff pages
            faculty_keywords = ['faculty', 'staff', 'professors', 'teachers', 'department', 'people']
            for link in soup.find_all('a', href=True):
                link_text = link.get_text().lower()
                link_href = link['href']
                
                if any(keyword in link_text or keyword in link_href.lower() for keyword in faculty_keywords):
                    full_url = urljoin(website, link_href)
                    if full_url not in college_data['faculty_pages']:
                        college_data['faculty_pages'].append(full_url)
            
            print(f"✅ Found {len(college_data['emails'])} emails")
            print(f"✅ Found {len(college_data['phones'])} phone numbers")
            print(f"✅ Found {len(college_data['faculty_pages'])} faculty pages")
            
        except Exception as e:
            print(f"❌ Error scraping college: {e}")
        
        return college_data
    
    def scrape_faculty_page(self, faculty_url):
        """Extract faculty names and details from faculty page"""
        print(f"\n👥 Scraping faculty page: {faculty_url}")
        
        faculty_list = []
        
        try:
            response = requests.get(faculty_url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Look for common faculty listing patterns
            # Strategy 1: Find all email addresses and associated names
            text = soup.get_text()
            emails = self.extract_emails(text)
            
            # Strategy 2: Look for structured data (tables, lists)
            tables = soup.find_all('table')
            for table in tables:
                rows = table.find_all('tr')
                for row in rows:
                    cells = row.find_all(['td', 'th'])
                    if len(cells) >= 2:
                        # Try to identify name and email patterns
                        row_text = ' '.join([cell.get_text() for cell in cells])
                        row_emails = self.extract_emails(row_text)
                        
                        if row_emails:
                            faculty_list.append({
                                'text': row_text.strip(),
                                'emails': row_emails
                            })
            
            # Strategy 3: Look for div/section with class containing 'faculty', 'staff', 'profile'
            faculty_sections = soup.find_all(['div', 'section', 'article'], 
                                            class_=re.compile(r'faculty|staff|profile|member', re.I))
            
            for section in faculty_sections:
                section_emails = self.extract_emails(section.get_text())
                if section_emails:
                    # Try to find name (usually in h2, h3, or strong tags)
                    name_tag = section.find(['h2', 'h3', 'h4', 'strong', 'b'])
                    name = name_tag.get_text().strip() if name_tag else "Unknown"
                    
                    faculty_list.append({
                        'name': name,
                        'emails': section_emails,
                        'text': section.get_text()[:200]  # First 200 chars
                    })
            
            print(f"✅ Found {len(faculty_list)} faculty members")
            
        except Exception as e:
            print(f"❌ Error scraping faculty page: {e}")
        
        return faculty_list
    
    def search_linkedin(self, name, college_name):
        """Search for faculty on LinkedIn (basic web search)"""
        print(f"\n🔗 Searching LinkedIn for: {name} at {college_name}")
        
        search_query = f"{name} {college_name} site:linkedin.com"
        search_url = f"https://html.duckduckgo.com/html/?q={search_query.replace(' ', '+')}"
        
        linkedin_profiles = []
        
        try:
            response = requests.get(search_url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract LinkedIn URLs
            for link in soup.find_all('a', class_='result__a'):
                href = link.get('href', '')
                if 'linkedin.com' in href:
                    linkedin_profiles.append(href)
            
            if linkedin_profiles:
                print(f"✅ Found {len(linkedin_profiles)} LinkedIn profile(s)")
            
        except Exception as e:
            print(f"❌ LinkedIn search error: {e}")
        
        return linkedin_profiles
    
    def run_workflow(self, college_name):
        """Main workflow execution"""
        print("="*60)
        print(f"🎓 COLLEGE LEAD GENERATION WORKFLOW")
        print("="*60)
        
        workflow_results = {
            'college_name': college_name,
            'college_website': None,
            'college_contacts': {},
            'faculty_members': []
        }
        
        # Step 1: Find college website
        website = self.search_college_website(college_name)
        if not website:
            print("❌ Could not find college website")
            return workflow_results
        
        workflow_results['college_website'] = website
        
        # Step 2: Scrape college information
        time.sleep(2)  # Be polite to servers
        college_data = self.scrape_college_info(website)
        workflow_results['college_contacts'] = {
            'emails': college_data['emails'],
            'phones': college_data['phones']
        }
        
        # Step 3: Scrape faculty pages
        for faculty_page in college_data['faculty_pages'][:3]:  # Limit to first 3 pages
            time.sleep(2)
            faculty_list = self.scrape_faculty_page(faculty_page)
            
            # Step 4: Search LinkedIn for each faculty member
            for faculty in faculty_list[:5]:  # Limit to first 5 per page
                time.sleep(1)
                name = faculty.get('name', 'Unknown')
                
                if name != 'Unknown':
                    linkedin_profiles = self.search_linkedin(name, college_name)
                    faculty['linkedin_profiles'] = linkedin_profiles
                
                workflow_results['faculty_members'].append(faculty)
        
        return workflow_results
    
    def save_results(self, results, filename='college_leads.json'):
        """Save results to JSON file"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"\n💾 Results saved to {filename}")
    
    def export_to_csv(self, results, filename='college_leads.csv'):
        """Export results to CSV for easy use"""
        csv_data = []
        
        # Add college contacts
        college_name = results['college_name']
        for email in results['college_contacts'].get('emails', []):
            csv_data.append({
                'Type': 'College',
                'Name': college_name,
                'Email': email,
                'Phone': '',
                'LinkedIn': '',
                'Website': results['college_website']
            })
        
        # Add faculty contacts
        for faculty in results['faculty_members']:
            name = faculty.get('name', 'Unknown')
            emails = ', '.join(faculty.get('emails', []))
            linkedin = ', '.join(faculty.get('linkedin_profiles', []))
            
            csv_data.append({
                'Type': 'Faculty',
                'Name': name,
                'Email': emails,
                'Phone': '',
                'LinkedIn': linkedin,
                'Website': results['college_website']
            })
        
        # Write CSV
        if csv_data:
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=['Type', 'Name', 'Email', 'Phone', 'LinkedIn', 'Website'])
                writer.writeheader()
                writer.writerows(csv_data)
            print(f"📊 CSV exported to {filename}")


# Example usage
if __name__ == "__main__":
    scraper = CollegeLeadScraper()
    
    # Example: AIIMS Delhi
    college_name = "AIIMS Delhi"
    
    results = scraper.run_workflow(college_name)
    
    # Save results
    scraper.save_results(results, 'college_leads.json')
    scraper.export_to_csv(results, 'college_leads.csv')
    
    # Print summary
    print("\n" + "="*60)
    print("📊 RESULTS SUMMARY")
    print("="*60)
    print(f"College: {results['college_name']}")
    print(f"Website: {results['college_website']}")
    print(f"College Emails Found: {len(results['college_contacts'].get('emails', []))}")
    print(f"College Phones Found: {len(results['college_contacts'].get('phones', []))}")
    print(f"Faculty Members Found: {len(results['faculty_members'])}")
    print("="*60)
