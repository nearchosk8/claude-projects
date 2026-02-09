# Claude API Learning Projects

A collection of projects built with the Anthropic Claude API, focused on applying AI to digital analytics and web measurement workflows.

## About

I'm a Technical Web Analyst based in Amsterdam, exploring how LLMs can enhance analytics workflows — from tracking audits to measurement plan generation. These projects combine my experience in digital analytics (GA4, GTM, Adobe Analytics) with AI implementation skills.

## Projects

### 1. Analytics Chat Assistant
A conversational tool powered by Claude API with customizable system prompts for different analytics specializations:
- **Digital Analytics Consultant** — measurement planning and tracking strategy
- **GTM Specialist** — tag configuration, dataLayer debugging, consent mode

**Key concepts used:** Messages API, system prompts, multi-turn conversation

## Tech Stack
- Python 3.14
- Anthropic Python SDK
- Claude Sonnet

## Getting Started
```bash
# Clone the repo
git clone https://github.com/nearchosk8/claude-projects.git
cd claude-projects

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install anthropic

# Set your API key
export ANTHROPIC_API_KEY="your-key-here"

# Run the analytics assistant
python analyst_chat.py
```

## Roadmap
- [ ] Analytics Audit Assistant — automated tracking implementation review
- [ ] Measurement Plan Generator — business requirements to technical specs
- [ ] Data Quality Monitor — AI-powered anomaly detection

## Author
**Nearchos Katsanikakis** — Digital Analyst | AI Implementation Learner

Built as part of my journey learning AI implementation with the Anthropic Claude API.
