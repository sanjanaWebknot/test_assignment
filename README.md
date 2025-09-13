# Lead Generator 🚀

An automated lead generation tool that finds manufacturing companies, scrapes their website information, and generates personalized cold outreach messages using Azure OpenAI.

## Features ✨

- **Company Discovery**: Fetches companies from Apollo.io API based on industry and size filters
- **Website Intelligence**: Automatically scrapes company websites for insights
- **AI-Powered Messaging**: Generates personalized outreach emails using Azure OpenAI
- **Dual Output**: Saves results in both CSV and JSON formats
- **Customizable Targeting**: Easy to modify search criteria and message tone

## How It Works 🔄

1. **Fetch Companies** → Apollo.io API searches for manufacturing companies (50-200 employees)
2. **Scrape Websites** → Extracts company information from their websites
3. **Generate Messages** → Azure OpenAI creates personalized outreach emails
4. **Export Results** → Saves lead data to `leads_output.csv` and `leads_output.json`

## Quick Start 🏃‍♂️

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Environment Variables

Create a `.env` file in the project root:

```env
# Apollo.io API Key (get from https://app.apollo.io/settings/integrations)
APOLLO_API_KEY=your_apollo_api_key_here

# Azure OpenAI Configuration
AZURE_OPENAI_API_KEY=your_azure_openai_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=gpt-4o-mini
AZURE_OPENAI_API_VERSION=2024-12-01-preview
```

### 3. Run the Lead Generator

```bash
python lead_generator.py
```

## Configuration ⚙️

### Search Parameters

Modify these parameters in `run_pipeline()`:

```python
companies = fetch_companies(
    keyword="manufacturing",    # Industry keyword
    size_range="50-200",       # Employee count range
    limit=5                    # Number of companies to fetch
)
```

### Message Customization

Update the prompt in `generate_message()` to change your positioning:

```python
prompt = f"""
You are a founder of a hardware computer store. Your goal is to draft meaningful outreach messages to clients based on their companys specific needs and context.
# Modify this section to change your value proposition
"""
```

## Output Format 📊

### CSV Structure

```
company,website,employees,insights,message
Google,http://www.google.com,N/A,"Title: Google. Description: ...",Subject: Partnership Opportunity...
```

### JSON Structure

```json
[
  {
    "company": "Google",
    "website": "http://www.google.com",
    "employees": "N/A",
    "insights": "Title: Google. Description: ...",
    "message": "Subject: Partnership Opportunity..."
  }
]
```

## API Requirements 🔑

### Apollo.io API

- Sign up at [Apollo.io](https://app.apollo.io)
- Go to Settings → Integrations to get your API key
- Used for company discovery and contact information

### Azure OpenAI

- Create an Azure OpenAI resource in Azure Portal
- Deploy a model (recommended: gpt-4o-mini)
- Get your API key, endpoint, and deployment name
- Used for generating personalized outreach messages

## Dependencies 📦

```
requests==2.31.0
beautifulsoup4==4.12.2
openai==1.3.0
python-dotenv==1.0.0
```

## Troubleshooting 🔧

### Common Issues

**"NoneType object is not iterable"**

- Check your Apollo.io API key in `.env`
- Verify API key has proper permissions

**"401 Access denied" (Azure OpenAI)**

- Verify your Azure OpenAI endpoint URL
- Check that your API key is correct
- Ensure your deployment name matches exactly

**Empty CSV file**

- Check both API keys are set correctly
- Verify your `.env` file is in the project root
- Run the script and check console output for errors

### Debug Mode

Add print statements to see what's happening:

```python
print(f"Apollo API Key: {APOLLO_API_KEY[:10]}..." if APOLLO_API_KEY else "None")
print(f"Azure Endpoint: {AZURE_OPENAI_ENDPOINT}")
```

## Customization Ideas 💡

### Different Industries

```python
# Technology companies
companies = fetch_companies(keyword="technology", size_range="100-500", limit=10)

# Healthcare companies
companies = fetch_companies(keyword="healthcare", size_range="50-200", limit=5)
```

### Different Company Sizes

```python
# Startups
companies = fetch_companies(keyword="software", size_range="1-50", limit=20)

# Enterprise
companies = fetch_companies(keyword="manufacturing", size_range="1000+", limit=5)
```

### Custom Message Styles

```python
# Modify the prompt for different tones:
# - Technical/Engineering focused
# - Sales/Partnership focused
# - Consulting/Advisory focused
```

## Project Structure 📁

```
lead_generator/
├── lead_generator.py      # Main application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .env                  # Environment variables (create this)
├── leads_output.csv      # Generated leads (CSV format)
├── leads_output.json     # Generated leads (JSON format)
└── venv/                # Virtual environment (optional)
```

## Contributing 🤝

Feel free to submit issues and enhancement requests!

## License 📄

This project is open source and available under the [MIT License](LICENSE).

---

**Happy Lead Generating!** 🎯
