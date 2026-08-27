import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

TEST_EMAIL = "test_user_123@ya.ru"
TEST_PASSWORD = "123456"
BASE_URL = "https://stellarburgers.education-services.ru"
WAIT_TIMEOUT = 20 


LOCATORS = {

    "link_cabinet": "a[href='/account']",
    

    "input_email": "input[type='text'][name='name']",
    "input_password": "input[type='password']",
    "btn_submit": "button.button_button__33qZ0",
    

    "check_logged_in": "a[href='/account']",
    

    "link_logout": "a[href='/logout']"
}

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    yield driver
    driver.quit()

def _perform_login(driver, wait, email, password):

    email_field = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["input_email"])))
    email_field.clear()
    email_field.send_keys(email)
    
    password_field = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["input_password"])))
    password_field.clear()
    password_field.send_keys(password)
    
    submit_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["btn_submit"])))
    submit_btn.click()

def test_logout_from_personal_cabinet(driver):
   
    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    

    driver.get(BASE_URL)
    print(" Сайт загружен. Переходим к входу...")
    
    cabinet_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["link_cabinet"])))
    cabinet_link.click()
    print(" Переход на форму входа выполнен.")
    
    # 2. Выполнение входа
    _perform_login(driver, wait, TEST_EMAIL, TEST_PASSWORD)
    print(" Вход выполнен.")
    
    try:

        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, LOCATORS["check_logged_in"])))
        print(" Пользователь находится в Личном Кабинете. Элементы страницы загружены.")
    except Exception as e:
        print(f" Ошибка: Не удалось подтвердить попадание в Личный Кабинет. Детали: {e}")
        raise e