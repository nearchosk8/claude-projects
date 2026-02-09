import anthropic
import json

client = anthropic.Anthropic()

# === These simulate real data sources ===
# In a real tool, these would call GA4 API, BigQuery, GTM API, etc.

def get_ga4_events(property_id):
    """Simulates fetching GA4 events from a property"""
    fake_data = {
        "GA4-12345": {
            "events": ["page_view", "scroll", "click", "add_to_cart", "purchase"],
            "custom_events": ["newsletter_signup"],
            "ecommerce_events_missing": ["view_item", "begin_checkout", "add_payment_info"],
            "last_data": "2025-02-10"
        },
        "GA4-99999": {
            "events": ["page_view"],
            "custom_events": [],
            "ecommerce_events_missing": ["view_item", "add_to_cart", "begin_checkout", "purchase"],
            "last_data": "2025-01-15"
        }
    }
    return fake_data.get(property_id, {"error": f"Property {property_id} not found"})

def check_gtm_tags(container_id):
    """Simulates checking GTM container for issues"""
    fake_data = {
        "GTM-ABC123": {
            "total_tags": 24,
            "paused_tags": 3,
            "tags_without_triggers": 2,
            "duplicate_ga4_config": True,
            "consent_mode_configured": False,
            "custom_html_tags": 7,
            "last_published": "2025-01-28"
        }
    }
    return fake_data.get(container_id, {"error": f"Container {container_id} not found"})

def get_page_speed(url):
    """Simulates checking if tracking is slowing down the site"""
    return {
        "url": url,
        "total_tags_loaded": 18,
        "tags_blocking_render": 3,
        "estimated_delay_ms": 420,
        "heaviest_tags": ["Facebook Pixel", "HotJar", "Custom HTML - Legacy"]
    }

# === Define the tools for Claude ===
tools = [
    {
        "name": "get_ga4_events",
        "description": "Fetches the list of GA4 events currently being tracked for a given property. Use this to audit what events exist and what's missing.",
        "input_schema": {
            "type": "object",
            "properties": {
                "property_id": {
                    "type": "string",
                    "description": "The GA4 property ID (e.g., 'GA4-12345')"
                }
            },
            "required": ["property_id"]
        }
    },
    {
        "name": "check_gtm_tags",
        "description": "Checks a GTM container for common issues like duplicate tags, missing consent mode, tags without triggers, etc.",
        "input_schema": {
            "type": "object",
            "properties": {
                "container_id": {
                    "type": "string",
                    "description": "The GTM container ID (e.g., 'GTM-ABC123')"
                }
            },
            "required": ["container_id"]
        }
    },
    {
        "name": "get_page_speed",
        "description": "Checks how tracking tags are affecting page load speed for a given URL.",
        "input_schema": {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "The website URL to check"
                }
            },
            "required": ["url"]
        }
    }
]

# === The conversation ===
print("🔧 Analytics Audit Agent")
print("=" * 50)

messages = [
    {
        "role": "user",
        "content": """Please audit this setup:
        - GA4 Property: GA4-12345
        - GTM Container: GTM-ABC123  
        - Website: https://example-shop.com
        
        Check everything you can and give me a comprehensive audit report."""
    }
]

system = """You are an expert Digital Analytics Auditor. 
You have access to tools that let you check GA4 properties, GTM containers, and page speed.
Always use ALL available tools to gather data before making your assessment.
Be specific and actionable in your recommendations."""

# === Tool use loop ===
# Claude might need to call multiple tools before giving a final answer

while True:
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2048,
        system=system,
        tools=tools,
        messages=messages
    )
    
    # Check if Claude wants to use tools
    if response.stop_reason == "tool_use":
        # Process each tool call
        tool_results = []
        
        for block in response.content:
            if block.type == "tool_use":
                tool_name = block.name
                tool_input = block.input
                
                print(f"\n🔍 Claude is calling: {tool_name}({json.dumps(tool_input)})")
                
                # Execute the right function
                if tool_name == "get_ga4_events":
                    result = get_ga4_events(tool_input["property_id"])
                elif tool_name == "check_gtm_tags":
                    result = check_gtm_tags(tool_input["container_id"])
                elif tool_name == "get_page_speed":
                    result = get_page_speed(tool_input["url"])
                else:
                    result = {"error": f"Unknown tool: {tool_name}"}
                
                print(f"   ✅ Result: {json.dumps(result, indent=2)}")
                
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": json.dumps(result)
                })
        
        # Add Claude's response and tool results to conversation
        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_results})
        
    else:
        # Claude is done - print final response
        print("\n" + "=" * 50)
        print("📊 AUDIT REPORT")
        print("=" * 50)
        for block in response.content:
            if hasattr(block, 'text'):
                print(block.text)
        break