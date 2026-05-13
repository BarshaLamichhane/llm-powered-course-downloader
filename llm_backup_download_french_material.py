from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time
import os
import re
import shutil
def backup1():
    #input_url = "https://www.learnfrenchatzenith.com/topics/?pid=11"
    #Level = "A1"
    input_url = "https://www.learnfrenchatzenith.com/topics/?pid=14"
    Level = "A2"
    # ---------------- Configuration ----------------
    # ChromeDriver path
    chrome_driver_path = "/opt/homebrew/bin/chromedriver"  # change if needed

    # Base download folder
    base_folder = "/Users/barshalamichhane/Downloads/Pre-recorded_"+Level  # change to your folder
    os.makedirs(base_folder, exist_ok=True)


    # Chrome options for automatic PDF download
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    prefs = {
        "download.default_directory": base_folder,   # downloads go here
        "download.prompt_for_download": False,       # don't ask
        "plugins.always_open_pdf_externally": True   # don't open PDFs in browser
    }
    options.add_experimental_option("prefs", prefs)

    # ---------------- Launch Chrome ----------------
    service = Service(chrome_driver_path)
    driver = webdriver.Chrome(service=service, options=options)


    # ---------------- Open Main Page ----------------
    driver.get(input_url)
    time.sleep(50)

    # ---------------- Find all lesson links ----------------
    pre_a1_section = driver.find_element(By.XPATH, f"//h2[contains(text(),'Pre-recorded {Level}')]/following-sibling::div")
    lesson_links = pre_a1_section.find_elements(By.TAG_NAME, "a")

    print(f"Found {len(lesson_links)} lessons")





    # ---------------- Loop through each lesson ----------------
    for lesson in lesson_links:
        lesson_url = lesson.get_attribute("href")
        if not lesson_url:
            continue  # skip videos/modal links

        # Open lesson in new tab
        driver.execute_script("window.open(arguments[0]);", lesson_url)
        driver.switch_to.window(driver.window_handles[1])
        time.sleep(10)

        # Get lesson name from <h2>
        h2_text = driver.find_element(By.TAG_NAME, "h2").text
        match = re.search(r"(L-\d+)", h2_text)
        lesson_name = match.group(1) if match else "Unknown_Lesson"

        # Create folder for this lesson
        lesson_folder = os.path.join(base_folder, lesson_name)
        os.makedirs(lesson_folder, exist_ok=True)

        # ---------------- Find all PDF links ----------------
        pdf_links = driver.find_elements(By.XPATH, "//a[contains(@href,'.pdf')]")

        for pdf in pdf_links:
            try:
                # Record current files in download folder
                existing_files = set(os.listdir(base_folder))

                

                # Click PDF to download
                pdf.click()
                
                time.sleep(10)  # brief pause before waiting
                

                # Find the new file
                new_files = set(os.listdir(base_folder)) - existing_files

                

                if new_files:
                    downloaded_file = new_files.pop()
                    # Move it to lesson folder
                    shutil.move(os.path.join(base_folder, downloaded_file),
                                os.path.join(lesson_folder, downloaded_file))
                    print(f"Downloaded {downloaded_file} in {lesson_name}")

            except Exception as e:
                print(f"Error downloading PDF in {lesson_name}: {e}")

        # Close lesson tab and switch back
        if len(driver.window_handles) > 1:
            driver.close()
            driver.switch_to.window(driver.window_handles[0])

    # ---------------- Cleanup ----------------
    driver.quit()
    print("All downloads completed!")

