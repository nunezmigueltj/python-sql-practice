# AI-Powered Sales Analysis

## Overview

This project implements an AI-powered sales analysis workflow using Python and the Groq API.

It combines structured data processing with Large Language Model (LLM) capabilities to generate natural-language insights from sales data.

The application separates business logic from AI interaction, ensuring that calculations remain deterministic while the LLM focuses on interpreting results and generating analytical summaries.

## Architecture

The application follows a modular structure:

- **main.py:** Application entry point. Coordinates data processing and AI interaction.
- **sales_service.py:** Handles sales aggregation, revenue calculations, percentages, and average prices.
- **ai_service.py:** Manages communication with the Groq API and defines the instructions provided to the LLM.

### Data Processing Workflow

1. Sales records are provided as structured Python data.
2. Python groups sales by product.
3. Revenue, units sold, revenue distribution, and average selling prices are calculated.
4. Processed results are formatted into a structured context.
5. The context is sent to the Groq API.
6. The LLM generates a natural-language analysis based on the available information.

## Technical Implementation

- Python
- Groq API
- Large Language Models (LLMs)
- Python-dotenv
- Modular application architecture
- Environment variable management
- Exception handling

## Key Considerations

- Business calculations are performed in Python rather than delegated to the LLM.
- API credentials are stored in environment variables.
- AI instructions establish boundaries to reduce unsupported assumptions.
- The LLM distinguishes between data-supported observations and hypothetical recommendations.
- The application handles API errors without exposing credentials.

## Project Structure

```text
ai_integration/
├── .env
├── .gitignore
├── ai_service.py
├── sales_service.py
├── main.py
├── requirements.txt
└── README.md
```

## Setup

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_api_key
```

Run the application:

```bash
python main.py
```

## Current Scope

The current implementation uses sample sales data to demonstrate the integration between Python-based business logic and an external LLM API.

The architecture can be extended to work with database-driven sales information and additional analytical metrics.