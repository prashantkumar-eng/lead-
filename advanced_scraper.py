"""
ADVANCED LEAD SCRAPER
Enhanced version with filtering, validation, and export options
"""

from college_lead_scraper import CollegeLeadScraper
import re
import json

class AdvancedLeadScraper(CollegeLeadScraper):
    """Enhanced scraper with additional features"""
    
    def __init__(self):
        super().__init__()
        self.email_blacklist = ['info@', 'webmaster@', 'admin@', 'support@', 'noreply@']
    
    def validate_email(self, email):
        """Validate email and filter out generic ones"""
        # Check format
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, email):
            return False
        
        # Filter generic emails
        email_lower = email.lower()
        if any(generic in email_lower for generic in self.email_blacklist):
            return False
        
        return True
    
    def filter_by_department(self, faculty_list, department_keywords):
        """Filter faculty members by department keywords"""
        filtered = []
        for faculty in faculty_list:
            text = faculty.get('text', '').lower()
            if any(keyword.lower() in text for keyword in department_keywords):
                filtered.append(faculty)
        return filtered
    
    def enrich_with_google_scholar(self, faculty_name):
        """Search Google Scholar for faculty publications (basic search)"""
        search_query = f"{faculty_name} site:scholar.google.com"
        # This is a placeholder - actual implementation would need more sophisticated scraping
        return f"https://scholar.google.com/scholar?q={faculty_name.replace(' ', '+')}"
    
    def deduplicate_contacts(self, results):
        """Remove duplicate contacts from results"""
        # Deduplicate emails
        results['college_contacts']['emails'] = list(set(results['college_contacts']['emails']))
        results['college_contacts']['phones'] = list(set(results['college_contacts']['phones']))
        
        # Deduplicate faculty
        seen_emails = set()
        unique_faculty = []
        
        for faculty in results['faculty_members']:
            faculty_emails = faculty.get('emails', [])
            # Check if any email is new
            is_new = any(email not in seen_emails for email in faculty_emails)
            
            if is_new:
                for email in faculty_emails:
                    seen_emails.add(email)
                unique_faculty.append(faculty)
        
        results['faculty_members'] = unique_faculty
        return results
    
    def validate_contacts(self, results):
        """Validate all email addresses in results"""
        # Validate college emails
        validated_emails = [email for email in results['college_contacts']['emails'] 
                          if self.validate_email(email)]
        results['college_contacts']['emails'] = validated_emails
        
        # Validate faculty emails
        for faculty in results['faculty_members']:
            validated_emails = [email for email in faculty.get('emails', []) 
                              if self.validate_email(email)]
            faculty['emails'] = validated_emails
        
        return results
    
    def export_by_department(self, results, department_keywords, filename):
        """Export only contacts from specific departments"""
        filtered_faculty = self.filter_by_department(
            results['faculty_members'], 
            department_keywords
        )
        
        # Create filtered results
        filtered_results = results.copy()
        filtered_results['faculty_members'] = filtered_faculty
        
        # Export
        self.export_to_csv(filtered_results, filename)
        print(f"✅ Exported {len(filtered_faculty)} faculty from target departments")
    
    def generate_report(self, results):
        """Generate a detailed report"""
        print("\n" + "="*60)
        print("📊 DETAILED REPORT")
        print("="*60)
        
        print(f"\n🎓 College: {results['college_name']}")
        print(f"🌐 Website: {results['college_website']}")
        
        # College contacts
        print(f"\n📧 College Contacts:")
        print(f"   Emails: {len(results['college_contacts']['emails'])}")
        for email in results['college_contacts']['emails'][:5]:  # Show first 5
            print(f"      - {email}")
        if len(results['college_contacts']['emails']) > 5:
            print(f"      ... and {len(results['college_contacts']['emails']) - 5} more")
        
        print(f"\n   Phones: {len(results['college_contacts']['phones'])}")
        for phone in results['college_contacts']['phones'][:3]:  # Show first 3
            print(f"      - {phone}")
        
        # Faculty stats
        print(f"\n👥 Faculty Members: {len(results['faculty_members'])}")
        
        # Count faculty with emails
        with_emails = sum(1 for f in results['faculty_members'] if f.get('emails'))
        print(f"   With emails: {with_emails}")
        
        # Count faculty with LinkedIn
        with_linkedin = sum(1 for f in results['faculty_members'] if f.get('linkedin_profiles'))
        print(f"   With LinkedIn: {with_linkedin}")
        
        # Sample faculty
        print(f"\n   Sample Faculty:")
        for faculty in results['faculty_members'][:3]:
            name = faculty.get('name', 'Unknown')
            emails = ', '.join(faculty.get('emails', [])[:2])
            print(f"      - {name}")
            if emails:
                print(f"        Email: {emails}")
        
        print("="*60)


# Example usage
if __name__ == "__main__":
    # Create advanced scraper
    scraper = AdvancedLeadScraper()
    
    # Example 1: Basic workflow with validation
    print("EXAMPLE 1: AIIMS Delhi with Validation")
    print("="*60)
    results = scraper.run_workflow("AIIMS Delhi")
    
    # Validate and deduplicate
    results = scraper.validate_contacts(results)
    results = scraper.deduplicate_contacts(results)
    
    # Generate detailed report
    scraper.generate_report(results)
    
    # Export
    scraper.export_to_csv(results, "aiims_validated_leads.csv")
    
    # Example 2: Filter by department
    print("\n\nEXAMPLE 2: Filter by Department")
    print("="*60)
    departments = ['medicine', 'cardiology', 'surgery']
    scraper.export_by_department(results, departments, "aiims_medicine_leads.csv")
    
    # Example 3: Export with specific criteria
    print("\n\nEXAMPLE 3: Faculty with Emails Only")
    print("="*60)
    faculty_with_emails = [f for f in results['faculty_members'] if f.get('emails')]
    filtered_results = results.copy()
    filtered_results['faculty_members'] = faculty_with_emails
    scraper.export_to_csv(filtered_results, "aiims_email_contacts.csv")
    print(f"✅ Exported {len(faculty_with_emails)} faculty with email addresses")
