# 📊 Workflow Visualization

## Complete Lead Generation Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                     START: College Name Input                    │
│                     (e.g., "AIIMS Delhi")                       │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│  STEP 1: Search for Official Website                            │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━                         │
│  • Uses DuckDuckGo search                                       │
│  • Finds official college website                               │
│  • Returns: https://www.aiims.edu                               │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│  STEP 2: Scrape College Homepage                                │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━                         │
│  Extracts:                                                       │
│  ✓ Email addresses (info@, contact@, etc.)                     │
│  ✓ Phone numbers (+91-xxx, etc.)                               │
│  ✓ Links to faculty/staff pages                                │
│                                                                  │
│  Output: College contact info + faculty page URLs               │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│  STEP 3: Scrape Faculty Pages                                   │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━                         │
│  For each faculty page found:                                    │
│  • Extract faculty names                                         │
│  • Extract email addresses                                       │
│  • Extract department info                                       │
│  • Extract phone numbers                                         │
│                                                                  │
│  Output: List of faculty with contact details                   │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│  STEP 4: Search Professional Networks                           │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━                         │
│  For each faculty member:                                        │
│  • Search LinkedIn profiles                                      │
│  • Search Google Scholar (optional)                             │
│  • Search ResearchGate (optional)                               │
│                                                                  │
│  Output: Professional profile links                             │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│  STEP 5: Data Processing                                        │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━                         │
│  • Validate email addresses                                      │
│  • Remove duplicates                                             │
│  • Filter by department (optional)                              │
│  • Clean phone numbers                                           │
│                                                                  │
│  Output: Clean, validated contact data                          │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│  STEP 6: Export Results                                         │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━                         │
│  Generates:                                                      │
│  📄 JSON file (complete structured data)                        │
│  📊 CSV file (Excel/Google Sheets ready)                        │
│  📈 Summary report (statistics)                                 │
│                                                                  │
│  Output: Ready-to-use contact lists                             │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                    END: Lead List Generated                      │
│                                                                  │
│  ✅ College contacts collected                                  │
│  ✅ Faculty contacts collected                                  │
│  ✅ LinkedIn profiles found                                     │
│  ✅ Data validated and exported                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Data Flow Diagram

```
INPUT                 PROCESSING              OUTPUT
─────                 ──────────              ──────

College Name    →    Web Search        →    Website URL
                           ↓
Website URL     →    HTML Scraping     →    Contact Info
                           ↓                      ↓
                     Parse Faculty      →    ├─ Emails
                     Directory               ├─ Phones
                           ↓                 └─ Names
                     LinkedIn Search    →    Profile Links
                           ↓
                     Validation         →    Clean Data
                           ↓
                     Export             →    CSV + JSON
```

---

## Batch Processing Flow

```
┌──────────────────┐
│ colleges_list.txt│
│                  │
│ - AIIMS Delhi    │
│ - IIT Bombay     │
│ - DU             │
│ - ...            │
└────────┬─────────┘
         │
         ▼
┌─────────────────────────────────┐
│   For Each College:             │
│   1. Search website             │
│   2. Scrape contacts            │──────┐
│   3. Find faculty               │      │
│   4. Search LinkedIn            │      │
│   5. Save individual file       │      │
│   6. Wait 5 seconds             │      │
└────────┬────────────────────────┘      │
         │                                │
         │ (Repeat for all colleges)     │
         ▼                                │
┌─────────────────────────────────┐      │
│  Generate Consolidated Report:  │      │
│  • Merge all results             │◄─────┘
│  • Remove duplicates             │
│  • Create summary stats          │
│  • Export master CSV             │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│  OUTPUTS:                       │
│  • Individual CSVs per college  │
│  • consolidated_leads.csv       │
│  • consolidated_leads.json      │
│  • Summary statistics           │
└─────────────────────────────────┘
```

---

## Decision Tree: What to Scrape

