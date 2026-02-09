import anthropic
import json

client = anthropic.Anthropic()

website_description = """
We have an e-commerce website selling electronics. 
Current tracking setup:
- GA4 pageview tag fires on all pages via GTM
- We track 'add_to_cart' but without product price or category
- No 'view_item' event implemented  
- Purchase event exists but doesn't include transaction_id
- No scroll tracking or engagement events
- Cross-domain tracking not configured (we have a separate checkout domain)
"""

message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=2048,
    messages=[
        {
            "role": "user",
            "content": f"""Analyze this tracking implementation and return your findings as a JSON array.

IMPLEMENTATION TO AUDIT:
{website_description}

Return ONLY valid JSON in this exact format, no other text:
{{
    "audit_results": [
        {{
            "issue": "short description of the issue",
            "severity": "high" | "medium" | "low",
            "category": "ecommerce" | "engagement" | "configuration" | "data_quality",
            "current_state": "what's happening now",
            "recommended_fix": "specific fix steps",
            "business_impact": "why this matters"
        }}
    ],
    "overall_score": 0-100,
    "summary": "one sentence summary"
}}"""
        }
    ]
)

# Parse the JSON response
response_text = message.content[0].text
# Clean up: remove markdown code blocks if present
cleaned = response_text.strip()
if cleaned.startswith("```"):
    lines = cleaned.split("\n")
    cleaned = "\n".join(lines[1:-1])

audit = json.loads(cleaned)

# Now we can USE the data programmatically
print(f"\n📊 TRACKING AUDIT REPORT")
print(f"{'=' * 50}")
print(f"Overall Score: {audit['overall_score']}/100")
print(f"Summary: {audit['summary']}\n")

for i, issue in enumerate(audit['audit_results'], 1):
    severity_icon = {"high": "🔴", "medium": "🟡", "low": "🟢"}
    icon = severity_icon.get(issue['severity'], "⚪")
    
    print(f"{icon} Issue #{i}: {issue['issue']}")
    print(f"   Severity: {issue['severity'].upper()}")
    print(f"   Category: {issue['category']}")
    print(f"   Current:  {issue['current_state']}")
    print(f"   Fix:      {issue['recommended_fix']}")
    print(f"   Impact:   {issue['business_impact']}")
    print()