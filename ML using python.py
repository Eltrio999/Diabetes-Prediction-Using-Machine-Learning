from selenium import webdriver
from selenium.webdriver.common.by import By

# Path to your chromedriver
webdriver_path = r"C:\Users\ahmed\Downloads\chromedriver-win64\chromedriver.exe"

# Set chromedriver path in system properties
webdriver.chrome.driver = webdriver_path

# Create a webdriver instance
driver = webdriver.Chrome()

# Open Google
driver.get('https://www.google.com/')

# Find the search bar element by name
search_bar = driver.find_element(By.NAME, 'q')

# Type "Hello, World!" into the search bar
search_bar.send_keys("Hello, World!")

# Submit the search
search_bar.submit()

# Close the webdriver
#driver.quit()
