"""
Batch College Lead Generator
Process multiple colleges at once and generate consolidated reports
"""

from college_lead_scraper import CollegeLeadScraper
import time
import json
import csv
from datetime import datetime

class BatchLeadGenerator:
    def __init__(self):
        self.scraper = CollegeLeadScraper()
        self.all_results = []
    
    def process_colleges(self, college_list):
        """Process a list of colleges"""
        print("="*60)
        print("🎓 BATCH LEAD GENERATION")
        print(f"📊 Processing {len(college_list)} colleges")
        print("="*60)
        
        for idx, college_name in enumerate(college_list, 1):
            print(f"\n\n[{idx}/{len(college_list)}] Processing: {college_name}")
            print("-"*60)
            
            try:
                results = self.scraper.run_workflow(college_name)
                results['processed_at'] = datetime.now().isoformat()
                self.all_results.append(results)
                
                # Save individual results
                filename = college_name.replace(' ', '_').replace('/', '_')
                self.scraper.save_results(results, f"{filename}_leads.json")
                self.scraper.export_to_csv(results, f"{filename}_leads.csv")
                
                # Be respectful to servers - wait between colleges
                if idx < len(college_list):
                    print(f"\n⏳ Waiting 5 seconds before next college...")
                    time.sleep(5)
                    
            except Exception as e:
                print(f"❌ Error processing {college_name}: {e}")
                continue
        
        return self.all_results
    
    def generate_consolidated_report(self):
        """Generate a consolidated report of all colleges"""
        print("\n" + "="*60)
        print("📊 GENERATING CONSOLIDATED REPORT")
        print("="*60)
        
        # Save all results to one JSON file
        with open('consolidated_leads.json', 'w', encoding='utf-8') as f:
            json.dump(self.all_results, f, indent=2, ensure_ascii=False)
        
        # Create consolidated CSV
        csv_data = []
        
        for result in self.all_results:
            college_name = result['college_name']
            website = result.get('college_website', 'N/A')
            
            # Add college-level contacts
            for email in result['college_contacts'].get('emails', []):
                csv_data.append({
                    'College': college_name,
                    'Type': 'College',
                    'Name': college_name,
                    'Email': email,
                    'Phone': ', '.join(result['college_contacts'].get('phones', [])),
                    'LinkedIn': '',
                    'Website': website
                })
            
            # Add faculty contacts
            for faculty in result['faculty_members']:
                csv_data.append({
                    'College': college_name,
                    'Type': 'Faculty',
                    'Name': faculty.get('name', 'Unknown'),
                    'Email': ', '.join(faculty.get('emails', [])),
                    'Phone': '',
                    'LinkedIn': ', '.join(faculty.get('linkedin_profiles', [])),
                    'Website': website
                })
        
        # Write consolidated CSV
        if csv_data:
            with open('consolidated_leads.csv', 'w', newline='', encoding='utf-8') as f:
                fieldnames = ['College', 'Type', 'Name', 'Email', 'Phone', 'LinkedIn', 'Website']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(csv_data)
            
            print(f"✅ Consolidated CSV saved: consolidated_leads.csv")
            print(f"✅ Total contacts: {len(csv_data)}")
        
        # Generate summary statistics
        self.print_summary()
    
    def print_summary(self):
        """Print summary statistics"""
        print("\n" + "="*60)
        print("📈 SUMMARY STATISTICS")
        print("="*60)
        
        total_colleges = len(self.all_results)
        total_faculty = sum(len(r['faculty_members']) for r in self.all_results)
        total_emails = sum(
            len(r['college_contacts'].get('emails', [])) + 
            sum(len(f.get('emails', [])) for f in r['faculty_members'])
            for r in self.all_results
        )
        
        print(f"🎓 Total Colleges Processed: {total_colleges}")
        print(f"👥 Total Faculty Members Found: {total_faculty}")
        print(f"📧 Total Email Addresses: {total_emails}")
        
        # Per college breakdown
        print("\n📋 Per College Breakdown:")
        print("-"*60)
        for result in self.all_results:
            college = result['college_name']
            faculty_count = len(result['faculty_members'])
            email_count = len(result['college_contacts'].get('emails', []))
            
            print(f"  {college}:")
            print(f"    - Faculty: {faculty_count}")
            print(f"    - College Emails: {email_count}")
        
        print("="*60)


# Example usage
if __name__ == "__main__":
    # List of colleges to process
    colleges = [
        "AIIMS Delhi",
        "PGIMER Chandigarh",
        "JIPMER Puducherry",
        "CMC Vellore",
        "SGPGI Lucknow"
    ]
    
    # You can also load from a file
    # with open('colleges.txt', 'r') as f:
    #     colleges = [line.strip() for line in f.readlines()]
    
    # Create batch generator
    batch_generator = BatchLeadGenerator()
    
    # Process all colleges
    results = batch_generator.process_colleges(colleges)
    
    # Generate consolidated report
    batch_generator.generate_consolidated_report()
    
    print("\n✅ Batch processing complete!")
    print("📁 Check these files:")
    print("   - consolidated_leads.csv (all contacts)")
    print("   - consolidated_leads.json (full data)")
    print("   - Individual college files (*_leads.csv)")
