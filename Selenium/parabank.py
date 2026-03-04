from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By 
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.chrome.options import Options
import time
import os


service = Service(executable_path=os.path.join(os.getcwd(), "chromedriver"))
driver = webdriver.Chrome(service=service)



driver.get("https://parabank.parasoft.com/parabank/register.htm;jsessionid=380D078E136E6E04CAB20B06C569D35C")


# ---------------------REGISTER--------------------

link = driver.find_element(By.PARTIAL_LINK_TEXT, "Register")
link.click()
time.sleep(2)


WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, "customer.firstName")))

input_first_name = driver.find_element(By.ID, "customer.firstName")
input_first_name.send_keys("Hinata")
time.sleep(2)
input_last_name = driver.find_element(By.ID, "customer.lastName")
input_last_name.send_keys("Shoyo")
time.sleep(2)
input_address = driver.find_element(By.ID, "customer.address.street")
input_address.send_keys("123 Main St")
time.sleep(2)
input_city = driver.find_element(By.ID, "customer.address.city")
input_city.send_keys("Anytown")
time.sleep(2)
input_state = driver.find_element(By.ID, "customer.address.state")
input_state.send_keys("CA")
time.sleep(2)
input_zip = driver.find_element(By.ID, "customer.address.zipCode")
input_zip.send_keys("12345")
time.sleep(2)
input_phone = driver.find_element(By.ID, "customer.phoneNumber")
input_phone.send_keys("123-456-7890")
time.sleep(2)
input_ssn = driver.find_element(By.ID, "customer.ssn")
input_ssn.send_keys("45-6789")
time.sleep(2)
input_user_name = driver.find_element(By.ID, "customer.username")
input_user_name.send_keys("test-user7")
time.sleep(2)
input_pass = driver.find_element(By.ID, "customer.password")
input_pass.send_keys("test-pass")
time.sleep(2)
input_rpass = driver.find_element(By.ID, "repeatedPassword")
input_rpass.send_keys("test-pass")
time.sleep(2)
register_button = driver.find_element(By.XPATH, "//input[@value='Register']")
register_button.click()
time.sleep(2)

##------Open Account-------

link = driver.find_element(By.PARTIAL_LINK_TEXT, "Open New Account")
link.click()
time.sleep(2)

dropdown1 = Select(driver.find_element(By.ID, "type"))
dropdown1.select_by_value("1") 
# time.sleep(2)
# dropdown2 = Select(driver.find_element(By.ID, "fromAccountId"))
# dropdown2.select_by_value("23223") 
time.sleep(2)
open_acc_button = driver.find_element(By.XPATH, "//input[@value='Open New Account']")
open_acc_button.click()
time.sleep(2)


##------Bill Pay-------

link = driver.find_element(By.PARTIAL_LINK_TEXT, "Bill Pay")
link.click()
time.sleep(2)

input_payee_name = driver.find_element(By.NAME, "payee.name")
input_payee_name.send_keys("Electric Company")
time.sleep(2)
input_address = driver.find_element(By.NAME, "payee.address.street")
input_address.send_keys("456 Electric Ave")
time.sleep(2)
input_city = driver.find_element(By.NAME, "payee.address.city")
input_city.send_keys("Electric City")
time.sleep(2)
input_state = driver.find_element(By.NAME, "payee.address.state")
input_state.send_keys("CA")
time.sleep(2)
input_zip = driver.find_element(By.NAME, "payee.address.zipCode")
input_zip.send_keys("12345")
time.sleep(2)
input_phone = driver.find_element(By.NAME, "payee.phoneNumber")
input_phone.send_keys("123-456-7890")
time.sleep(2)
input_account = driver.find_element(By.NAME, "payee.accountNumber")
input_account.send_keys("987654321")
time.sleep(2)
input_verify_account = driver.find_element(By.NAME, "verifyAccount")
input_verify_account.send_keys("987654321")
time.sleep(2)
input_amount = driver.find_element(By.NAME, "amount")
input_amount.send_keys("100")
time.sleep(2)

send_payment_button = driver.find_element(By.XPATH, "//input[@value='Send Payment']")
send_payment_button.click()
time.sleep(2)



time.sleep(500)