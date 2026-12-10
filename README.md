# Business Research Agent | Autonomous AI-Powered Company Research

**Business Research Agent** is an autonomous AI-powered research system that accepts a company name as input, performs live web searches, gathers relevant information, and generates a structured one-page business brief with source references.

The agent uses Large Language Model (LLM) reasoning and tool calling to collect and analyze information from multiple web sources while following strict citation and verification guidelines.

Developed as part of the **Nexlevr Agentic AI Developer Internship – Intermediate Track (Quest 1)**.

---

## Project Overview

Researching a company requires collecting information from multiple sources, understanding its products and customers, evaluating its online presence, and identifying potential growth opportunities.

The Business Research Agent automates this process through an AI-driven research workflow.

Given a company name, the agent independently decides when to search the web, which pages to inspect, and how to organize the collected information into a concise business report.

The generated brief covers:

1. **Products and Services:** What the company offers.
2. **Target Customers:** Who uses or purchases its products and services.
3. **Online Presence:** The company's website and other relevant digital platforms.
4. **Growth Opportunities:** Three potential strategies for business growth.

### Research Integrity and Guardrails

A key requirement of this project is ensuring that the generated report is supported by verifiable information.

The agent follows these rules:

- Every factual claim must include a relevant source URL.
- Information that cannot be verified must be explicitly marked as `UNVERIFIED`.
- The agent must not present unsupported assumptions as established facts.
- Source references must be included in the final business brief.

## Key Features

- **Live Web Search:** Uses DuckDuckGo Search to discover relevant and up-to-date company information.
- **Automated Web Scraping:** Extracts readable website content using `Requests` and `BeautifulSoup`.
- **LLM-Based Tool Calling:** Allows the language model to decide which research tools to invoke based on the information required.
- **Autonomous Research Workflow:** Performs multiple search and scraping operations before generating the final report.
- **Citation-Based Reporting:** Includes source URLs to support factual statements.
- **Verification Guardrails:** Explicitly identifies unavailable or unverified information using the `UNVERIFIED` label.
- **Error Handling and Retry Logic:** Implements a custom retry mechanism to handle certain API and tool-calling errors.
- **Command-Line Interface:** Accepts company names through the terminal and displays the generated business brief.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Groq API | LLM inference and tool-calling integration |
| OpenAI Python SDK / Groq SDK | API communication, depending on the implementation |
| GPT-OSS 120B / Llama 3.3 70B | Language model options |
| DuckDuckGo Search (`ddgs`) | Live web search |
| Requests | Fetching website content |
| BeautifulSoup4 | HTML parsing and text extraction |
| Python-dotenv | Environment variable management |

## System Architecture and Agent Workflow

The agent follows an iterative tool-use workflow in which the LLM determines the next action based on the information collected so far.

### 1. User Input

The application prompts the user to enter a company name.

Example:

```text
Enter a company name to research:
Tesla
```

### 2. Tool Definition

Two tools are made available to the language model:

**Tool 1: `search_web(query)`**

- Searches the internet using DuckDuckGo.
- Retrieves the top three relevant search results.
- Returns titles, URLs, and descriptions.

**Tool 2: `scrape_website(url)`**

- Fetches the content of a selected webpage.
- Parses the HTML using BeautifulSoup.
- Extracts readable text for further analysis.

### 3. LLM Decision-Making

The language model analyzes the available information and determines which tool should be called next.

For example, it may search for:

- Company overview.
- Products and services.
- Target customers.
- Official website and online presence.
- Business developments and growth opportunities.

### 4. Tool Execution

When the LLM requests a tool call, the Python application executes the corresponding function.

The collected results are returned to the language model as additional context.

### 5. Iterative Research Loop

The process continues as the agent evaluates the information and decides whether additional searches or website scraping operations are necessary.

The implementation allows up to eight tool-interaction turns before moving to final report generation.

### 6. Final Business Brief

After gathering sufficient information, the LLM generates a structured one-page business brief.

The final output includes:

- Company overview.
- Products and services.
- Target customer segments.
- Online presence.
- Three potential growth strategies.
- Supporting source URLs.
- `UNVERIFIED` labels wherever information could not be confirmed.

## Installation and Setup

Follow the steps below to run the project locally.

### Prerequisites

- Python 3.9 or later.
- Git.
- Groq API key.
- Active internet connection.

### 1. Clone the Repository

```bash
git clone https://github.com/areeb07-star/BusinessResearchAgent.git
```

Navigate into the project directory:

```bash
cd BusinessResearchAgent
```

### 2. Install Dependencies

Install the required packages:

```bash
pip install -r requirements.txt
```

