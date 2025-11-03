from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

# Launch Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

# Open the TutorialsNinja demo site
driver.get("https://tutorialsninja.com/demo/index.php?")

# Click on "My Account" and then "Register"
driver.find_element(By.XPATH, "//span[text()='My Account']").click()
driver.find_element(By.LINK_TEXT, "Register").click()

# Fill in the registration form
driver.find_element(By.ID, "input-firstname").send_keys("Saritha")
driver.find_element(By.ID, "input-lastname").send_keys("R")
driver.find_element(By.ID, "input-email").send_keys("saritha" + str(int(time.time())) + "@example.com")
driver.find_element(By.ID, "input-telephone").send_keys("9876543210")
driver.find_element(By.ID, "input-password").send_keys("Test@123")
driver.find_element(By.ID, "input-confirm").send_keys("Test@123")

# Subscribe to Newsletter (Yes)
driver.find_element(By.XPATH, "//input[@name='newsletter' and @value='1']").click()

# Agree to Privacy Policy
driver.find_element(By.NAME, "agree").click()

# Submit the form
driver.find_element(By.XPATH, "//input[@value='Continue']").click()

# Wait and print the success message
time.sleep(2)
success_text = driver.find_element(By.TAG_NAME, "h1").text
print("Registration Status:", success_text)

# Close browser
time.sleep(2)
driver.quit()