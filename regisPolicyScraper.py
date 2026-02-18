from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os, tempfile
import pandas as pd


class RegisPolicyScraperTitleLink:


    url = "https://www.regis.edu/policies/"
    chromeDriverPath = os.path.join(os.getcwd(), "chromedriver")
    def __init__(self):
        driver = self.initializeDriver()
        dataFrameRows = []
        driver.get(self.url)
        policyType= driver.find_elements(By.XPATH, "//section[@class='main__full']//h5")
        allLinks = driver.find_elements(By.XPATH, "//main[contains(@id,'twocolumn')]//a")
        for content in allLinks:
            try:
                title = content.text
                links = content.get_attribute("href")
                # print(f"title : {title}\nlink: {links}")
                # print(f"Type : {type(links)}")
                if links.split("/")[-1].split(".")[-1] != "pdf":
                    dataFrameRows.append({
                        "doc_id":title.replace(" ","_").lower(),
                        "policy-title":title,
                        "policy-link":links
                    })
            except AttributeError:
                pass
        data = pd.DataFrame(dataFrameRows) 
        data["policy-type"] = None
        data.loc[0:23, "policy-type"] = policyType[0].text
        data.loc[24:25, "policy-type"] = policyType[1].text
        data.loc[26:28, "policy-type"] = policyType[2].text
        data.loc[29:48, "policy-type"] = policyType[3].text
        data.loc[49:53, "policy-type"] = policyType[4].text
        data.loc[54:60, "policy-type"] = policyType[5].text
        data.loc[61:67, "policy-type"] = policyType[6].text
        data.loc[68:77, "policy-type"] = policyType[7].text
        data.loc[78:79,  "policy-type"] = policyType[8].text
        data.loc[80:87, "policy-type"] = policyType[9].text


        print(data.head(88))
        data.to_csv("Policies-Data-Title-and-Link.csv", index=False)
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
    regisScrapper = RegisPolicyScraperTitleLink()



