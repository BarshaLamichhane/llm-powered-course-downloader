from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time
import requests
import os
import urllib.parse


# Use the path where Homebrew installed ChromeDriver
service = Service("/opt/homebrew/bin/chromedriver")
driver = webdriver.Chrome(service=service)

# Open the website
driver.get("https://www.learnfrenchatzenith.com/topics/?pid=11")

time.sleep(50)

# Print the page title to confirm it worked
print(driver.title)

# Find the Pre-recorded A1 section
pre_a1_section = driver.find_element(By.XPATH, "//h2[contains(text(),'Pre-recorded A1')]")

# Find all links under that section
links = pre_a1_section.find_elements(By.XPATH, ".//following-sibling::div//a")

print(f"Found {len(links)} links!")

# Get the Pre-recorded A1 section
pre_a1_section = driver.find_element(By.XPATH, "//h2[contains(text(),'Pre-recorded A1')]/following-sibling::div")

# Get all anchor tags inside
lesson_links = pre_a1_section.find_elements(By.TAG_NAME, "a")

print(f"Found {len(lesson_links)} lessons")


# ---- Base folder for downloads ----
base_folder = "Pre-recorded_A1"
os.makedirs(base_folder, exist_ok=True)

# ---- Loop over each lesson ----
for lesson in lesson_links:
    lesson_url = lesson.get_attribute("href")
    if not lesson_url:
        continue  # skip empty hrefs (like videos that open modals)

    # Open lesson in new tab
    driver.execute_script("window.open(arguments[0]);", lesson_url)
    driver.switch_to.window(driver.window_handles[1])
    time.sleep(2)

    # Lesson name from h2
    h2 = driver.find_element(By.TAG_NAME, "h2").text
    import re
    match = re.search(r"(L-\d+)", h2)
    lesson_name = match.group(1) if match else "Unknown_Lesson"
    lesson_folder = os.path.join(base_folder, lesson_name)
    os.makedirs(lesson_folder, exist_ok=True)

    # Find PDF links
    pdf_links = driver.find_elements(By.XPATH, "//a[contains(@href,'.pdf')]")

    for pdf in pdf_links:
        pdf_url = pdf.get_attribute("href")

        # Decode URL properly
        pdf_url = urllib.parse.unquote(pdf_url)
        filename = pdf_url.split("/")[-1]
        filepath = os.path.join(lesson_folder, filename)

        # Use requests but pass Selenium cookies
        cookies = {c['name']: c['value'] for c in driver.get_cookies()}
        r = requests.get(pdf_url, cookies=cookies, stream=True)
        with open(filepath, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)

        print(f"Downloaded: {filename} in {lesson_name}")

    # Close tab and go back
    driver.close()
    driver.switch_to.window(driver.window_handles[0])

driver.quit()
