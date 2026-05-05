import pytest
import allure
from helpers import SauceDemoHelpers
from selenium.webdriver.common.by import By

@allure.feature("Кросс-браузерное тестирование SauceDemo")
class TestSauceDemoResponsive:
    

    @allure.story("Вход в систему")
    @allure.title("Вход на устройстве: {viewport}")
    def test_login_responsive(self, driver, wait, viewport, set_viewport, login_credentials):
       
        with allure.step(f"Установка разрешения: {viewport['width']}x{viewport['height']}"):
            pass

        with allure.step("Открытие страницы логина"):
            driver.get(SauceDemoHelpers.BASE_URL)
        
        with allure.step("Проверка видимости элементов формы"):
            assert driver.find_element(*SauceDemoHelpers.LOGIN_LOCATORS['username']).is_displayed()
            assert driver.find_element(*SauceDemoHelpers.LOGIN_LOCATORS['password']).is_displayed()
            assert driver.find_element(*SauceDemoHelpers.LOGIN_LOCATORS['login_button']).is_displayed()

        with allure.step("Выполнение входа"):
            SauceDemoHelpers.login(driver, wait, login_credentials['username'], login_credentials['password'])

        with allure.step("Проверка успешного перехода на страницу товаров"):
            assert driver.find_element(By.CSS_SELECTOR, '.title').is_displayed()

    @allure.story("Добавление в корзину")
    @allure.title("Добавление товара на устройстве: {viewport}")
    def test_add_to_cart_responsive(self, driver, wait, viewport, set_viewport, login_credentials):
        
        with allure.step(f"Установка разрешения: {viewport['width']}x{viewport['height']}"):
            driver.get(SauceDemoHelpers.BASE_URL)
            SauceDemoHelpers.login(driver, wait, login_credentials['username'], login_credentials['password'])

        with allure.step("Проверка адаптивности карточек товаров"):
            products = driver.find_elements(*SauceDemoHelpers.INVENTORY_LOCATORS['product'])
            assert len(products) > 0, "Сетка товаров пуста"
            
            add_btn = driver.find_element(*SauceDemoHelpers.INVENTORY_LOCATORS['add_to_cart_button'])
            assert add_btn.is_displayed(), "Кнопка 'Add to cart' не видна"
            assert add_btn.is_enabled(), "Кнопка 'Add to cart' не активна"

        with allure.step("Добавление товара в корзину"):
            SauceDemoHelpers.add_first_product_to_cart(driver, wait)

        with allure.step("Проверка счетчика корзины"):
            badge = driver.find_element(*SauceDemoHelpers.INVENTORY_LOCATORS['cart_badge'])
            assert badge.text == '1', "Счетчик корзины не обновился"

    @allure.story("Оформление заказа")
    @allure.title("Оформление заказа на устройстве: {viewport}")
    def test_checkout_responsive(self, driver, wait, viewport, set_viewport, login_credentials):
       
        with allure.step(f"Установка разрешения: {viewport['width']}x{viewport['height']}"):
            driver.get(SauceDemoHelpers.BASE_URL)
            SauceDemoHelpers.login(driver, wait, login_credentials['username'], login_credentials['password'])
            SauceDemoHelpers.add_first_product_to_cart(driver, wait)
            SauceDemoHelpers.go_to_cart(driver, wait)

        with allure.step("Переход к оформлению"):
            checkout_btn = driver.find_element(*SauceDemoHelpers.CART_LOCATORS['checkout_button'])
            assert checkout_btn.is_displayed(), "Кнопка Checkout не видна"
            checkout_btn.click()

        with allure.step("Проверка видимости полей формы (Step 3 задания)"):
            assert driver.find_element(*SauceDemoHelpers.CHECKOUT_LOCATORS['first_name']).is_displayed()
            assert driver.find_element(*SauceDemoHelpers.CHECKOUT_LOCATORS['last_name']).is_displayed()
            assert driver.find_element(*SauceDemoHelpers.CHECKOUT_LOCATORS['postal_code']).is_displayed()
            assert driver.find_element(*SauceDemoHelpers.CHECKOUT_LOCATORS['continue_button']).is_displayed()

        with allure.step("Заполнение формы и завершение"):
            SauceDemoHelpers.checkout(driver, wait, "Ivan", "Ivanov", "12345")

        with allure.step("Проверка успешного завершения"):
            success_msg = driver.find_element(*SauceDemoHelpers.CHECKOUT_LOCATORS['complete_header'])
            assert "Thank you" in success_msg.text, "Заказ не оформлен"
