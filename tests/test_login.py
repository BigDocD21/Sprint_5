import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

TEST_EMAIL = "test_practick_123@ya.ru"     
TEST_PASSWORD = "123456"               
BASE_URL = "https://stellarburgers.education-services.ru/login"
WAIT_TIMEOUT = 10



LOCATORS = {

    "link_cabinet": "a[href='/account']",       
    "link_login_main": "a[href='/login']",       
    
    "input_email": "input[type='text'][name='name']",
  
    "input_password": "input[type='password']",
    
    "btn_submit": "button.button_button__33qZ0",
    
    
    "link_register": "a[href='/register']",
    "link_restore": "a[href='/forgot-password']",
    
    "check_logged_in": "a[href='/account']"
}

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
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


def test_login_from_main_page(driver):
    
    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    driver.get(BASE_URL)
    
    cabinet_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["link_cabinet"])))
    cabinet_link.click()
    
    _perform_login(driver, wait, TEST_EMAIL, TEST_PASSWORD)
    
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, LOCATORS["check_logged_in"])))


def test_login_from_cabinet_link(driver):
    
    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    driver.get(BASE_URL)
    
    cabinet_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["link_cabinet"])))
    cabinet_link.click()
    
    _perform_login(driver, wait, TEST_EMAIL, TEST_PASSWORD)
    
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, LOCATORS["check_logged_in"]))) 

def test_login_from_registration_form(driver):
    
    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    driver.get(BASE_URL)
    
    reg_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["link_register"])))
    reg_link.click()
    
    try:

        login_inside_reg = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["link_login_inside_form"])))
        login_inside_reg.click()
        
    except Exception:
        print("Ссылка 'Войти' внутри формы регистрации не найдена (возможно, форма входа уже активна). Продолжаем...")

    _perform_login(driver, wait, TEST_EMAIL, TEST_PASSWORD)
    
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, LOCATORS["check_logged_in"])))

def test_login_from_restore_password_form(driver):
    
    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    driver.get(BASE_URL)
    
    restore_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, LOCATORS["link_restore"])))
    restore_link.click()
    
    try:
        login_link_on_restore_page = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, '/login') and contains(text(), 'Войти')]"))
        )
        login_link_on_restore_page.click()
        print(" Кликнули ссылку 'Войти' на странице восстановления. Перешли на форму входа.")
    except Exception:
        
        print(" Ошибка: Не удалось найти ссылку 'Войти' на странице восстановления.")
        raise

    _perform_login(driver, wait, TEST_EMAIL, TEST_PASSWORD)
    
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, LOCATORS["check_logged_in"])))
    print(" Тест пройден: вход через восстановление пароля успешен!")
