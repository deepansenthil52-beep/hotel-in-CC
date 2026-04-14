import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# Setup Chrome options for better stability
chrome_options = Options()
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--remote-debugging-port=9222")
# chrome_options.add_argument("--headless") # Uncomment if you want to run without a browser window

try:
    # Open Chrome browser
    print("Initializing Chrome driver...")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Maximize window
    driver.maximize_window()

    # List of pages to visit
    base_url = "http://127.0.0.1:8000"
    pages = [
        "/",
        "/login/",
        "/signup/",
        "/rooms/",
        "/food_menu/",
        "/dashboard/",
        "/profile/",
        "/chat_room/",
        "/user_orders/",
        "/employee/signup/",
        "/employee/dashboard/",
        "/employee/chat/",
        "/employee/orders/",
        "/notifications/",
    ]

    print(f"Starting site navigation at {base_url}...")
    for page in pages:
        target_url = f"{base_url}{page}"
        print(f"Visiting: {target_url}")
        driver.get(target_url)
        time.sleep(1) # Small delay between requests to be gentle

    # Print current page title
    print("\nFinal Page Title:", driver.title)
    
    # Wait for results
    print("Waiting 3 seconds before closing...")
    time.sleep(3)

except Exception as e:
    print(f"\nAn error occurred: {e}")
    if "10054" in str(e):
        print("Tip: This connection reset error often happens if Chrome or ChromeDriver is outdated or blocked by a firewall.")

finally:
    # Close browser
    if 'driver' in locals():
        print("Closing browser...")
        driver.quit()
