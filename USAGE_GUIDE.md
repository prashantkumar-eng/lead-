# 🎓 College & Faculty Lead Generation System
## Complete Setup & Usage Guide

---

## 📋 Table of Contents
1. [Quick Start](#quick-start)
2. [System Overview](#system-overview)
3. [Installation](#installation)
4. [Usage Examples](#usage-examples)
5. [Advanced Features](#advanced-features)
6. [Best Practices](#best-practices)
7. [Legal & Ethical Guidelines](#legal-ethical-guidelines)

---

## 🚀 Quick Start

### Step 1: Install Required Packages
```bash
pip install -r requirements.txt
```

### Step 2: Run the Script
```bash
python college_lead_scraper.py
```

### Step 3: Customize for Your College
Edit the script and change:
```python
college_name = "AIIMS Delhi"  # Change this to any college
```

---

## 🔄 System Overview

### What This Workflow Does:

**INPUT:** College Name (e.g., "AIIMS Delhi", "IIT Mumbai")

**PROCESS:**
1. 🔍 Searches for the official college website
2. 📄 Scrapes college contact information (emails, phones)
3. 👥 Finds faculty/staff directory pages
4. 📧 Extracts faculty names and contact details
5. 🔗 Searches for faculty LinkedIn profiles
6. 💾 Exports data to JSON and CSV

**OUTPUT:** 
- `college_leads.json` - Complete structured data
- `college_leads.csv` - Spreadsheet-ready format

---

## 💻 Installation

### Prerequisites
- Python 3.7 or higher
- Internet connection

### Install Dependencies
```bash
# Install required packages
pip install requests beautifulsoup4 lxml --break-system-packages

# Or use the requirements file
pip install -r requirements.txt --break-system-packages
```

---

## 📖 Usage Examples

### Example 1: Single College
```python
from college_lead_scraper import CollegeLeadScraper

scraper = CollegeLeadScraper()
results = scraper.run_workflow("AIIMS Delhi")
scraper.save_results(results)
scraper.export_to_csv(results)
```

### Example 2: Multiple Colleges
```python
colleges = [
    "AIIMS Delhi",
    "IIT Bombay",
    "Delhi University",
    "PGIMER Chandigarh"
]

scraper = CollegeLeadScraper()

for college in colleges:
    print(f"\n\nProcessing: {college}")
    results = scraper.run_workflow(college)
    
    # Save with unique filename
    scraper.save_results(results, f"{college.replace(' ', '_')}_leads.json")
    scraper.export_to_csv(results, f"{college.replace(' ', '_')}_leads.csv")
    
    # Be respectful to servers
    time.sleep(5)
```

### Example 3: Custom Search Function
```python
scraper = CollegeLeadScraper()

# Just find the website
website = scraper.search_college_website("IIT Delhi")
print(f"Website: {website}")

# Just scrape college info
college_data = scraper.scrape_college_info(website)
print(f"Emails: {college_data['emails']}")
print(f"Phones: {college_data['phones']}")
```

---

## 🎯 Advanced Features

### 1. Batch Processing with CSV Input

Create a file `colleges_list.csv`:
```csv
college_name,location
AIIMS Delhi,Delhi
IIT Bombay,Mumbai
JIPMER,Puducherry
```

Then use this script:
```python
import csv

scraper = CollegeLeadScraper()

with open('colleges_list.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        college_name = row['college_name']
        results = scraper.run_workflow(college_name)
        scraper.export_to_csv(results, f"{college_name.replace(' ', '_')}.csv")
```

### 2. Filter Faculty by Department

Add this method to filter results:
```python
def filter_by_department(self, faculty_list, department_keywords):
    """Filter faculty by department"""
    filtered = []
    for faculty in faculty_list:
        text = faculty.get('text', '').lower()
        if any(keyword.lower() in text for keyword in department_keywords):
            filtered.append(faculty)
    return filtered

# Usage
departments = ['cardiology', 'medicine', 'surgery']
filtered_faculty = scraper.filter_by_department(results['faculty_members'], departments)
```

### 3. Email Validation

Add this method:
```python
import re

def validate_email(self, email):
    """Validate email format and filter out generic ones"""
    # Valid format check
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        return False
    
    # Filter out generic emails
    generic_patterns = ['info@', 'admin@', 'webmaster@', 'support@']
    if any(pattern in email.lower() for pattern in generic_patterns):
        return False
    
    return True
```

---

## ✅ Best Practices

### 1. **Rate Limiting**
```python
import time

# Add delays between requests
time.sleep(2)  # Wait 2 seconds between requests
```

### 2. **Error Handling**
Always wrap requests in try-except blocks:
```python
try:
    response = requests.get(url, timeout=10)
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
```

### 3. **Respectful Scraping**
- Check `robots.txt` before scraping
- Use appropriate delays (2-5 seconds)
- Don't overwhelm servers with too many requests
- Identify yourself with a proper User-Agent

### 4. **Data Quality**
```python
# Remove duplicates
emails = list(set(emails))

# Clean phone numbers
phones = [re.sub(r'[^\d+]', '', phone) for phone in phones]

# Validate emails
valid_emails = [email for email in emails if '@' in email and '.' in email]
```

---

## 📊 Output Format

### JSON Output (college_leads.json)
```json
{
  "college_name": "AIIMS Delhi",
  "college_website": "https://www.aiims.edu",
  "college_contacts": {
    "emails": ["info@aiims.edu", "admin@aiims.edu"],
    "phones": ["+91-11-26588500"]
  },
  "faculty_members": [
    {
      "name": "Dr. John Doe",
      "emails": ["john.doe@aiims.edu"],
      "linkedin_profiles": ["https://linkedin.com/in/johndoe"],
      "text": "Professor of Medicine..."
    }
  ]
}
```

### CSV Output (college_leads.csv)
```csv
Type,Name,Email,Phone,LinkedIn,Website
College,AIIMS Delhi,info@aiims.edu,,https://www.aiims.edu
Faculty,Dr. John Doe,john.doe@aiims.edu,,https://linkedin.com/in/johndoe,https://www.aiims.edu
```

---

## ⚖️ Legal & Ethical Guidelines

### ✅ ALLOWED:
- Scraping publicly available information
- Collecting contact details from public websites
- Using data for legitimate outreach (scholarships, educational programs)
- Respecting robots.txt files

### ❌ NOT ALLOWED:
- Sending unsolicited spam
- Selling or sharing data without consent
- Scraping personal data from protected areas
- Violating website Terms of Service
- Using data for fraudulent purposes

### 📜 GDPR & Privacy Compliance:
1. Only collect publicly available data
2. Provide opt-out mechanisms in your outreach
3. Store data securely
4. Delete data when no longer needed
5. Be transparent about data usage

### 🎯 Best Practices for Scholarship Outreach:
1. **Personalize your message** - Reference their department/research
2. **Be clear about intent** - Explain the scholarship program
3. **Provide value** - Share relevant opportunities
4. **Respect opt-outs** - Honor unsubscribe requests
5. **Follow CAN-SPAM Act** - Include physical address, clear subject lines

---

## 🛠️ Troubleshooting

### Issue: "No module named 'requests'"
**Solution:**
```bash
pip install requests beautifulsoup4 --break-system-packages
```

### Issue: "Website not found"
**Solution:**
- Check the college name spelling
- Try variations: "AIIMS Delhi" vs "All India Institute of Medical Sciences Delhi"
- Manually provide the website URL

### Issue: "No faculty members found"
**Solution:**
- The website structure might be different
- Manually inspect the faculty page HTML
- Adjust the scraping selectors in the code

### Issue: "LinkedIn profiles not found"
**Solution:**
- LinkedIn limits automated searches
- Consider manual LinkedIn searches
- Use alternative professional networks (ResearchGate, Google Scholar)

---

## 🔧 Customization Tips

### 1. Add More Data Sources
```python
def search_researchgate(self, name):
    """Search for faculty on ResearchGate"""
    search_url = f"https://www.researchgate.net/search/researcher?q={name}"
    # Implement scraping logic
    
def search_google_scholar(self, name):
    """Search for faculty on Google Scholar"""
    search_url = f"https://scholar.google.com/scholar?q={name}"
    # Implement scraping logic
```

### 2. Add Department Filtering
```python
departments = ['medicine', 'surgery', 'pediatrics']
filtered_results = [f for f in faculty_list if any(d in f['text'].lower() for d in departments)]
```

### 3. Export to Google Sheets
```python
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# Set up Google Sheets API
scope = ['https://spreadsheets.google.com/feeds']
creds = ServiceAccountCredentials.from_json_keyfile_name('credentials.json', scope)
client = gspread.authorize(creds)

# Open spreadsheet and insert data
sheet = client.open("College Leads").sheet1
sheet.insert_row(['Name', 'Email', 'LinkedIn'], 1)
```

---

## 📞 Support & Contribution

### Need Help?
- Check the troubleshooting section
- Review the code comments
- Test with simple colleges first

### Want to Improve?
Consider adding:
- Email verification API integration
- Automatic duplicate removal
- CRM integration (Salesforce, HubSpot)
- Automated email outreach
- Progress tracking dashboard

---

## 🎓 Example Scholarship Outreach Email Template

```
Subject: [Scholarship Opportunity] Fully Funded Program for [Department] Students

Dear Dr. [Faculty Name],

I hope this email finds you well. My name is [Your Name] and I'm reaching 
out from [Your Organization].

We're offering fully-funded scholarship opportunities for students in 
[relevant field/department]. Given your expertise in [their research area], 
I thought this might interest your students.

Program Highlights:
- Full tuition coverage
- Monthly stipend
- Research opportunities
- No application fee

Eligibility: [criteria]
Deadline: [date]

Would you be willing to share this with eligible students in your department?

More details: [link]

Best regards,
[Your Name]
[Contact Information]
[Unsubscribe Link]
```

---

## 📝 Final Notes

1. **Start Small**: Test with 2-3 colleges first
2. **Review Results**: Manually check data quality
3. **Refine Process**: Adjust based on success rate
4. **Scale Gradually**: Add more colleges over time
5. **Track Metrics**: Monitor response rates

**Remember**: Quality over quantity. Focus on relevant, accurate data rather than scraping everything!

---

## 🔗 Useful Resources

- BeautifulSoup Documentation: https://www.crummy.com/software/BeautifulSoup/
- Requests Documentation: https://requests.readthedocs.io/
- Web Scraping Best Practices: https://www.scrapehero.com/
- GDPR Compliance: https://gdpr.eu/

---

Good luck with your scholarship outreach program! 🎓✨
