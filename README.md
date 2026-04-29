# SaaS Customer Support System

## Overview

This project implements a multi-agent customer support system for a SaaS application. It uses Large Language Models (LLMs) and retrieval-augmented generation to provide accurate, context-aware responses to customer queries. The system consists of a supervisor agent that routes queries to specialized support agents based on the query category.

## Problem Statement

A SaaS company receives a large number of recurring customer support queries related to billing issues, technical problems, product information, and escalation requests. The current support process is slow and inconsistent because questions are either answered manually or handled by a single generic bot that cannot route queries effectively or provide grounded answers from structured support knowledge.

The objective is to build a multi-agent customer support chatbot using LangChain in which a supervisor agent first understands the user’s question and routes it to the correct specialist subagent, such as Billing, Technical Support, Product Support, or Escalation. After routing, the selected subagent must search the provided dataset and return the most relevant answer from the dataset instead of generating an unverified response from scratch.

The dataset contains support questions, their categories, priority levels, and approved answers, so it should act as the chatbot’s knowledge source for response generation. The chatbot should therefore be able to classify the query, retrieve the closest matching dataset entry within the correct category, and answer the user consistently using the stored support response.

The system should also support cases where no strong answer is found in the dataset, in which case the chatbot must trigger an escalation path instead of hallucinating an answer. This makes the solution more reliable, easier to evaluate, and closer to real-world support workflows where routing, retrieval, and safe fallback behavior are all important.

## Features

- **Intelligent Query Routing**: Automatically classifies and routes customer queries to the appropriate support category (Billing, Technical, Product, or Escalation).
- **Specialized Agents**: Dedicated agents for different support areas, each with access to relevant knowledge bases.
- **Retrieval-Based Responses**: Agents search a curated dataset of support queries and answers to provide accurate, consistent responses.
- **Scalable Architecture**: Built with LangChain for easy extension and integration.
- **Middleware Support**: Includes tool call limits and other middleware for robust operation.

## Tech Stack

- **Programming Language**: Python
- **Framework**: LangChain (for agent orchestration and LLM integration)
- **LLM Providers**: Groq (Llama 3.1-8B Instant) and Google Generative AI (Gemini 2.5 Flash Lite, commented out)
- **Data Processing**: Pandas
- **Environment Management**: python-dotenv
- **Dataset Format**: CSV (support_dataset_with_answers.csv)

## Workflow

1. **User Input**: Customer submits a query via command line input.
2. **Query Classification**: Supervisor agent analyzes the query and classifies it into one of four categories:
   - Billing Support (payments, invoices, refunds, subscriptions)
   - Technical Support (bugs, errors, login/system issues)
   - Product Support (features, usage, how-to guides)
   - Escalation Support (complaints, frustration, urgent issues, unclear queries)
3. **Routing**: The supervisor calls the appropriate specialized agent tool.
4. **Knowledge Retrieval**: The selected agent searches the support dataset for relevant entries using category-specific tools.
5. **Response Generation**: Agent synthesizes an answer based on the retrieved dataset entries.
6. **Output**: Final response is displayed to the user.

## Project Structure

```
.
├── main.py                 # Main entry point with supervisor agent
├── llm.py                  # LLM configuration (Groq/Gemini)
├── requirements.txt        # Python dependencies
├── support_dataset_with_answers.csv  # Support knowledge base
├── agents/
│   ├── billing_agent.py    # Billing support agent
│   ├── technical_agent.py  # Technical support agent
│   ├── product_agent.py    # Product support agent
│   └── escalation_agent.py # Escalation support agent
└── README.md              # This file
```

## Setup and Installation

### Prerequisites

- Python 3.8 or higher
- API keys for LLM providers (Groq and/or Google AI)

### Installation Steps

1. **Clone or navigate to the project directory**:
   ```bash
   cd /path/to/Saas_CustomerSupport
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the project root with your API keys:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   GOOGLE_API_KEY=your_google_api_key_here  # Optional, if using Gemini
   ```

5. **Prepare the dataset**:
   Ensure `support_dataset_with_answers.csv` is in the project root. The CSV should have columns: `query`, `answer`, `category`.

### Running the Application

1. **Activate the virtual environment** (if not already active):
   ```bash
   source venv/bin/activate
   ```

2. **Run the main script**:
   ```bash
   python main.py
   ```

3. **Enter your query** when prompted:
   ```
   Enter your query>> [Your customer support question here]
   ```

4. **View the response**: The system will process the query and display the appropriate support response.

## Dataset Format

The support dataset (`support_dataset_with_answers.csv`) should be a CSV file with the following structure:

| query | answer | category |
|-------|--------|----------|
| How do I reset my password? | To reset your password, click on 'Forgot Password' on the login page... | TECH |
| I want to cancel my subscription | For subscription cancellation, please contact billing support at... | BILLING |

Categories should be: TECH, BILLING, PRODUCT, ESCALATION.

## Configuration

- **LLM Model**: Currently set to use Groq's Llama 3.1-8B Instant. To switch to Google Gemini, uncomment the relevant line in `llm.py`.
- **Tool Limits**: Middleware is configured to limit tool calls (e.g., 5 threads, 3 runs for billing support).
- **Environment Variables**: API keys are loaded from `.env` file using python-dotenv.

## Extending the System

- **Adding New Agents**: Create a new agent file in the `agents/` directory following the pattern of existing agents.
- **Modifying Categories**: Update the supervisor prompt in `main.py` to include new categories.
- **Dataset Updates**: Add more entries to the CSV file to expand the knowledge base.
- **LLM Integration**: Add support for additional LLM providers by modifying `llm.py`.

## Troubleshooting

- **API Key Issues**: Ensure your `.env` file contains valid API keys for the configured LLM provider.
- **Dataset Errors**: Check that the CSV file exists and has the correct column names and data.
- **Import Errors**: Verify all dependencies are installed correctly.
- **No Response**: If the system doesn't respond, check the console for error messages and ensure the LLM service is accessible.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request
