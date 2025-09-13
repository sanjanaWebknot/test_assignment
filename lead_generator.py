import requests
from bs4 import BeautifulSoup
import json
import csv
import re
from dotenv import load_dotenv
import os
from openai import AzureOpenAI
load_dotenv()



APOLLO_API_KEY = os.getenv("APOLLO_API_KEY") 

AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT") 
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT","gpt-4o-mini")  
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2024-12-01-preview") 


APOLLO_URL = "https://api.apollo.io/v1/mixed_companies/search"

def fetch_companies(keyword="manufacturing", size_range = "50-200", limit=5):
    
    headers = {
        "Cache-Control": "no-cache", 
        "Content-Type": "application/json",
        "X-Api-Key": APOLLO_API_KEY
    }
    payload = {
        "q_organization_keywords": keyword,
        "organization_num_employees_ranges": [size_range],
        "page": 1,
        "per_page": limit
    }

    
    try:
        response = requests.post(APOLLO_URL, headers=headers, json=payload)
        
        if response.status_code != 200:
            return []
            
        data = response.json()
        

        companies = []
        for org in data["organizations"]:
            companies.append({
                "name": org.get("name"),
                "website": org.get("website_url"),
                "employees": org.get("estimated_num_employees", "N/A")
            })
        return companies
        
    except Exception as e:
        return []


def scrape_website(url):
    try:
        if not url:
            return "No website found"
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.string.strip() if soup.title else "No title"
        desc_tag = soup.find("meta", attrs={"name": "description"})
        description = desc_tag["content"].strip() if desc_tag else "No description available"

        texts = soup.get_text(separator=" ", strip=True)
        texts = re.sub(r"\s+", " ", texts)
        snippet = texts[:300]

        return f"Title: {title}. Description: {description}. Snippet: {snippet}"
    except Exception as e:
        return f"Could not scrape website ({e})"

def generate_message(company_name, website, employees, insights):
    
    prompt = f"""
    You are a founder of a hardware computer store. Your goal is to draft meaningful outreach messages to clients based on their companys specific needs and context.
    Use the following information to draft a message:
    Company Name: {company_name}
    Website: {website}
    Employees: {employees}
    Insights: {insights}
    Keep your tone, friendly, warm, and professional.
    """
    try:
        client = AzureOpenAI(
            api_key=AZURE_OPENAI_API_KEY,
            api_version=AZURE_OPENAI_API_VERSION,
            azure_endpoint=AZURE_OPENAI_ENDPOINT
        )
        
        response = client.chat.completions.create(
            model=AZURE_OPENAI_DEPLOYMENT,  
            messages=[{"role": "user", "content": prompt}],
            max_tokens=200,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error generating message: {e}"

def run_pipeline():
    
    companies = fetch_companies(keyword="manufacturing", size_range="50-200", limit=5)
    

    results = []
    
    for i, company in enumerate(companies, 1):
        
        insights = scrape_website(company["website"])
        message = generate_message(company["name"], company["website"], company["employees"], insights)

        enriched = {
            "company": company["name"],
            "website": company["website"],
            "employees": company["employees"],
            "insights": insights,
            "message": message
        }
        results.append(enriched)

    with open("leads_output.json", "w") as f:
        json.dump(results, f, indent=2)

    with open("leads_output.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["company", "website", "employees", "insights", "message"])
        writer.writeheader()
        writer.writerows(results)



if __name__ == "__main__":
    run_pipeline()
