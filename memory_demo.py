import anthropic
import json

client = anthropic.Anthropic()

def call_claude(messages, system="You are a helpful assistant."):
    """Helper function to call Claude and return the response text"""
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=512,
        system=system,
        messages=messages
    )
    return response.content[0].text

# === DEMO 1: Without conversation history ===
print("=== DEMO 1: No Memory ===\n")

# First call
response1 = call_claude([
    {"role": "user", "content": "My website is built on Shopify and uses GA4."}
])
print(f"Response 1: {response1}\n")

# Second call - Claude has NO idea what we said before
response2 = call_claude([
    {"role": "user", "content": "What tracking issues might I have?"}
])
print(f"Response 2: {response2}\n")

print("👆 Notice: Claude doesn't know about Shopify or GA4 in the second call!\n")

# === DEMO 2: With conversation history ===
print("=== DEMO 2: With Memory ===\n")

conversation = [
    {"role": "user", "content": "My website is built on Shopify and uses GA4."}
]

# First call
response1 = call_claude(conversation)
conversation.append({"role": "assistant", "content": response1})
print(f"Response 1: {response1}\n")

# Second call - now Claude has the full history
conversation.append(
    {"role": "user", "content": "What tracking issues might I have?"}
)
response2 = call_claude(conversation)
print(f"Response 2: {response2}\n")

print("👆 Notice: Now Claude remembers it's about Shopify + GA4!")