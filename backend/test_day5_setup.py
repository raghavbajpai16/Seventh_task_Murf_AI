"""
Quick test script to verify Day 5 SDR agent setup
"""
import json
from pathlib import Path

# Test FAQ loading
FAQ_FILE = Path(__file__).parent.parent / "shared-data" / "day5_zerodha_faq.json"

print("=" * 60)
print("Day 5 SDR Agent - Setup Verification")
print("=" * 60)
print()

# Check FAQ file
if FAQ_FILE.exists():
    with open(FAQ_FILE, "r") as f:
        faq_content = json.load(f)
    print(f"✅ FAQ file found: {FAQ_FILE}")
    print(f"✅ Loaded {len(faq_content)} FAQ entries")
    print()
    print("FAQ Topics:")
    for faq in faq_content:
        print(f"  - {faq['id']}: {faq['question']}")
else:
    print(f"❌ FAQ file not found: {FAQ_FILE}")

print()

# Check leads file
LEADS_FILE = Path(__file__).parent.parent / "shared-data" / "day5_leads.json"
if LEADS_FILE.exists():
    print(f"✅ Leads file found: {LEADS_FILE}")
    with open(LEADS_FILE, "r") as f:
        leads = json.load(f)
    print(f"✅ Current leads count: {len(leads)}")
else:
    print(f"❌ Leads file not found: {LEADS_FILE}")

print()

# Test FAQ search function
def find_relevant_faq(query: str, faq_content):
    """Find the most relevant FAQ entry based on keyword matching."""
    query_lower = query.lower()
    
    best_match = None
    best_score = 0
    
    for faq in faq_content:
        score = 0
        
        # Check keywords
        for keyword in faq["keywords"]:
            if keyword in query_lower:
                score += 2
        
        # Check question similarity
        question_words = faq["question"].lower().split()
        for word in question_words:
            if len(word) > 3 and word in query_lower:
                score += 1
        
        if score > best_score:
            best_score = score
            best_match = faq
    
    if best_score >= 2:
        return best_match, best_score
    
    return None, 0

# Test queries
test_queries = [
    "What does Zerodha do?",
    "What's your pricing?",
    "Do you have a free tier?",
    "Who is this for?",
    "How do I open an account?",
]

print("Testing FAQ Search:")
print("-" * 60)
for query in test_queries:
    match, score = find_relevant_faq(query, faq_content)
    if match:
        print(f"✅ '{query}'")
        print(f"   → Matched: {match['id']} (score: {score})")
    else:
        print(f"❌ '{query}' - No match found")
    print()

print("=" * 60)
print("Setup verification complete!")
print("=" * 60)
print()
print("Next steps:")
print("1. Run: start_day5.bat")
print("2. Open: http://localhost:3000")
print("3. Test the agent!")
