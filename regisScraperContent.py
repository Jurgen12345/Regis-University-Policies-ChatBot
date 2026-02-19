import pandas as pd
import numpy as np
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import selenium
import os, tempfile
import traceback



class RegisTextScraper:


    chromeDriverPath = os.path.join(os.getcwd(), "chromedriver")

    def __init__(self):
        driver = self.initializeDriver()
        intial_data = pd.read_csv("Policies-Data-Title-and-Link.csv", index_col = False)
        section_keywords = ["A. Purpose","B. Scope","C. Definitions","D. Policy"]
        section_keywords_switch = ["A. Purpose","B. Scope","C. Policy","D. Definitions"]
        linkLength = intial_data.shape[0] -2
        counter = 0
        textData = []
        faultyDocuments = []
        while counter < linkLength:
            try:
                driver.get(url = intial_data.loc[counter, "policy-link"])
                #driver.get(url = "https://www.regis.edu/policies/catholic-workers-tuition-discount")
                mainContainer = driver.find_element(By.XPATH, "//section[@class = 'main__full']")
                contains_c_policy = "C. Policy" in mainContainer.text or "C. The Policy" in mainContainer.text
                contains_d_policy = "D. Policy" in mainContainer.text or "D. The Policy" in mainContainer.text
                title = driver.find_element(By.XPATH, "//h1")
                print(f"Policy Link : {intial_data.loc[counter, "policy-link"]}")
                print(f"contains c policy: {str(contains_c_policy).upper()}")
                print(f"contains d policy : {str(contains_d_policy).upper()}")
                message = ""
                for index in range(len(section_keywords)):
                    inloopCounter = 0
                    placeholder = {
                        "doc_id":None,
                        "chunk_id":None,
                        "text": None,
                        "date-adopted":None,
                        "date-revised": None,
                        "policy-link":intial_data.loc[counter, "policy-link"]
                    }
                    if contains_c_policy:
                        try:
                            doc_id = title.text.replace(" ","_").lower()
                            placeholder["doc_id"] = doc_id
                            chunk_id = f"{title.text.replace(" ","_").lower()}:{section_keywords_switch[index].replace(" ","_").lower()[3:]}:{inloopCounter}"
                            placeholder["chunk_id"] = chunk_id
                            try:
                                text = mainContainer.text[mainContainer.text.index(section_keywords_switch[index])+len(section_keywords_switch[index]):].split(section_keywords_switch[index+1])[0]
                                placeholder["text"] = text
                                print("Success On Substring")
                                
                            except ValueError:
                                print("ERROR ON SUBSTRING. trying again!")
                                try:
                                    text = mainContainer.text[mainContainer.text.index("C. The Policy")+len("C. The Policy"):].split(section_keywords_switch[index+1])[0]
                                    placeholder["text"] = text
                                    print("Success on retry!")
                                except ValueError:
                                    faultyDocuments.append({
                                        "chunk_id":title.text.replace(" ","_").lower(),
                                        "policy-link":intial_data.loc[counter, "policy-link"],
                                        "error-message":traceback.format_exc()
                                    })
                                    print(f"Could not do it in retry neither! Link : {intial_data.loc[counter,"policy-link"]}")
                            
                            try:
                                date_adopted = mainContainer.text[mainContainer.text.index("Date Adopted:") + len("Date Adopted:"):mainContainer.text.index("Date Adopted:") + len("Date Adopted:") + 11]
                                placeholder["date-adopted"] = date_adopted
                                print("Success on date adopted")
                            except ValueError:
                                print("There was no date-adopted. Searching for date revised")

                            try:
                                date_revised=mainContainer.text[mainContainer.text.index("Date Revised:") + len("Date Revised:"):mainContainer.text.index("Date Revised:") + len("Date Revised:") + 11]
                                placeholder["date-revised"] = date_revised
                                print("Success on date revised")
                            except ValueError:
                                print("There is not date-revised") 
                        except IndexError:
                            try:
                                text=mainContainer.text[mainContainer.text.index(section_keywords_switch[index])+len(section_keywords_switch[index]):]
                                placeholder["text"] = text
                                print("Success on substring")
                            except ValueError:
                                print("ERROR ON SUBSTRING. Trying again!")
                                try:
                                    text = mainContainer.text[mainContainer.text.index("C. The Policy")+len("C. The Policy"):]
                                    placeholder["text"] = text
                                    print("Success on retry!")
                                except ValueError:
                                    faultyDocuments.append({
                                        "chunk_id":title.text.replace(" ","_").lower(),
                                        "policy-link":intial_data.loc[counter, "policy-link"],
                                        "error-message":traceback.format_exc()
                                    })
                                    print(f"Could not do it in retry neither! Link : {intial_data.loc[counter,"policy-title"]}")
                            try:
                                date_adopted = mainContainer.text[mainContainer.text.index("Date Adopted:") + len("Date Adopted:"):mainContainer.text.index("Date Adopted:") + len("Date Adopted:") + 11]
                                placeholder["date-adopted"] = date_adopted
                                print("Success on date adopted")
                            except ValueError:
                                print("There was no date-adopted. Searching for date revised")
                            try:
                                date_revised = mainContainer.text[mainContainer.text.index("Date Revised:") + len("Date Revised:"):mainContainer.text.index("Date Revised:") + len("Date Revised:") + 11]
                                placeholder["date-revised"] = date_revised
                                print("Success on date revised")
                            except ValueError:
                                print("There is not date-revised") 
                        textData.append(placeholder)
                    elif contains_d_policy:
                        try:
                            doc_id = title.text.replace(" ","_").lower()
                            placeholder["doc_id"] = doc_id
                            chunk_id = f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}:{inloopCounter}"
                            placeholder["chunk_id"] = chunk_id
                            try:
                                text = mainContainer.text[mainContainer.text.index(section_keywords[index])+len(section_keywords[index]):].split(section_keywords[index+1])[0]
                                placeholder["text"] = text
                                print("Success On Substring")
                            except ValueError:
                                print("ERROR on SUBSTRING! Trying again!")
                                try:
                                    text = mainContainer.text[mainContainer.text.index("D. The Policy")+len("D. The Policy"):].split(section_keywords[index+1])[0]
                                    placeholder["text"] = text
                                    print("Success on retry!")
                                except ValueError:
                                    faultyDocuments.append({
                                        "chunk_id":title.text.replace(" ","_").lower(),
                                        "policy-link":intial_data.loc[counter, "policy-link"],
                                        "error-message":traceback.format_exc()
                                    })
                                    print(f"Could not do it in retry neither! Link : {intial_data.loc[counter,"policy-link"]}")
                        
                            try:
                                date_adopted = mainContainer.text[mainContainer.text.index("Date Adopted:") + len("Date Adopted:"):mainContainer.text.index("Date Adopted:") + len("Date Adopted:") + 11]
                                placeholder["date-adopted"] = date_adopted
                                print("Success on date adopted")
                            except ValueError:
                                print("There was no date-adopted. Searching for date revised")
                            try:
                                date_revised = mainContainer.text[mainContainer.text.index("Date Revised:") + len("Date Revised:"):mainContainer.text.index("Date Revised:") + len("Date Revised:") + 11]
                                placeholder["date-revised"] = date_revised
                                print("Success on date revised")
                            except ValueError:
                                print("There is not date-revised") 

                        except IndexError:
                            try:
                                text = mainContainer.text[mainContainer.text.index(section_keywords[index])+len(section_keywords[index]):]
                                placeholder["text"] = text
                                print("Success on substring")
                            except ValueError:
                                print("ERROR ON SUBSTRING! Retrying again!")
                                try:
                                    text = mainContainer.text[mainContainer.text.index("D. The Policy")+len("D. The Policy"):]
                                    placeholder["text"] = text
                                except ValueError:
                                    faultyDocuments.append({
                                        "chunk_id":title.text.replace(" ","_").lower(),
                                        "policy-link":intial_data.loc[counter, "policy-link"],
                                        "error-message":traceback.format_exc()
                                    })
                                    print(f"Could not do it in retry neither! Link : {intial_data.loc[counter, "policy-link"]}")
                            try:
                                date_adopted = mainContainer.text[mainContainer.text.index("Date Adopted:") + len("Date Adopted:"):mainContainer.text.index("Date Adopted:") + len("Date Adopted:") + 11]
                                placeholder["date-adopted"] = date_adopted
                                print("Success on date adopted")
                            except ValueError:
                                print("There was no date-adopted. Searching for date revised")

                            try:
                                date_revised = mainContainer.text[mainContainer.text.index("Date Revised:") + len("Date Revised:"):mainContainer.text.index("Date Revised:") + len("Date Revised:") + 11]
                                placeholder["date-revised"] = date_revised
                                print("Success on date revised")
                            except ValueError:
                                print("There is not date-revised")
                        textData.append(placeholder)
                    else:
                        pass
                    inloopCounter+=1
                counter +=1
            
            except selenium.common.exceptions.NoSuchElementException:
                print("Selenium error")

        print(textData)
        text_data_frame = pd.DataFrame(textData)
        faulty_data_frame = pd.DataFrame(faultyDocuments)
        text_data_frame.to_csv("Policies-Data-Text-V2.csv", index=False)
        faulty_data_frame.to_csv("Policies-Faulty-Text-V2.csv", index = False)
        driver.quit()


    def initializeDriver(self):
        service, options = self.intializeServiceAndOptions()
        return webdriver.Chrome(service=service, options=options) 

    def intializeServiceAndOptions(self):
        service = Service(executable_path = self.chromeDriverPath)
        options = Options()
        options.binary_location = "/usr/bin/google-chrome"
        options.add_argument("--headless=new")
        options.add_argument("--ozone-platform=headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--remote-debugging-port=0")
        options.add_argument("--window-size=1920,1080")
        profile_dir = tempfile.mkdtemp(prefix="chrome-profile-")
        options.add_argument(f"--user-data-dir={profile_dir}")
        options.add_argument("--disk-cache-dir=/tmp/chrome-cache")
        options.add_argument("--crash-dumps-dir=/tmp")
        return service, options


if __name__ == "__main__":
    textScraper = RegisTextScraper()