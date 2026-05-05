from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

VIEWPORTS = {
    'desktop': {'width': 1920, 'height': 1080},
    'tablet': {'width': 768, 'height': 1024},
    'mobile': {'width': 375, 'height': 667}
}
class SauceDemoHelpers:
    
    BASE_URL = "https://www.saucedemo.com"
    
    LOGIN_LOCATORS = {
        'username': (By.ID, 'user-name'),
        'password': (By.ID, 'password'),
        'login_button': (By.ID, 'login-button'),
        'error_message': (By.CSS_SELECTOR, '[data-test="error"]')
    }
    
    INVENTORY_LOCATORS = {
        'product': (By.CSS_SELECTOR, '.inventory_item'),
        'add_to_cart_button': (By.CSS_SELECTOR, '[data-test="add-to-cart"]'),
        'cart_badge': (By.CSS_SELECTOR, '.shopping_cart_badge'),
        'cart_button': (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')
    }
    
    CART_LOCATORS = {
        'checkout_button': (By.CSS_SELECTOR, '[data-test="checkout"]'),
        'item_in_cart': (By.CSS_SELECTOR, '.cart_item'),
        'remove_button': (By.CSS_SELECTOR, '[data-test="remove"]')
    }
    
    CHECKOUT_LOCATORS = {
        'first_name': (By.ID, 'first-name'),
        'last_name': (By.ID, 'last-name'),
        'postal_code': (By.ID, 'postal-code'),
        'continue_button': (By.ID, 'continue'),
        'finish_button': (By.ID, 'finish'),
        'complete_header': (By.CSS_SELECTOR, '[data-test="complete-header"]')
    }

    @staticmethod
    def login(driver, wait, username, password):
        with allure.step("Ожидание загрузки страницы логина"):
            wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '#user-name'))
            )
    
        with allure.step("Ввод логина и пароля"):
            username_field = wait.until(
                EC.element_to_be_clickable((By.ID, 'user-name'))
            )
            username_field.clear()
            username_field.send_keys(username)
        
            password_field = wait.until(
                EC.element_to_be_clickable((By.ID, 'password'))
            )
            password_field.clear()
            password_field.send_keys(password)
    
        with allure.step("Нажатие кнопки Login"):
            login_btn = wait.until(
                EC.element_to_be_clickable((By.ID, 'login-button'))
            )
            login_btn.click()
    
        with allure.step("Ожидание перехода на страницу товаров"):
            wait.until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, '.inventory_list'))
            )
    
    @staticmethod
    def add_first_product_to_cart(driver, wait):
        with allure.step("Добавление первого товара в корзину"):
            add_to_cart_btn = wait.until(EC.element_to_be_clickable(
                SauceDemoHelpers.INVENTORY_LOCATORS['add_to_cart_button']
            ))
            add_to_cart_btn.click()
        
        with allure.step("Проверка появления бейджа корзины"):
            wait.until(EC.visibility_of_element_located(
                SauceDemoHelpers.INVENTORY_LOCATORS['cart_badge']
            ))
    
    @staticmethod
    def go_to_cart(driver, wait):
        with allure.step("Переход в корзину"):
            cart_button = wait.until(EC.element_to_be_clickable(
                SauceDemoHelpers.INVENTORY_LOCATORS['cart_button']
            ))
            cart_button.click()
    
    @staticmethod
    def checkout(driver, wait, first_name, last_name, postal_code):
        with allure.step("Нажатие кнопки Checkout"):
            checkout_btn = wait.until(EC.element_to_be_clickable(
                SauceDemoHelpers.CART_LOCATORS['checkout_button']
            ))
            checkout_btn.click()
        
        with allure.step("Заполнение формы доставки"):
            driver.find_element(*SauceDemoHelpers.CHECKOUT_LOCATORS['first_name']).send_keys(first_name)
            driver.find_element(*SauceDemoHelpers.CHECKOUT_LOCATORS['last_name']).send_keys(last_name)
            driver.find_element(*SauceDemoHelpers.CHECKOUT_LOCATORS['postal_code']).send_keys(postal_code)
        
        with allure.step("Нажатие кнопки Continue"):
            driver.find_element(*SauceDemoHelpers.CHECKOUT_LOCATORS['continue_button']).click()
        
        with allure.step("Нажатие кнопки Finish"):
            finish_btn = wait.until(EC.element_to_be_clickable(
                SauceDemoHelpers.CHECKOUT_LOCATORS['finish_button']
            ))
            finish_btn.click()
        
        with allure.step("Проверка успешного завершения заказа"):
            wait.until(EC.visibility_of_element_located(
                SauceDemoHelpers.CHECKOUT_LOCATORS['complete_header']
            ))