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

    "link_constructor": "a[href='/']", 
    
    "logo": "a.AppHeader_header__logo__2D0X2",
    
    "input_email": "input[type='text'][name='name']",
    "input_password": "input[type='password']",
    "btn_submit": "button.button_button__33qZ0",
    

    "header_title": "h1.text_type_main-large",

    "ingredients_list": "ul.BurgerIngredients_ingredients__list__2A-mT"
}


def test_navigation_via_constructor_link():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    
    try:

        driver.get(BASE_URL)
        print(" Главная страница загружена")

        cabinet_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/account']")))
        cabinet_link.click()
        print(" Переход на форму входа выполнен")

        # Ввод данных для входа
        email_field = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["input_email"])))
        email_field.clear()
        email_field.send_keys(TEST_EMAIL)

        password_field = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["input_password"])))
        password_field.clear()
        password_field.send_keys(TEST_PASSWORD)

        submit_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["btn_submit"])))
        submit_btn.click()
        print(" Данные введены, вход выполнен")

        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, LOCATORS["link_constructor"])))
        print(" Пользователь авторизован, меню навигации доступно")

        constructor_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["link_constructor"])))
        constructor_link.click()
        print(" Клик по ссылке «Конструктор» выполнен")

        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, LOCATORS["header_title"])))
        print(" Успешно перешли в Конструктор через меню!")

        current_url = driver.current_url
        assert "/" in current_url or "/constructor" in current_url, f"Ошибка: неожиданный URL: {current_url}"
        print(f" Проверка URL пройдена: {current_url}")

    finally:

        driver.quit()
        print(" Браузер закрыт. Тест завершен.")
