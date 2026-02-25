from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from concurrent.futures import ThreadPoolExecutor, as_completed
from selenium.webdriver.common.by import By
import time

pairs = [
    ('usd', 'pkr'),  
    ('usd', 'jpy'), ]
def scrape(pair):
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")

    driver = webdriver.Chrome(options=options)
    try:
        url = f"https://www.remitly.com/us/en/currency-converter/{pair[0]}-to-{pair[1]}-rate"
        driver.get(url)
        time.sleep(5)  # Let the JS load

        # Find exchange rate
        rate_elem = driver.find_element(By.XPATH, "/html/body/div[4]/div/div[1]/div/div[2]/div/div[3]/div/div/div[2]")
        rate_text = rate_elem.text.strip().split("=")[1].strip().split(" ")[0]  # "1 USD = 280.50 PKR" → 280.50
        rate = float(rate_text)

        # Find fee
        fee_elem = driver.find_element(By.XPATH, '//*[@id="send-recv-calc-container"]/div[4]/div[1]/div[2]')
        fee_text = fee_elem.text.strip().replace(f" {pair[0].upper()}", "")
        fee = float(fee_text)

        return {
            "provider": "Remitly",
            "from_currency": f"{pair[0].upper()}",
            "to_currency": f"{pair[1].upper()}",
            "rate": rate,
            "fee": fee,
            "timestamp": datetime.now().isoformat()
        }
    except:
        pass


    finally:
        driver.quit()

def threading():
    data = []
    with ThreadPoolExecutor(max_workers=len(pairs)) as executor:
        results = [executor.submit(scrape, pair) for pair in pairs]
        for f in as_completed(results):
            result = f.result()
            if result:
                data.append(result)
            else:
                pass
    return data
