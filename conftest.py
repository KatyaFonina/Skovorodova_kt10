import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import os
from datetime import datetime

VIEWPORTS = {
    'desktop': {'width': 1920, 'height': 1080},
    'tablet': {'width': 768, 'height': 1024},
    'mobile': {'width': 375, 'height': 667}
}

@pytest.fixture(scope="function")
def driver(request):
    chrome_options = webdriver.ChromeOptions()
    
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--window-size=1920,1080')
    
    chrome_options.add_argument('--disable-blink-features=AutomationControlled')
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    chrome_options.add_argument('--disable-extensions')
    chrome_options.add_argument('--disable-infobars')
    chrome_options.add_argument('--remote-debugging-port=9222')
    chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    
    driver.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {
        'source': '''
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
            Object.defineProperty(navigator, 'plugins', {
                get: () => [1, 2, 3]
            });
        '''
    })
    
    driver.implicitly_wait(10)
    
    yield driver
    
    driver.quit()
@pytest.fixture(scope="function")
def wait(driver):
    return WebDriverWait(driver, 10)

@pytest.fixture(params=VIEWPORTS.keys(), ids=lambda x: f"viewport_{x}")
def viewport(request):
    return VIEWPORTS[request.param]

@pytest.fixture
def set_viewport(driver, viewport):
    driver.set_window_size(viewport['width'], viewport['height'])
    yield
    viewport_name = [k for k, v in VIEWPORTS.items() if v == viewport][0]
    take_screenshot(driver, f"viewport_{viewport_name}")

def take_screenshot(driver, test_name):
    screenshots_dir = os.path.join(os.path.dirname(__file__), 'screenshots')
    if not os.path.exists(screenshots_dir):
        os.makedirs(screenshots_dir)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{test_name}_{timestamp}.png"
    filepath = os.path.join(screenshots_dir, filename)
    
    driver.save_screenshot(filepath)
    
    import allure
    allure.attach.file(
        filepath,
        name=f"Screenshot_{test_name}",
        attachment_type=allure.attachment_type.PNG
    )

@pytest.fixture
def login_credentials():
    return {
        'username': 'standard_user',
        'password': 'secret_sauce'
    }