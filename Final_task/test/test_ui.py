import pytest
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture()
def driver():
    #service = FirefoxService( GeckoDriverManager().install() )
    # Инициализируем драйвер Firefox
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.implicitly_wait(30)
    yield driver
    driver.quit()


@allure.step("Открытие страницы сайта по бронированию отелей")
def test_hotel_title(driver):
    driver.get("https://fstravel.com/searchhotel")
    title = driver.find_element(By.CLASS_NAME, "meta-h1").text
    assert title == 'Бронирование отелей'

@allure.step("Нахождение активной кнопки 'Найти'")
def test_search(driver):
    driver.get("https://fstravel.com/")
    button = (driver.find_element
              (By.CSS_SELECTOR, '[data-testid="tours_searchblock_search_btn"]'))
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(button))
    assert button.is_enabled()


@allure.step("Нахождение на странице Круизы заголовка-баннера 'Не пропустите свой отпуск'")
def test_logo(driver):
    driver.get( "https://fstravel.com/searchcruises" )
    title = driver.find_element( By.CLASS_NAME, 'v-banner-title' ).text
    assert title == "Не пропустите свой отпуск"


@allure.step("Нахождение города в поле 'откуда' на странице 'Туры'")
def test_city(driver):
    driver.get( "https://fstravel.com/" )
    city = driver.find_element( By.CSS_SELECTOR, '[class*="new-header__location-text"]' ).text
    assert "Москва" in city  # укажите свой город


@allure.step("Открытие окна 'Оставьте заявку и мы подберём вам тур'")
def test_suggest_tour(driver):
    driver.get( "https://fstravel.com/" )
    driver.find_element( By.CLASS_NAME, 'v-expert.v-header-left-link.trslt' ).click()
    title = driver.find_element( By.CLASS_NAME, 'tour-order-popup__header-text' ).text
    assert title == "Оставьте заявку и мы подберём вам тур"