```
                     Start with College Name
                              │
                              ▼
                    ┌─────────────────────┐
                    │  Official Website   │
                    │  Available?         │
                    └──────┬──────────────┘
                           │
            ┌──────────────┴──────────────┐
            │                             │
           YES                           NO
            │                             │
            ▼                             ▼
    ┌───────────────┐           ┌────────────────┐
    │ Scrape        │           │ Try alternate  │
    │ Homepage      │           │ search terms   │
    └───────┬───────┘           └────────┬───────┘
            │                            │
            ▼                            └──────┐
    ┌───────────────┐                          │
    │ Faculty Pages │◄─────────────────────────┘
    │ Found?        │
    └───────┬───────┘
            │
    ┌───────┴────────┐
    │                │
   YES              NO
    │                │
    ▼                ▼
┌──────────┐   ┌─────────────┐
│ Scrape   │   │ Use only    │
│ Faculty  │   │ college     │
│ Pages    │   │ contacts    │
└────┬─────┘   └──────┬──────┘
     │                │
     ▼                │
┌──────────┐          │
│ Search   │          │
│ LinkedIn │          │
└────┬─────┘          │
     │                │
     └────────┬───────┘
              │
              ▼
      ┌───────────────┐
      │ Export Data   │
      └───────────────┘
```

---

## Data Structure

### JSON Output Structure
```json
{
  "college_name": "AIIMS Delhi",
  "college_website": "https://www.aiims.edu",
  "college_contacts": {
    "emails": [
      "info@aiims.edu",
      "admissions@aiims.edu"
    ],
    "phones": [
      "+91-11-26588500",
      "+91-11-26588700"
    ]
  },
  "faculty_members": [
    {
      "name": "Dr. John Doe",
      "emails": ["john.doe@aiims.edu"],
      "linkedin_profiles": ["https://linkedin.com/in/johndoe"],
      "text": "Professor of Medicine, Department of Cardiology..."
    }
  ]
}
```

### CSV Output Structure
```
Type    | College      | Name          | Email              | LinkedIn
--------|--------------|---------------|--------------------|-----------------
College | AIIMS Delhi  | AIIMS Delhi   | info@aiims.edu     | 
Faculty | AIIMS Delhi  | Dr. John Doe  | john.doe@aiims.edu | linkedin.com/in/...
Faculty | AIIMS Delhi  | Dr. Jane Smith| jane.s@aiims.edu   | linkedin.com/in/...
```

---

## Error Handling Flow

```
                    Request Made
                         │
                         ▼
              ┌──────────────────┐
              │  Connection OK?  │
              └────────┬─────────┘
                       │
         ┌─────────────┴─────────────┐
         │                           │
        YES                         NO
         │                           │
         ▼                           ▼
┌────────────────┐         ┌──────────────────┐
│ Parse HTML     │         │ Retry (max 3x)   │
└────────┬───────┘         └────────┬─────────┘
         │                          │
         ▼                          │
┌────────────────┐                  │
│ Data Found?    │                  │
└────────┬───────┘                  │
         │                          │
  ┌──────┴────────┐                 │
  │               │                 │
 YES             NO                 │
  │               │                 │
  ▼               ▼                 ▼
Save          Log Error      Skip College
Results       Continue       Continue
```

---

## Performance Optimization

### Single College
```
Estimated Time: 30-60 seconds
• Website search: ~5s
• Homepage scrape: ~3s
• Faculty page scrape: ~5s per page
• LinkedIn search: ~2s per faculty
```

### Batch Processing (10 Colleges)
```
Estimated Time: 10-15 minutes
• Per college: ~60s
• Delays between colleges: 5s each
• Total: ~10 colleges × 65s = ~11 minutes
```

### Optimization Tips
```
┌─────────────────────────────────────┐
│ SPEED UP:                           │
│ • Reduce LinkedIn searches          │
│ • Limit faculty pages scraped       │
│ • Use concurrent requests (advanced)│
│                                     │
│ IMPROVE QUALITY:                    │
│ • Increase delays                   │
│ • Add manual verification step      │
│ • Use specific search terms         │
└─────────────────────────────────────┘
```

---

## Success Metrics

```
┌─────────────────────────────────────────────┐
│ QUALITY METRICS                             │
├─────────────────────────────────────────────┤
│ • Email validity rate: > 80%                │
│ • Faculty-to-email ratio: > 60%             │
│ • LinkedIn match rate: > 40%                │
│ • Duplicate rate: < 10%                     │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│ OUTREACH METRICS                            │
├─────────────────────────────────────────────┤
│ • Email deliverability: > 90%               │
│ • Open rate: 20-30% (typical)               │
│ • Response rate: 5-10% (typical)            │
│ • Conversion rate: 1-3% (typical)           │
└─────────────────────────────────────────────┘
```
