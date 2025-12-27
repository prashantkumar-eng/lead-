"""
QUICK START EXAMPLE
Simple script to get you started immediately
"""

from college_lead_scraper import CollegeLeadScraper

# Create scraper instance
scraper = CollegeLeadScraper()

# Example 1: Single college (AIIMS Delhi)
print("Example 1: Scraping AIIMS Delhi")
print("="*60)
results = scraper.run_workflow("AIIMS Delhi")
scraper.save_results(results, "aiims_delhi_leads.json")
scraper.export_to_csv(results, "aiims_delhi_leads.csv")

print("\n✅ Done! Check these files:")
print("   - aiims_delhi_leads.json")
print("   - aiims_delhi_leads.csv")

# Example 2: Try your own college
print("\n\nExample 2: Try your own college")
print("="*60)
your_college = "IIT Delhi"  # Change this to any college name
results = scraper.run_workflow(your_college)
scraper.save_results(results, "my_college_leads.json")
scraper.export_to_csv(results, "my_college_leads.csv")

print("\n✅ All done!")
