from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://books.toscrape.com/")

wait = WebDriverWait(driver, 10)

for pagina in range(3):  # 3 páginas: 0, 1, 2
    # esperar a que los libros de ESTA página estén cargados
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "article.product_pod")))

    # volver a buscar los libros -- OJO: esto tiene que estar DENTRO del for de páginas,
    # porque cada vez que cambias de página, la lista "libros" vieja ya no sirve
    libros = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

    for libro in libros:
        titulo = libro.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
        precio = libro.find_element(By.CSS_SELECTOR, "p.price_color").text
        disponibilidad = libro.find_element(By.CSS_SELECTOR, "p.instock.availability").text.strip()
        print(f"Título: {titulo}, Precio: {precio}, Disponibilidad: {disponibilidad}")

    try:
        next_link = driver.find_element(By.CSS_SELECTOR, "li.next a")
        next_link.click()
    except NoSuchElementException:
        print("No hay más páginas.")
        break


driver.quit()