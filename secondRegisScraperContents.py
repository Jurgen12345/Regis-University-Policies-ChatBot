import pandas as pd
import numpy as np
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import selenium
import os, tempfile



class RegisTextScraperV2:


    chromeDriverPath = os.path.join(os.getcwd(), "chromedriver")

    def __init__(self):
        driver = self.initializeDriver()
        #intial_data = pd.read_csv("Policies-Data-Title-and-Link.csv", index_col = False)
        
        section_keywords = ["A. Purpose","B. Scope","C. Definitions","D. Policy","F. End Notes"]
        section_keywords_alternative = ["A.     Purpose","B.     Scope","C.     Definitions","D.     Policy","F.     End Notes"]
        data_keywords = ["Date Adopted:","Date Revised:"]



        counter = 0
        textData = []
        driver.get(url ="https://www.regis.edu/policies/academic-integrity")
        try:
            mainContainer = driver.find_element(By.XPATH, "//section[@class = 'main__full']")
            title = driver.find_element(By.XPATH, "//h1")
            for index in range(len(section_keywords)):
                try:
                        textData.append({
                            "doc_id": title.text.replace(" ","_").lower(),
                            "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                            "text":mainContainer.text[mainContainer.text.index(section_keywords[index])+len(section_keywords[index]):].split(section_keywords[index+1])[0],
                            "date-adopted":mainContainer.text[mainContainer.text.index("Date Adopted:") + len("Date Adopted:"):mainContainer.text.index("Date Adopted:") + len("Date Adopted:") + 11],
                            "date-revised":mainContainer.text[mainContainer.text.index("Date Revised:") + len("Date Revised:"):mainContainer.text.index("Date Revised:") + len("Date Revised:") + 11]

                        })
                        
                except IndexError:
                        textData.append({
                            "doc_id": title.text.replace(" ","_").lower(),
                            "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                            "text":mainContainer.text[mainContainer.text.index(section_keywords[index])+len(section_keywords[index]):],
                            "date-adopted":mainContainer.text[mainContainer.text.index("Date Adopted:") + len("Date Adopted:"):mainContainer.text.index("Date Adopted:") + len("Date Adopted:") + 11],
                            "date-revised":mainContainer.text[mainContainer.text.index("Date Revised:") + len("Date Revised:"):mainContainer.text.index("Date Revised:") + len("Date Revised:") + 11],
                        })
            print(f"Successfuly finished article !!")
            
        except selenium.common.exceptions.NoSuchElementException:
            pass

        print(textData)
        text_data_frame = pd.DataFrame(textData)
        text_data_frame.to_csv("Policies-Data-Text.csv", index=False)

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
    textScraper = RegisTextScraperV2()