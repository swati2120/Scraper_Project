# Property Data Scraper (Selenium + Python)

This project is a **web scraping script** built using **Python and Selenium** to collect real estate property data from a property listing website.  
It supports pagination, extracts individual property details, and saves the data into a CSV file.

---

## Features

- Uses **Selenium WebDriver (Chrome)**
- Automatically builds search URLs based on city and property type
- Handles pagination ("View More Results")
- Scrapes:
  - Project Name
  - Location
  - Price
  - Description
  - Property URL
- Saves scraped data to a CSV file using **Pandas**

---

## Project Structure

```
project/
│
├── scraper.py          # Main scraping script
├── config.py           # Configuration variables
├── segregatedData.csv  # Output file (generated)
├── README.md
```

---

## Prerequisites

- Python **3.8+**
- Google Chrome browser installed

---

## Virtual Environment Setup (Recommended)

### 1️. Create Virtual Environment

**Windows**
```bash
python -m venv venv
```

**Mac / Linux**
```bash
python3 -m venv venv
```

---

### 2️. Activate Virtual Environment

**Windows**
```bash
venv\Scripts\activate
```

**Mac / Linux**
```bash
source venv/bin/activate
```

---

## Install Required Packages

Make sure `pip` is available and updated:

```bash
python -m pip install --upgrade pip
```

Now install dependencies:

```bash
pip install selenium pandas webdriver-manager
```

---

## Configuration (`config.py`)

Create a `config.py` file and define the following variables:

```python
BASE_URL = "https://example.com"
CITY = "Mumbai"
PROPERTY_TYPE = "sale"   # sale / rent
WAIT_TIME = 3
OUTPUT_FILE = "segregatedData.csv"
```

Update values as needed.

---

## How to Run the Script

```bash
python scraper.py
```

The script will:
1. Open Chrome
2. Search properties based on city and property type
3. Handle pagination automatically
4. Scrape individual property details
5. Save results to a CSV file

---

## Output

- Data is saved as a CSV file:
```
segregatedData.csv
```

Example columns:
- `url`
- `project_name`
- `location`
- `price`
- `description`

---

## Notes

- Uses **explicit waits** for better stability
- Handles missing elements gracefully
- Uses `webdriver-manager` to automatically manage ChromeDriver

---



