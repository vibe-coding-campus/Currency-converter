# Currency Converter

## Overview
A Python-based currency converter application that provides real-time exchange rates for converting USD to 10 different currencies. The application features a simple menu-driven console interface with input validation.

## Purpose
This tool helps users quickly convert US Dollar amounts to multiple international currencies using up-to-date exchange rates from a free API.

## Current State
- Menu-driven interface for user interaction
- Real-time exchange rate fetching from exchangerate-api.com
- Converts USD to 10 currencies: EUR, GBP, JPY, CAD, AUD, CHF, CNY, INR, MXN, BRL
- Input validation for positive number amounts
- Clean formatted output with 2 decimal places

## Recent Changes
- 2025-11-02: Initial project creation
  - Created main.py with menu interface and conversion logic
  - Implemented data validation for USD input
  - Added real-time exchange rate API integration
  - Set up Python 3.11 environment

## Project Architecture
- **main.py**: Main application file containing:
  - Menu-driven interface loop
  - Exchange rate fetching via API
  - Input validation
  - Currency conversion logic
  - Formatted output display

## Dependencies
- Python 3.11
- requests library (for API calls)

## How to Run
```bash
python main.py
```

## Features
1. **Menu Interface**: Simple 2-option menu (Convert or Exit)
2. **Data Validation**: Ensures USD amounts are positive numbers
3. **Real-time Rates**: Fetches current exchange rates from API
4. **10 Currencies**: EUR, GBP, JPY, CAD, AUD, CHF, CNY, INR, MXN, BRL
5. **Error Handling**: Graceful handling of network errors and invalid input
