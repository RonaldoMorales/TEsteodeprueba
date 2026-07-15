from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://quotes.toscrape.com")

wait = WebDriverWait(driver, 10)

for pagina in range(2):  

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.quote")))

    quotes = driver.find_elements(By.CSS_SELECTOR, "div.quote")

    for quote in quotes:
        text = quote.find_element(By.CSS_SELECTOR, "span.text").text
        author = quote.find_element(By.CSS_SELECTOR, "small.author").text
        tags = quote.find_elements(By.CSS_SELECTOR, "div.tags a.tag")
        tags_text = [tag.text for tag in tags]

        print(f"Quote: {text}, Author: {author}, Tags: {', '.join(tags_text)}")
    
    try:
        next_link = driver.find_element(By.CSS_SELECTOR, "li.next a")
        next_link.click()
    except NoSuchElementException:
        print("No more pages.")
        break

driver.quit()


