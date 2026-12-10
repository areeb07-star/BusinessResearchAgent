import os
import json
import time
import groq
from groq import Groq
from ddgs import DDGS
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def search_web(query: str):
    print(f"🔍 [Tool Called]: Searching web for '{query}'...")
    try:
        results = DDGS().text(query, max_results=3)
        return json.dumps([{"title": r['title'], "href": r['href'], "body": r['body']} for r in results])
    except Exception as e:
        return f"Search failed: {e}"

def scrape_website(url: str):
    print(f"🌐 [Tool Called]: Scraping {url}...")
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        response = requests.get(url, headers=headers, timeout=5)
        soup = BeautifulSoup(response.text, 'html.parser')
        text = ' '.join(soup.stripped_strings)
        return text[:3000]
    except Exception as e:
        return f"Scrape failed: {e}"

tools = [
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search the web for information about a company.",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string", "description": "The search query"}},
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "scrape_website",
            "description": "Read the contents of a specific website URL.",
            "parameters": {
                "type": "object",
                "properties": {"url": {"type": "string", "description": "The URL to scrape"}},
                "required": ["url"]
            }
        }
    }
]

def call_llm_with_retry(messages, tools, max_retries=3):
    temperature = 1.0
    for attempt in range(max_retries):
        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",  # Or switch to "llama-3.3-70b-versatile"
                messages=messages,
                tools=tools,
                tool_choice="auto",
                temperature=temperature
            )
            return response
        except Exception as e:
            if hasattr(e, 'status_code') and e.status_code == 400:
                if attempt < max_retries - 1:
                    temperature = max(temperature - 0.2, 0.2)
                    print(f"⚠️ Tool call failed. Retrying with lower temperature ({temperature:.1f})...")
                    time.sleep(1)
                    continue
            raise e
    raise Exception("Failed to generate valid tool calls after retries")

def run_agent(company_name):
    print(f"\n🚀 Starting Research Agent for: {company_name}\n")
    
    messages = [
        {"role": "system", "content": "You are a strict Business Research Agent. Use the provided tools to research the company. Your final output MUST be a 1-page brief with: 1. What they sell, 2. Target customers, 3. Online presence, 4. Three growth ideas. YOU MUST cite your sources using [Source: URL]. If you cannot find a piece of information, you MUST explicitly flag it as 'UNVERIFIED'."},
        {"role": "user", "content": f"Research this company: {company_name}"}
    ]

    for iteration in range(8):
        print(f"🧠 [Agent Thinking - Turn {iteration + 1}]...")
        
        try:
            response = call_llm_with_retry(messages, tools)
            response_message = response.choices[0].message
            messages.append(response_message)

            if response_message.tool_calls:
                for tool_call in response_message.tool_calls:
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)
                    
                    if function_name == "search_web":
                        function_response = search_web(query=function_args.get("query"))
                    elif function_name == "scrape_website":
                        function_response = scrape_website(url=function_args.get("url"))
                    else:
                        function_response = "Unknown tool."

                    messages.append({
                        "tool_call_id": tool_call.id,
                        "role": "tool",
                        "name": function_name,
                        "content": function_response,
                    })
            else:
                print("\n✅ --- FINAL BRIEF --- ✅\n")
                print(response_message.content)
                return
                
        except Exception as e:
            print(f"\n❌ Critical Error: {e}")
            return

        # If it hits the limit without writing the brief, force it to write it
    print("\n⚠️ Agent reached tool limit. Forcing final brief...")
    
    # Create a new, minimal message history for the final text-only request
    final_messages = [
        {"role": "system", "content": "You are a strict Business Research Agent. Write the final 1-page brief."},
        {"role": "user", "content": f"Based on all the research gathered above for {company_name}, write the final 1-page brief with: 1. What they sell, 2. Target customers, 3. Online presence, 4. Three growth ideas. YOU MUST cite your sources using [Source: URL]. If you could not find a piece of information, flag it as 'UNVERIFIED'."}
    ]
    
    try:
        # Crucially, we do NOT pass 'tools' or 'tool_choice' here.
        # The model has no tools to call, so it must generate text.
        final_response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=final_messages,
            temperature=0.2
        )
        print("\n✅ --- FINAL BRIEF --- ✅\n")
        print(final_response.choices[0].message.content)
    except Exception as e:
        print(f"\n❌ Failed to generate final brief: {e}")

if __name__ == "__main__":
    company = input("Enter a company name to research (e.g., Tesla, Nike, Stripe): ")
    if company.strip():
        run_agent(company)
    else:
        print("Please enter a valid company name.")