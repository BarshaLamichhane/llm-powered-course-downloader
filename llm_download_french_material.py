from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
import os
import re
import shutil

from sympy import im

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

    ## for my case only A1 and A2 are supported
    if(level not in ["A1", "A2"] and pid not in [11, 14]):
        print("❌ Invalid level. Only A1 and A2 are supported.")
        return

    input_url = f"https://www.learnfrenchatzenith.com/topics/?pid={pid}"

    #input_url = "https://www.learnfrenchatzenith.com/topics/?pid=14"
    #Level = "A2"
    # ---------------- Configuration ----------------
    # ChromeDriver path
    chrome_driver_path = "/opt/homebrew/bin/chromedriver"  # change if needed

    # Base download folder
    #base_folder = f"/Users/barshalamichhane/Downloads/A2LLM Pre-recorded_{level}"
    base_folder = f"/Users/barshalamichhane/Documents/python-project/Molecular-prediction/Downloaded-course/A2 Pre-recorded_{level}"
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
    #service = Service(chrome_driver_path)
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    wait = WebDriverWait(driver, 10)

    # ---------------- Open Main Page ----------------
    driver.get(input_url)
    time.sleep(50)

    # ---------------- Find all lesson links ----------------
    pre_a1_section = driver.find_element(By.XPATH, f"//h2[contains(text(),'Pre-recorded {level}')]/following-sibling::div")
    lesson_links = pre_a1_section.find_elements(By.TAG_NAME, "a")

    print(f"Found {len(lesson_links)} lessons")
    count = 0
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
        #count += 1
        #if(count == 2):
            #break
    # ---------------- Cleanup ----------------
    driver.quit()
    print("All downloads completed!")


# ---------------- Loop through each lesson ----------------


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

def close_tab(sel_driver, main_tab):
    if len(sel_driver.window_handles) > 1:
        sel_driver.close()
        sel_driver.switch_to.window(main_tab)

def main_without_ai():
    while True:
        user_input = input("Enter course level to download (A1/A2) or 'q' to quit: ").strip().upper()
        if user_input == 'Q':
            print("Exiting the downloader.")
            break
        elif user_input == 'A1':
            download_zenith_pdf_materials("A1", 11)
        elif user_input == 'A2':
            download_zenith_pdf_materials("A2", 14)
        else:
            print("Invalid input. Please enter 'A1', 'A2', or 'q' to quit.")


