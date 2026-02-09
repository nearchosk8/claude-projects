import anthropic

client = anthropic.Anthropic()  # Automatically reads your ANTHROPIC_API_KEY

message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": "I have a website with a homepage, product pages, and a checkout flow. Suggest 5 key GA4 events I should track, with recommended parameters for each. Format as a simple table."
        }
    ]
)

print(message.content[0].text)