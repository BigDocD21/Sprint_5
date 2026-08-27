import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

FORM_CONTAINER = ".Auth_form__3qKeq"

def test_registration_invalid_password():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    wait = WebDriverWait(driver, 15)
    
    try:
        driver.get("https://stellarburgers.education-services.ru/register")
        print(" Страница регистрации загружена")
        
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, FORM_CONTAINER)))


        text_inputs = driver.find_elements(By.CSS_SELECTOR, f"{FORM_CONTAINER} input[type='text']")
        
        if len(text_inputs) < 2:
            raise Exception(" Не удалось найти поля ввода в форме регистрации")
        
        name_field = text_inputs[0]
        name_field.clear()
        name_field.send_keys("Дима")
        
        email_field = text_inputs[1]
        email_field.clear()
        email_field.send_keys("bad_test_user_456@example.com")
        
        password_field = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, f"{FORM_CONTAINER} input[type='password']")))
        password_field.clear()
        password_field.send_keys("123")
        
        print(" Данные введены (пароль намеренно короткий: '123')")

        register_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, f"{FORM_CONTAINER} button.button_button__33qZ0"))
        )

        driver.execute_script("arguments[0].scrollIntoView(true);", register_button)
        

        time.sleep(0.3)

        register_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, f"{FORM_CONTAINER} button.button_button__33qZ0"))
        )

        driver.execute_script("arguments[0].scrollIntoView(true);", register_button)
        time.sleep(0.3)

        register_button.click()
        print(" Кнопка 'Зарегистрироваться' нажата с невалидным паролем")

        wait.until(lambda d: "/login" not in d.current_url)
        
        current_url = driver.current_url
        assert "/register" in current_url, f" Ошибка: ожидалось остаться на странице регистрации, но перешли на: {current_url}"
        
        print(f" Тест пройден! Остались на странице регистрации. URL: {current_url}")

    finally:

        driver.quit()
        print(" Браузер закрыт. Тест завершен.")