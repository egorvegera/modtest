from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pytest

# Фикстура для драйвера
@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.get("http://localhost:8081/")
    driver.maximize_window()
    yield driver
    driver.quit()

# Проверка заголовка страницы
def test_page_title(driver):
    assert driver.title == "Your Store"

# Проверка наличия <h3> Featured на главной странице
def test_featured_section(driver):
    h3 = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//h3[text()='Featured']"))
    )
    assert h3.is_displayed()

# Проверка поля поиска и ввода текста
def test_search_field(driver):
    search_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "search"))
    )
    search_input.clear()
    search_input.send_keys("MacBook")
    assert search_input.get_attribute("value") == "MacBook"

# Проверка кнопки корзины в header
def test_cart_button(driver):
    cart_button = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#header-cart button"))
    )
    assert cart_button.is_displayed()

# Проверка слайдера баннеров
def test_banner_slider(driver):
    slider = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "carousel-banner-0"))
    )
    assert slider.is_displayed()

# Проверка кнопки выбора валюты
def test_currency_button(driver):
    currency_button = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#form-currency .dropdown-toggle"))
    )
    assert currency_button.is_displayed()

# Проверка наличия главного меню
def test_main_menu(driver):
    menu = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "menu"))
    )
    assert menu.is_displayed()

# Проверка отображения логотипа
def test_logo(driver):
    logo = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#logo img"))
    )
    assert logo.is_displayed()

# Проверка ссылок в футере
def test_footer_links(driver):
    footer_links = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "footer a"))
    )
    assert len(footer_links) > 0

# Проверка кнопки "My Account"
def test_my_account(driver):
    account_button = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//span[text()='My Account']"))
    )
    assert account_button.is_displayed()

