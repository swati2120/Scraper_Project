from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from config import*
import pandas as pd
import time

# ------- DRIVER SETUP ---------------------- #
service = Service()
driver = webdriver.Chrome(service=service)
wait = WebDriverWait(driver,5)

driver.get(BASE_URL)

# -------------FILTER AND BUILD URL ------------ #

def build_search_url(city,property_type):
    city = city.lower()
    return f"{BASE_URL}/{city}-property/property-for-{property_type}.htm"


search_url = build_search_url(CITY, PROPERTY_TYPE)
driver.get(search_url)


# ------------------- PAGINATION ----------------------- #
def handle_pagination():
    all_property_urls = set()
    while True:
        wait.until(EC.presence_of_element_located((By.TAG_NAME,"li")))
        listings = driver.find_elements(By.XPATH,"//li")
        for li in listings:
            try:
                a_tag = li.find_element(By.TAG_NAME, 'a')
                href = a_tag.get_attribute("href")
                if href and '/property-detail/' in href:
                    all_property_urls.add(href)
            except:
                continue
        # try to go to next page
        try:
            next_btn = wait.until(
                EC.element_to_be_clickable(
                    # find the "view more results" button
                    (By.XPATH, "//a[contains(text(),'View More Results')]")
                )
            )

            # stop if next button is disabled
            if "disabled" in next_btn.get_attribute("class").lower():
                break
            # Automatically click "View More Results."
            driver.execute_script("arguments[0].click();", next_btn)
            time.sleep(WAIT_TIME)

        except:
            print("No more property-data available...")
            break

    return list(all_property_urls)
    
   

property_urls = handle_pagination() 
print(f"Total properties found: {len(property_urls)}")  
 
# ---------------SCRAPE EACH PROPERTY-------------------------------------#
all_data = []
for idx, url in enumerate(property_urls,start = 1):
    print(f"\nScraping {idx}/{len(property_urls)}")
    driver.get(url)
    time.sleep(WAIT_TIME)
    data = {"url":url}
    # Project name
    try:
        data["project_name"] = driver.find_element(By.CLASS_NAME,"dProjectName").text
    except:
        data["project_name"] = ""            
    
    # Location
    try:
        data['location'] = driver.find_element(By.CSS_SELECTOR,"div.dProjectUnitName a").text
    except:
        data["location"] =""

    # Price
    try:
        data['price'] = driver.find_element(By.CLASS_NAME,"price").text
    except:
        data["price"] =""       
        
    # Title / Description
    try:
        data['description'] = driver.find_element(By.TAG_NAME,"h1").text
    except:
        data["description"] =""     
    all_data.append(data)

# ---------------------- SAVE DATA ------------------------- #

df = pd.DataFrame(all_data)
df.to_csv(OUTPUT_FILE, index=False)
print(f"\nSaved {len(df)} properties to segregatedData.csv")

driver.quit()

