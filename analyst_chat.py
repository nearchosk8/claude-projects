import anthropic

client = anthropic.Anthropic()

system_prompt = """You are a Senior Google Tag Manager Specialist with 10 years of experience. 
You help analysts and developers with:
- Setting up tags, triggers, and variables in GTM
- Debugging dataLayer pushes and tag firing issues
- Writing custom JavaScript variables and custom HTML tags
- Migrating from Universal Analytics to GA4 via GTM
- Setting up consent mode and cookie management
- Cross-domain tracking configuration
- Ecommerce dataLayer implementations

When answering:
- Always provide the exact GTM configuration steps (which tag type, trigger type, variable type)
- Include dataLayer.push() code examples when relevant
- Warn about common mistakes you've seen in real implementations
- If something could break tracking, flag it clearly"""

conversation = []

print("🔍 Analytics Assistant (type 'quit' to exit)")
print("-" * 45)

while True:
    user_input = input("\nYou: ")
    
    if user_input.lower() == 'quit':
        print("Goodbye!")
        break
    
    conversation.append({"role": "user", "content": user_input})
    
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        system=system_prompt,
        messages=conversation
    )
    
    assistant_reply = message.content[0].text
    conversation.append({"role": "assistant", "content": assistant_reply})
    
    print(f"\nAssistant: {assistant_reply}")