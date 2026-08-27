import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

REG_FORM_SELECTOR = ".Auth_form__3qKeq"

LOCATORS = {
    
    "field_name": (By.CSS_SELECTOR, f"{REG_FORM_SELECTOR} input[name='name']"),
    
    "field_email": (By.CSS_SELECTOR, f"{REG_FORM_SELECTOR} input[type='text']"), 
    
    
    "field_password": (By.CSS_SELECTOR, f"{REG_FORM_SELECTOR} input[type='password']"),
    "button_register": (By.CSS_SELECTOR, f"{REG_FORM_SELECTOR} button.button_button__33qZ0")
}

def test_successful_registration():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    wait = WebDriverWait(driver, 20)
    
    try:
        driver.get("https://stellarburgers.education-services.ru/register")
        print(" Страница регистрации загружена")
        
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, REG_FORM_SELECTOR)))

        text_inputs = driver.find_elements(By.CSS_SELECTOR, f"{REG_FORM_SELECTOR} input[type='text']")
        
        if len(text_inputs) < 2:
            raise Exception(" Не удалось найти поля ввода в форме регистрации. Проверьте верстку.")

        name_field = text_inputs[0]
        name_field.clear()
        name_field.send_keys("Дима")
        print(" Введено имя: Дима")

        email_field = text_inputs[1]
        email_field.clear()
        
        unique_email = f"test_stellar_{int(time.time())}@example.com"
        email_field.send_keys(unique_email)
        print(f" Введен уникальный email: {unique_email}")

        password_field = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, f"{REG_FORM_SELECTOR} input[type='password']")))
        password_field.clear()
        password_field.send_keys("123456")
        print(" Введен пароль")

        register_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, f"{REG_FORM_SELECTOR} button.button_button__33qZ0")))
        
        driver.execute_script("arguments[0].scrollIntoView(true);", register_button)
        time.sleep(0.5)
        
        register_button.click()
        print(" Кнопка 'Зарегистрироваться' нажата")

        wait.until(EC.url_contains("/login"))
        
        print(f" Тест пройден! Успешная регистрация. Перенаправление на: {driver.current_url}")

    finally:
        
        driver.quit()
        print(" Браузер закрыт.")