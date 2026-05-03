import csv
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--headless')
dr = webdriver.Chrome(options=options)

url = "https://www.millet.com/fr_fr/femme/chaussures.html"
dr.get(url)

time.sleep(10)

try:
    cookie_button = dr.find_element(By.XPATH, "//*[@id='onetrust-accept-btn-handler']")
    cookie_button.click()
except:
    pass

time.sleep(5)

xpath_liste = "/html/body/div[1]/main/div[3]/article/div/div/section/div[2]/div[2]/div[3]/div[2]/div/ul/li/a/div[4]/span[1]"
elements = dr.find_elements(By.XPATH, xpath_liste)

u = [["Nom du Produit"]]

for e in elements:
    nom = e.text.strip()
    if nom and len(nom) > 2:
        u.append([nom])

f = open("projet.csv", "w", encoding='utf-8')
writer = csv.writer(f, delimiter=",")
writer.writerows(u)
f.close()

dr.quit()