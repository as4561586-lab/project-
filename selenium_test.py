from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/text-box")

driver.maximize_window()

driver.find_element(By.ID,"userName").send_keys("Rahul Sharma")

driver.find_element(By.ID,"userEmail").send_keys("rahul@gmail.com")

driver.find_element(By.ID,"currentAddress").send_keys("Mumbai")

driver.find_element(By.ID,"permanentAddress").send_keys("Maharashtra")

driver.find_element(By.ID,"submit").click()

time.sleep(5)

driver.quit()
