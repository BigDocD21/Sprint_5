import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://stellarburgers.education-services.ru"
WAIT_TIMEOUT = 30

LOCATORS = {
    "header_title": "h1.text_type_main-large",
    "tab_buns": "//div[contains(@class, 'tab_tab__1SPyG')]//span[contains(text(), 'Булки')]",
    "tab_sauces": "//div[contains(@class, 'tab_tab__1SPyG')]//span[contains(text(), 'Соусы')]",
    "tab_fillings": "//div[contains(@class, 'tab_tab__1SPyG')]//span[contains(text(), 'Начинки')]",
}

def test_ingredients_tabs_navigation():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    
    try:
        driver.get(BASE_URL)

        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, LOCATORS["header_title"])))

        def safe_click(xpath_locator):
            element = wait.until(EC.presence_of_element_located((By.XPATH, xpath_locator)))
            driver.execute_script("arguments[0].scrollIntoView(true);", element)
            driver.execute_script("arguments[0].click();", element)

        print(" Клик по вкладке 'Соусы'...")
        safe_click(LOCATORS["tab_sauces"])
        
        wait.until(EC.presence_of_element_located((By.XPATH, f"{LOCATORS['tab_sauces']}/parent::div[contains(@class, 'tab_tab_type_current__2BEPc')]")))
        print(" Вкладка 'Соусы' активна.")
        
        print(" Пауза 5 секунд перед следующим переключением...")
        time.sleep(5)

        print(" Клик по вкладке 'Начинки'...")
        safe_click(LOCATORS["tab_fillings"])
        
        wait.until(EC.presence_of_element_located((By.XPATH, f"{LOCATORS['tab_fillings']}/parent::div[contains(@class, 'tab_tab_type_current__2BEPc')]")))
        print(" Вкладка 'Начинки' активна.")
        
        print(" Финальная пауза 5 секунд...")
        time.sleep(5)
        
        print(" ТЕСТ ПРОЙДЕН ПОЛНОСТЬЮ: Переключение между вкладками работает корректно!")

    finally:
        driver.quit()
        print(" Браузер закрыт. Тест завершен.")