def backup_main_langchain_openAI():
    # Implement backup logic here
    import os
    from openai import OpenAI

    from langchain.chat_models.openai import ChatOpenAI
    from langchain.agents import initialize_agent, AgentType
    from langchain.tools import BaseTool



    def parse_command_openAI(user_input):
        # Make sure you set your API key in environment variable
        # client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        """
        if you 
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        then you need to set the environment variable in your terminal like below
        bash or zsh:
        export OPENAI_API_KEY="your_api_key_here"
        """
        """
        Sends the user input to OpenAI to interpret the level.
        Returns level and pid
        """
        client = OpenAI(api_key="your_api_key_here")  # replace with your actual API key or use environment variable

        prompt = f"""

        You are a helpful assistant. The user will type a command like:
        "Download A1 PDFs from Zenith course" or "Get A2 PDFs".
        Extract the level (A1, A2, etc.) and the pid.
        Respond only in Python dict format: {{'level': LEVEL, 'pid': PID}}
        """
        response = client.chat.completions.create(
            model="gpt-5-mini",
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": user_input}
            ]
        )

        # Example AI response: "{'level':'A1','pid':'11'}"
        content = response.choices[0].message.content.strip()
        try:
            cmd_dict = eval(content)  # convert string dict to Python dict
            return cmd_dict['level'], cmd_dict['pid']
        except:
            return None, None
        
    # ---------------------- LangChain Tool ----------------------
    class FrenchDownloaderTool(BaseTool):
        name = "french_downloader"
        description = "Downloads PDFs from LearnFrenchAtZenith courses. Use level (A1/A2) and pid."

        def _run(self, command: str):
            try:
                # Extract level and PID from user command
                level_match = re.search(r"(A1|A2)", command, re.I)
                pid_match = re.search(r"(\d+)", command)
                if not level_match or not pid_match:
                    return "❌ Could not parse command. Use 'Download A1/A2 course with PID'"

                level = level_match.group(1).upper()
                pid = pid_match.group(1)
                download_zenith_pdf_materials(level, pid)
                return f"✅ Course {level} PID {pid} download completed."
            except Exception as e:
                return f"❌ Error: {str(e)}"

        async def _arun(self, command: str):
            raise NotImplementedError("Async not implemented")


    def main_langchain():
        chat = ChatOpenAI(model_name="gpt-4", temperature=0)
        tools = [FrenchDownloaderTool()]
        agent = initialize_agent(tools, chat, agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True)

        while True:
            user_input = input("Enter command to download course PDFs or 'q' to quit: ").strip()
            if user_input.lower() == 'q':
                break
            response = agent.run(user_input)
            print(response)

    def main_with_openai():
        while True:
            user_input = input("Enter command to download course PDFs or 'q' to quit: ").strip()
            if user_input.lower() == 'q':
                print("Exiting the downloader.")
                break
            level, pid = parse_command_openAI(user_input)
            if level and pid:
                print(f"Downloading {level} materials with pid {pid}...")
                download_zenith_pdf_materials(level, int(pid))
            else:
                print("Could not interpret command. Please try again.")

def main_googleAI():
    import os   
    import google.generativeai as genai
    from dotenv import load_dotenv
    import json
    import yaml
    # 1. Setup (It will look for GOOGLE_API_KEY in your env variables)
    load_dotenv()  # This reads the .env file
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError(f"GOOGLE_API_KEY not found in environment variables. {os.getcwd()}")  
    
    # 2. Configure the Google GenAI library

    genai.configure(api_key=api_key)
    print("✅ API Key loaded successfully from system!")

    def get_clean_command(user_input):
        """Uses Gemini to turn natural language into a clean dictionary."""
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        prompt1 = f"""
        Extract the French course level and product ID (PID) from this request: "{user_input}"
        Return JSON only with keys: "level" and "pid".
        If a value is missing, use null.
        """
        with open("prompts/prompts.yml", "r") as f:
            
            load_prompts = yaml.safe_load(f)
        raw_prompt = load_prompts['prompt3']
        prompts = raw_prompt.format(user_input=user_input)

        response = model.generate_content(
            prompts,
            generation_config={"response_mime_type": "application/json"}
        )
        
        return json.loads(response.text)

    # 4. Run the loop
    print("Welcome to Zenith Downloader. Type 'exit' to stop.")
    
    while True:
        user_req = input("What would you like to download? (e.g., 'Get B1 for pid 502')\n> ")
        
        if user_req.lower() in ['exit', 'quit', 'q']:
            break
            
        try:
            # AI interprets the message
            data = get_clean_command(user_req)
            action = data.get('action')
            level = data.get('level')
            pid = data.get('pid')
            reason = data.get('reason', '')
            print(f"Detected Level: {level}, PID: {pid}, Action: {action}")

            # Validation: Make sure the AI actually found the data
            if action == 'skip':
                print(f"Skipping download as per user request. Reason: {reason}")
                continue
            elif level and pid and action == "download":
                 download_zenith_pdf_materials(level, pid)
            else:
                print(f"Could not find all details. Detected Level: {level}, PID: {pid}")
                print("Please try again with more detail.")
                
        except Exception as e:
            print(f"An error occurred: {e}")

# ---------------- Run the downloader ----------------
if __name__ == "__main__":


    main_googleAI()
    # For A2 course
    #download_zenith_pdf_materials("A2", 14)
