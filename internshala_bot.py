from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# --- 1. SETUP ---
print("STARTING")
driver = webdriver.Chrome()
driver.maximize_window()

try:
   #for login
    print("Login page par ja rahe hain...")
    driver.get("https://internshala.com/login/user")
    time.sleep(4) # Page aane ka wait

    # give your email And pass
    driver.find_element(By.ID, "email").send_keys("ajaysingh152003@gmail.com")
    driver.find_element(By.ID, "password").send_keys("9120645660@Ajay")

    
    driver.find_element(By.ID, "login_submit").click()
    print("Login button click ho gaya!")

    # for cpacha
    print("Agar Captcha test aaye toh manually solve kijiye...")
    time.sleep(15) 

    # internship page type according to your preference in url
    print("Python Internships page load ho raha hai...")
    driver.get("https://internshala.com/internships/python-internship/")
    time.sleep(5)

    # applying
    cards = driver.find_elements(By.CLASS_NAME, "individual_internship")
    main_page = driver.current_window_handle # Ye humara main tab hai
    
    print(f"Total {len(cards)} internships mili hain. Chalo apply karein!")


    for i in range(1, len(cards)):
        try:
            print(f"\n---> Job {i+1} ke liye apply kar rahe hain...")
            
            
            cards = driver.find_elements(By.CLASS_NAME, "individual_internship")
            
            if i >= len(cards):
                break 
                
            
            cards[i].click()
            time.sleep(4) 

            
            tabs = driver.window_handles
            if len(tabs) > 1:
                driver.switch_to.window(tabs[1]) 
                time.sleep(4) 
            
            
            try:
                driver.find_element(By.ID, "apply_now_button").click()
                print("   - 'Apply Now' click kiya (ID se)")
            except:
                # by xpath by chance id doesnt
                driver.find_element(By.XPATH, "//*[contains(text(), 'Apply now')]").click()
                print("   - 'Apply Now' click kiya (Text se)")
                
            time.sleep(3)
            
            # for proceed ot application
            try:
                # 3 finding proceed to application
                try:
                    proceed_btn = driver.find_element(By.ID, "continue_button")
                except:
                    try:
                        proceed_btn = driver.find_element(By.ID, "application_button")
                    except:
                        proceed_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Proceed')]")
                
                # button finding
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", proceed_btn)
                time.sleep(1) 
                proceed_btn.click()
                print("   - 'Proceed' button click kiya")
                time.sleep(3) 
            except:
                pass

            
            # COVER LETTER 
           
            try:
               
                box = driver.find_element(By.TAG_NAME, "textarea")
                if box.is_displayed():
                    box.clear()
                    box.send_keys("your cover letter")
                    print("   - Cover letter bhar diya!")
            except:
                print("   - didn't find cover letter")

            
            try:
                submit_btn = driver.find_element(By.ID, "submit")
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
                time.sleep(1)
                submit_btn.click()
                print(f"   - Job {i+1} Successfully Applied!")
                time.sleep(3) 
            except Exception as e:
                print(f"   - Submit button nahi mila ya dab nahi paya. Error: {e}")
            
            # back to main page
            tabs = driver.window_handles
            if len(tabs) > 1:
                driver.close() 
                driver.switch_to.window(main_page) #
            else:
                driver.back() 
                
            time.sleep(3) 

        except Exception as e:
            
            print(f" Job {i+1} mein koi gadbadi aayi. Skip kar rahe hain... (Error: {e})")
            
            
            tabs = driver.window_handles
            if len(tabs) > 1:
                driver.close()
                driver.switch_to.window(main_page)
            else:
                driver.get("https://internshala.com/internships/python-internship/")
            time.sleep(4)
            continue 

finally:
    print("\n Sctpt is closing...")
    driver.quit() 