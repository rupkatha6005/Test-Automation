from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By 
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
import time
import os


chrome_options = Options()
chrome_options.add_argument("--no-first-run")
chrome_options.add_argument("--no-default-browser-check")
chrome_options.add_argument("--disable-search-engine-choice-screen")
chrome_options.add_argument("--start-maximized")
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
chrome_options.add_experimental_option("useAutomationExtension", False)
chrome_options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False
})



service = Service(executable_path=os.path.join(os.getcwd(), "chromedriver"))
driver = webdriver.Chrome(service=service, options=chrome_options)



driver.get("https://www.saucedemo.com/")

##Login Page

WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, "user-name")))

input_user_name = driver.find_element(By.ID, "user-name")
input_user_name.send_keys("standard_user" + Keys.ENTER)

input_pass = driver.find_element(By.ID, "password")
input_pass.send_keys("secret_sauce" + Keys.ENTER)

login_button = driver.find_element(By.ID, "login-button")
login_button.click()


## Select Item
link = driver.find_element(By.PARTIAL_LINK_TEXT, "Sauce Labs Backpack")
link.click()
time.sleep(2)


## Add to Cart

WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, "add-to-cart")))
add_to_cart_button = driver.find_element(By.ID, "add-to-cart")
add_to_cart_button.click()

## Go to Cart

WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_link")))
cart_icon = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
cart_icon.click()
time.sleep(2)


## Checkout
checkout_button = driver.find_element(By.ID, "checkout")
checkout_button.click()
time.sleep(2) 

## Fill in Checkout Info

input_first_name = driver.find_element(By.ID, "first-name")
input_first_name.send_keys("Hinata")
time.sleep(2) 

input_last_name = driver.find_element(By.ID, "last-name")
input_last_name.send_keys("Shoyo")
time.sleep(2) 

input_postal_code = driver.find_element(By.ID, "postal-code")
input_postal_code.send_keys("12345")

time.sleep(2) 

continue_button = driver.find_element(By.ID, "continue")
continue_button.click()

time.sleep(2) 
finish_button = driver.find_element(By.ID, "finish")
finish_button.click()

back_button = driver.find_element(By.ID, "back-to-products")
back_button.click()


time.sleep(500) 