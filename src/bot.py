#!/usr/bin/env python3
import random
import sys, time
import logging
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)


#db_string = os.getenv('DB_CONNECTION_STRING')
#engine = create_engine(db_string)

def scrape_headless():
    logger.info("Starting headless Selenium scrape...")
    
    # Check if we should use remote or local Selenium
    use_remote = True
    remote_url = os.getenv('SELENIUM_REMOTE_URL', 'http://selenium-chrome:4444/wd/hub')
    
    chrome_options = Options()
    
    # Headless configuration optimized for servers
    chrome_options.add_argument('--headless=new')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--window-size=1920,1080')
    chrome_options.add_argument('--disable-extensions')
    chrome_options.add_argument('--disable-images')  # Faster loading
    chrome_options.add_argument('--blink-settings=imagesEnabled=false')
    
    try:
        if use_remote:
            logger.info(f"Using remote Selenium: {remote_url}")
            driver = webdriver.Remote(
                command_executor=remote_url,
                options=chrome_options
            )
        else:
            logger.info("Using local Chrome driver")
            driver = webdriver.Chrome(options=chrome_options)
        
        # Your scraping logic here
        driver.get("https://en.wikipedia.org/wiki/Superman_(2025_film)")
        
        wait = WebDriverWait(driver, 15)
        wait.until(EC.presence_of_element_located((By.ID, "firstHeading")))
        
        #title = driver.find_element(By.ID, "firstHeading")
        infobox = driver.find_element(By.TAG_NAME, "table")
        # Get all rows
        rows = infobox.find_elements(By.TAG_NAME, "tr")
        print("=== TABLE DATA ===")
        for i, row in enumerate(rows):
            print(f"\n--- Row {i} ---")
            
            # Try to get table headers and data cells
            try:
                headers = row.find_elements(By.TAG_NAME, "th")
                cells = row.find_elements(By.TAG_NAME, "td")
                
                if headers:
                    for header in headers:
                        print(f"Header: {header.text}")
                
                if cells:
                    for cell in cells:
                        print(f"Data: {cell.text}")
                        
            except Exception as e:
                print(f"Could not parse row: {e}")
        
        #print(f"Successfully scraped: {title.text}")
        
       
        
    except Exception as e:
        logger.error(f"Error: {e}")
        return 1
    finally:
        pass
        #driver.quit()
    
    return 0


if __name__ == "__main__":
    sys.exit(scrape_headless())
    
    