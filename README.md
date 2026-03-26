# API Business Search

A Python-based application that combines multiple APIs to retrieve and structure location-based business data.

## Overview

This project demonstrates how data from multiple APIs can be combined into a single workflow.

The application:
- retrieves country data (including capital)
- uses the capital as input for a second API
- fetches local business data based on category
- stores results in SQLite
- generates an HTML report

## Why this project

This project demonstrates how to:
- combine multiple APIs (API mashup)
- build simple data pipelines between systems
- transform and reuse data across services
- structure and store external data

## Architecture

REST Countries API → capital → RapidAPI (business search) → SQLite → HTML report

## Project structure

- `main.py` — orchestrates the workflow
- `api.py` — handles API requests and response parsing
- `database.py` — manages data storage
- `report.py` — generates HTML output
- `.env.example` — example for API key setup

## Skills demonstrated

- API integration
- Data flow design
- JSON parsing and transformation
- Database interaction (SQLite)
- Separation of concerns
- Basic error handling

## APIs used

1. **REST Countries API**  
   Used to retrieve country name and capital.

2. **RapidAPI (Local Business Search)**  
   Used to retrieve businesses based on location and category.

## How it works

1. A country is provided as input  
2. Country data is fetched from REST Countries API  
3. The capital is extracted  
4. The capital is used to query RapidAPI  
5. Business data is retrieved and processed  
6. Data is stored in SQLite  
7. An HTML report is generated  

## Setup

Store your API key in a `.env` file:

```bash
RAPIDAPI_KEY=your_api_key_here
```

Or export it in the terminal:

```bash
export RAPIDAPI_KEY="your_api_key_here"
python3 main.py
```

## Example input

```python
country_name = "united kingdom"
category = "tech companies"
limit = 10
```

## Notes

- `.env` is not included for security reasons  
- Requires a RapidAPI key  
- This project focuses on API integration and data flow