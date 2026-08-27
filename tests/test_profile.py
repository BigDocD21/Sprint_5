import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = "https://stellarburgers.education-services.ru"

TEST_EMAIL = "test_user_123@ya.ru"
TEST_PASSWORD = "123456"
WAIT_TIMEOUT = 15


LOCATORS = {

    "link_cabinet": "a[href='/account']",
    

    "input_email": "input[type='text'][name='name']",
    

    "input_password": "input[type='password']",
    

    "btn_submit": "button.button_button__33qZ0",
    
    "check_logged_in": "a[href='/account']"
}


def test_transition_to_personal_cabinet_and_login():

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    
    try:

        driver.get(BASE_URL)
        print(" Главная страница загружена")
        
        cabinet_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["link_cabinet"])))
        cabinet_link.click()
        print(" Клик по ссылке «Личный Кабинет» выполнен. Переход на форму входа...")
        
        time.sleep(1)


        email_field = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["input_email"])))
        email_field.clear()
        email_field.send_keys(TEST_EMAIL)
        
        password_field = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["input_password"])))
        password_field.clear()
        password_field.send_keys(TEST_PASSWORD)
        
        submit_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["btn_submit"])))
        submit_btn.click()
        print(" Данные введены, кнопка «Войти» нажата")
        
        success_element = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, LOCATORS["check_logged_in"])))
        
        print(f" Тест пройден! Успешный вход. Элемент проверки найден: {success_element.text}")

    finally:
        driver.quit()
        print(" Браузер закрыт. Тест завершен.")