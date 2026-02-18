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
        
        section_keywords = ["A. Purpose","B. Scope","C. Definitions","D. Policy","F. End Notes"]
        section_keywords_alternative = ["A.     Purpose","B.     Scope","C.     Definitions","D.     Policy","F.     End Notes"]
        data_keywords = ["Date Adopted:","Date Revised:"]



        linkLength = intial_data.shape[0] -2
        counter = 0
        textData = []
        faultyDocuments = []
        while counter < linkLength:
            driver.get(url = intial_data.loc[counter, "policy-link"])
            try:
                mainContainer = driver.find_element(By.XPATH, "//section[@class = 'main__full']")
                title = driver.find_element(By.XPATH, "//h1")
                print(f"Policy Link : {intial_data.loc[counter, "policy-link"]}")
                for index in range(len(section_keywords)):
                    message = ""
                    try:
                        try:
                            textData.append({
                                "doc_id": title.text.replace(" ","_").lower(),
                                "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                                "text":mainContainer.text[mainContainer.text.index(section_keywords[index])+len(section_keywords[index]):].split(section_keywords[index+1])[0],
                                "date-adopted":mainContainer.text[mainContainer.text.index("Date Adopted:") + len("Date Adopted:"):mainContainer.text.index("Date Adopted:") + len("Date Adopted:") + 11],
                                "date-revised":mainContainer.text[mainContainer.text.index("Date Revised:") + len("Date Revised:"):mainContainer.text.index("Date Revised:") + len("Date Revised:") + 11]

                            })

                            message = f"Successfully finished extractign the article with doc_id :{title.text.replace(" ","_").lower()}"
                        except ValueError as valerr:
                            # textData.append({
                            #     "chunk_id_":section_keywords[index].replace(" ","_").lower()[3:],
                            #     "text":mainContainer.text[mainContainer.text.index(section_keywords_alternative[index])+len(section_keywords_alternative[index]):].split(section_keywords_alternative[index+1])[0],
                            #     "date-adopted":mainContainer.text[mainContainer.text.index("Date Adopted:") + len("Date Adopted:"):mainContainer.text.index("Date Adopted:") + len("Date Adopted:") + 11],
                            #     "date-revised":mainContainer.text[mainContainer.text.index("Date Revised:") + len("Date Revised:"):mainContainer.text.index("Date Revised:") + len("Date Revised:") + 11]

                            # })
                            if "date-adopted" in str(traceback.format_exc()):
                                try:
                                    textData.append({
                                    "doc_id": title.text.replace(" ","_").lower(),
                                    "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                                    "text":mainContainer.text[mainContainer.text.index(section_keywords[index])+len(section_keywords[index]):].split(section_keywords[index+1])[0],
                                    "date-revised":mainContainer.text[mainContainer.text.index("Date Revised:") + len("Date Revised:"):mainContainer.text.index("Date Revised:") + len("Date Revised:") + 11]
                                })

                                    message = f"Successfully finished extractign the article with doc_id :{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}"
                                except:
                                    faultyDocuments.append({
                                    "doc_id": title.text.replace(" ","_").lower(),
                                    "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                                    "policy-link": intial_data.loc[counter, "policy-link"],
                                    "error-value":traceback.format_exc() 
                                })

                                    message=f"There was a problem with the article with doc_id {title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}. Going to the bad dataset!!"
                                 
                            elif "date-revised" in str(traceback.format_exc()):
                                try:
                                    textData.append({
                                    "doc_id": title.text.replace(" ","_").lower(),
                                    "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                                    "text":mainContainer.text[mainContainer.text.index(section_keywords[index])+len(section_keywords[index]):],
                                    "date-adopted":mainContainer.text[mainContainer.text.index("Date Adopted:") + len("Date Adopted:"):mainContainer.text.index("Date Adopted:") + len("Date Adopted:") + 11]
                                })
                                    message = f"Successfully finished extractign the article with doc_id :{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}"
                                except ValueError as valerr:
                                    faultyDocuments.append({
                                    "doc_id": title.text.replace(" ","_").lower(),
                                    "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                                    "policy-link": intial_data.loc[counter, "policy-link"],
                                    "error-value": traceback.format_exc() 
                                })
                                    message=f"There was a problem with the article with doc_id {title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}. Going to the bad dataset!!"  

                            else:
                                faultyDocuments.append({
                                    "doc_id": title.text.replace(" ","_").lower(),
                                    "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                                    "policy-link": intial_data.loc[counter, "policy-link"],
                                    "error-value":traceback.format_exc() 
                                })

                                message=f"There was a problem with the article with doc_id {title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}. Going to the bad dataset!!"
                                
                    except IndexError:
                        try:
                            textData.append({
                                "doc_id": title.text.replace(" ","_").lower(),
                                "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                                "text":mainContainer.text[mainContainer.text.index(section_keywords[index])+len(section_keywords[index]):],
                                "date-adopted":mainContainer.text[mainContainer.text.index("Date Adopted:") + len("Date Adopted:"):mainContainer.text.index("Date Adopted:") + len("Date Adopted:") + 11],
                                "date-revised":mainContainer.text[mainContainer.text.index("Date Revised:") + len("Date Revised:"):mainContainer.text.index("Date Revised:") + len("Date Revised:") + 11]
                            })

                            message = f"Successfully finished extractign the article with doc_id :{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}"
                        except ValueError as valerr:
                            # textData.append({
                            #     "chunk_id":section_keywords[index].replace(" ","_").lower()[3:],
                            #     "text":mainContainer.text[mainContainer.text.index(section_keywords_alternative[index])+len(section_keywords_alternative[index]):],
                            #     "date-adopted":mainContainer.text[mainContainer.text.index("Date Adopted:") + len("Date Adopted:"):mainContainer.text.index("Date Adopted:") + len("Date Adopted:") + 11],
                            #     "date-revised":mainContainer.text[mainContainer.text.index("Date Revised:") + len("Date Revised:"):mainContainer.text.index("Date Revised:") + len("Date Revised:") + 11],
                            # })
                            if "date-adopted" in str(traceback.format_exc()):
                                try:
                                    textData.append({
                                    "doc_id": title.text.replace(" ","_").lower(),
                                    "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                                    "text":mainContainer.text[mainContainer.text.index(section_keywords[index])+len(section_keywords[index]):],
                                    "date-revised":mainContainer.text[mainContainer.text.index("Date Revised:") + len("Date Revised:"):mainContainer.text.index("Date Revised:") + len("Date Revised:") + 11]
                                })
                                    message = f"Successfully finished extractign the article with doc_id :{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}"
                                except ValueError as valerr:
                                    faultyDocuments.append({
                                    "doc_id": title.text.replace(" ","_").lower(),
                                    "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                                    "policy-link": intial_data.loc[counter, "policy-link"],
                                    "error-value": traceback.format_exc() 
                                })
                                    message=f"There was a problem with the article with doc_id {title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}. Going to the bad dataset!!"
                            elif "date-revised" in str(traceback.format_exc()):
                                try:
                                    textData.append({
                                    "doc_id": title.text.replace(" ","_").lower(),
                                    "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                                    "text":mainContainer.text[mainContainer.text.index(section_keywords[index])+len(section_keywords[index]):],
                                    "date-adopted":mainContainer.text[mainContainer.text.index("Date Adopted:") + len("Date Adopted:"):mainContainer.text.index("Date Adopted:") + len("Date Adopted:") + 11]
                                })
                                    message = f"Successfully finished extractign the article with doc_id :{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}"
                                except ValueError as valerr:
                                    faultyDocuments.append({
                                    "doc_id": title.text.replace(" ","_").lower(),
                                    "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                                    "policy-link": intial_data.loc[counter, "policy-link"],
                                    "error-value": traceback.format_exc() 
                                })
                                    message=f"There was a problem with the article with doc_id {title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}. Going to the bad dataset!!"                                

                            else:
                                faultyDocuments.append({
                                    "doc_id": title.text.replace(" ","_").lower(),
                                    "chunk_id":f"{title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}",
                                    "policy-link": intial_data.loc[counter, "policy-link"],
                                    "error-value": traceback.format_exc() 
                                })
                                message=f"There was a problem with the article with doc_id {title.text.replace(" ","_").lower()}:{section_keywords[index].replace(" ","_").lower()[3:]}. Going to the bad dataset!!"
                    print(message)
                counter +=1
                
            except selenium.common.exceptions.NoSuchElementException:
                pass

        print(textData)
        text_data_frame = pd.DataFrame(textData)
        faulty_data_frame = pd.DataFrame(faultyDocuments)
        text_data_frame.to_csv("Policies-Data-Text.csv", index=False)
        faulty_data_frame.to_csv("Policies-Faulty-Text.csv", index = False)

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