# API Data Integration Project (Python)

A Python application that integrates multiple APIs to collect and structure location-based business data.

## Example Output

<img src="assets/report.png" width="600">

## Overview

This project combines data from multiple APIs into a single workflow.

The application:
- retrieves country data (including capital)
- uses the capital as input for a second API
- fetches local business data based on category
- stores results in SQLite
- generates an HTML report

## Why this project

The goal was to explore how APIs can be connected in practice and how data can flow between systems.  
It focuses on building simple data pipelines and working with external data.

## Architecture

REST Countries API → capital → RapidAPI (business search) → SQLite → HTML report

## Project structure

- `main.py` — coordinates the workflow
- `api.py` — handles API requests
- `database.py` — manages storage
- `report.py` — generates HTML output

## Skills demonstrated

- API integration
- Data pipelines
- JSON parsing
- SQL / SQLite
- Basic data flow design
- Separation of concerns

## APIs used

- REST Countries API — country and capital  
- RapidAPI (Local Business Search) — business data  

## How it works

1. A country is provided as input  
2. Country data is fetched from REST Countries API  
3. The capital is extracted  
4. The capital is used to query RapidAPI  
5. Business data is retrieved  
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
- REST Countries has since retired the v3.1 API used here, so the program no longer runs as is. The screenshot shows output from March 2026.