from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Open Chrome browser
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# Open a website
driver.get("http://127.0.0.1:8000")
driver.get("http://127.0.0.1:8000/login/") 
driver.get("http://127.0.0.1:8000/signup/")
driver.get("http://127.0.0.1:8000/employee/signup/")
driver.get("http://127.0.0.1:8000/employee/dashboard/")
driver.get("http://127.0.0.1:8000/employee/chat/")
driver.get("http://127.0.0.1:8000/employee/orders/")
driver.get("http://127.0.0.1:8000/notifications/")
driver.get("http://127.0.0.1:8000/dashboard/")
driver.get("http://127.0.0.1:8000/chat_room/")
driver.get("http://127.0.0.1:8000/user_orders/")
driver.get("http://127.0.0.1:8000/food_menu/")
driver.get("http://127.0.0.1:8000/rooms/")


# Maximize window
driver.maximize_window()

# Wait for results
time.sleep(3)

# Print page title
print("Page Title:", driver.title)

# Close browser
driver.quit()