Alternatively, install them directly:

```bash
pip install groq ddgs requests beautifulsoup4 python-dotenv
```

### 3. Configure Environment Variables

Create a `.env` file in the root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

You can generate an API key through the [Groq Console](https://console.groq.com/).

**Security Note:** Never expose your API key or upload your `.env` file to a public GitHub repository.

Make sure your `.gitignore` includes:

```gitignore
.env
__pycache__/
*.pyc
```

### 4. Run the Application

Execute the main script:

```bash
python main.py
```

### 5. Enter a Company Name

When prompted, enter the company you want to research.

```text
Enter a company name to research (e.g., Tesla, Nike, Stripe): Tesla
```

The agent will begin searching the web, gathering relevant information, and preparing the final business brief.

## Sample Execution

The following demonstrates the expected terminal interaction:

```text
====================================================
          BUSINESS RESEARCH AGENT
====================================================

Starting research for: Tesla

[TOOL CALL] Searching the web for company information...

[AGENT] Analyzing search results...

[TOOL CALL] Searching for company products and services...

[TOOL CALL] Scraping selected website content...

[AGENT] Evaluating collected information...

[AGENT] Preparing the final business brief...

====================================================
                FINAL BUSINESS BRIEF
====================================================

Tesla, Inc. – Business Research Report

1. PRODUCTS AND SERVICES

- Electric Vehicles: Tesla's electric vehicle lineup.
- Energy Solutions: Energy generation and storage products.

Sources:
https://www.tesla.com/

2. TARGET CUSTOMERS

- Individual vehicle buyers.
- Businesses and organizations.
- Energy storage customers.

Sources:
Relevant verified source URLs.

3. ONLINE PRESENCE

- Official Website: https://www.tesla.com/
- Other digital channels: Verified links where available.

4. GROWTH OPPORTUNITIES

- Explore additional market opportunities.
- Expand energy storage solutions.
- Strengthen customer engagement.

====================================================
              RESEARCH COMPLETED
====================================================
```

*Note: This is an illustrative execution format, not a verified research report. Actual findings, citations, and output depend on the company entered and the information retrieved during execution.*

## Project Structure

```text
BusinessResearchAgent/
│
├── main.py
│   └── Main application, agent logic, and tool definitions
│
├── requirements.txt
│   └── Required Python dependencies
│
├── .env
│   └── Environment variables and API credentials
│
├── .gitignore
│   └── Files excluded from version control
│
└── README.md
    └── Project documentation
```

## Technical Challenges and Solutions

### 1. LLM Tool-Calling Errors

**Challenge:** During development, the GPT-OSS 120B model occasionally returned malformed tool-call arguments, resulting in API errors.

**Solution:** Implemented custom exception handling and retry logic to handle certain failed requests. The retry mechanism adjusts the generation temperature and attempts the request again.

### 2. Context Window Limitations

**Challenge:** Extracting entire webpages can produce excessive text, increasing token consumption and potentially exceeding the model's context limits.

**Solution:** Restricted the scraper to return only the first 3,000 characters of extracted webpage text, keeping the research context manageable.

### 3. Preventing Unsupported Information

**Challenge:** Language models can generate plausible-sounding information even when sufficient evidence is unavailable.

**Solution:** Designed strict system instructions requiring source URLs for factual claims and the explicit `UNVERIFIED` label for information that could not be confirmed.

### 4. Managing Autonomous Tool Execution

**Challenge:** The agent needs to determine when additional information is required and when enough research has been collected.

**Solution:** Implemented an iterative tool-calling loop with a maximum of eight interaction turns, followed by final report generation.

## Key Learning Outcomes

This project provided practical experience with:

- Building AI agents using Large Language Models.
- Understanding function calling and tool execution.
- Integrating live web search into AI applications.
- Extracting and processing webpage content.
- Designing multi-step autonomous workflows.
- Implementing error handling and retry mechanisms.
- Managing LLM context and token limitations.
- Applying prompt engineering and verification guardrails.
- Generating structured, source-supported business reports.

## Future Enhancements

Potential improvements include:

- **PDF Report Generation:** Export business briefs as downloadable PDF reports.
- **Interactive Web Interface:** Build a research dashboard using Flask or Streamlit.
- **Multi-Source Verification:** Cross-check important claims across multiple independent sources.
- **Company Comparison:** Research and compare multiple companies in the same industry.
- **Research History:** Save previous reports for future reference.
- **Advanced Source Evaluation:** Assess source relevance and reliability before using information in the final report.


---

*Business Research Agent – Transforming web information into structured business intelligence through autonomous AI research.*