def backup2():
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.common.by import By
    import time
    import os
    import re
    import shutil

    """
    PREREQUISITES:
    1. Install ChromeDriver via Homebrew:
    brew install chromedriver    
    2. Ensure ChromeDriver version matches your Chrome browser version.
    3. Install Selenium:
        pip install selenium
    4. Update 'chrome_driver_path' and 'base_folder' variables below as needed.
    5. Run the script:
        python download_french_materialv2.py
    6. Once you run the script and selenium opens the browser, manually log in to the website and go to A2 course or A1 if required within the 50 seconds wait time.
    """
    def download_zenith_pdf_materials(level, pid):
    
    input_url = "https://www.learnfrenchatzenith.com/topics/?pid=11"
    Level = "A1"
    #input_url = "https://www.learnfrenchatzenith.com/topics/?pid=14"
    #Level = "A2"
    # ---------------- Configuration ----------------
    # ChromeDriver path
    chrome_driver_path = "/opt/homebrew/bin/chromedriver"  # change if needed

    # Base download folder
    base_folder = "/Users/barshalamichhane/Downloads/Pre-recorded_"+Level  # change to your folder
    os.makedirs(base_folder, exist_ok=True)


    # Chrome options for automatic PDF download
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    prefs = {
        "download.default_directory": base_folder,   # downloads go here
        "download.prompt_for_download": False,       # don't ask
        "plugins.always_open_pdf_externally": True   # don't open PDFs in browser
    }
    options.add_experimental_option("prefs", prefs)

    # ---------------- Launch Chrome ----------------
    service = Service(chrome_driver_path)
    driver = webdriver.Chrome(service=service, options=options)
    wait = WebDriverWait(driver, 10)

    # ---------------- Open Main Page ----------------
    driver.get(input_url)
    time.sleep(50)

    # ---------------- Find all lesson links ----------------
    pre_a1_section = driver.find_element(By.XPATH, f"//h2[contains(text(),'Pre-recorded {Level}')]/following-sibling::div")
    lesson_links = pre_a1_section.find_elements(By.TAG_NAME, "a")

    print(f"Found {len(lesson_links)} lessons")


    # def wait_for_download(folder, timeout=10):
    #     end_time = time.time() + timeout
    #     while time.time() < end_time:
    #         files = os.listdir(folder)
    #         if files and not any(f.endswith(".crdownload") for f in files):
    #             return True
    #         time.sleep(0.5)
    #     return False

    def wait_for_new_file(folder, existing_files, timeout):
        end_time = time.time() + timeout
        while time.time() < end_time:
            current_files = set(os.listdir(folder))
            new_files = current_files - existing_files
            #### To check whether any file is still downloading. Ignore if incomplete download within the timeout
            pdfs = {f for f in new_files if f.endswith(".pdf")}
            temp = any(f.endswith(".crdownload") for f in current_files)

            if pdfs and not temp:
                return new_files
            time.sleep(0.5)
        return set()
    # def wait_for_new_file(folder, existing_files, timeout=15):
    #     end_time = time.time() + timeout
    #     while time.time() < end_time:
    #         current_files = set(os.listdir(folder))
    #         new_files = current_files - existing_files
            
            
    #         if new_files :
    #             return new_files
    #         time.sleep(0.5)
    #     return set()

    def close_tab(sel_driver, main_tab):
        if len(sel_driver.window_handles) > 1:
            sel_driver.close()
            sel_driver.switch_to.window(main_tab)

    # ---------------- Loop through each lesson ----------------
    for lesson in lesson_links:
        lesson_url = lesson.get_attribute("href")
        if not lesson_url:
            continue  # skip videos/modal links

        # Open lesson in new tab
        driver.execute_script("window.open(arguments[0]);", lesson_url)
        driver.switch_to.window(driver.window_handles[-1])
        time.sleep(10)

        # Get lesson name from <h2>
        h2_text = driver.find_element(By.TAG_NAME, "h2").text
        match = re.search(r"\((.*?) - Online Courses\)", h2_text)
        #match = re.search(r"(L-\d+)", h2_text)
        lesson_name = match.group(1) if match else "Unknown_Lesson"
        # Sanitize lesson name to remove invalid characters
        lesson_name = re.sub(r'[\/\\\:\*\?"<>\|]', '_', lesson_name)


        # Create folder for this lesson
        lesson_folder = os.path.join(base_folder, lesson_name)
        os.makedirs(lesson_folder, exist_ok=True)

        # ---------------- Find all PDF links ----------------
        pdf_links = driver.find_elements(By.XPATH, "//a[contains(@href,'.pdf')]")

        for pdf in pdf_links:
            try:
                # Record current files in download folder
                existing_files = set(os.listdir(base_folder))

                wait.until(EC.element_to_be_clickable(pdf))

                # Click PDF to download
                #pdf.click()
                driver.execute_script("arguments[0].click();", pdf)

                

                # Find the new file
                new_files = wait_for_new_file(base_folder, existing_files, timeout=30)

                if not new_files:
                    print(f"⚠️ No pdf detected for {lesson_name}, skipping")
                    #close_tab(driver, driver.window_handles[-1])
                    continue

                # if not wait_for_download(base_folder, timeout=30):
                #     print("⚠️ Download did not finish, skipping")
                #     close_tab(driver, driver.window_handles[-1])
                #     continue
                for downloaded_file in new_files:
                    #downloaded_file = downloaded.pop() ## if you only
                # Move it to lesson folder
                    shutil.move(os.path.join(base_folder, downloaded_file),
                            os.path.join(lesson_folder, downloaded_file))
                    print(f"Downloaded {downloaded_file} in {lesson_name}")

            except Exception as e:
                print(f"Error downloading PDF in {lesson_name}: {e}")

        # Close lesson tab and switch back
        close_tab(driver, driver.window_handles[0])
        ##if len(driver.window_handles) > 1:
            ##driver.close()
            ##driver.switch_to.window(driver.window_handles[0])

    # ---------------- Cleanup ----------------
    driver.quit()
    print("All downloads completed!")
