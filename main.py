import content
from bs4 import BeautifulSoup
# import requests
# website ='https://subslikescript.com/movies'
# result = requests.get(website)
# content = result.text
# soup = BeautifulSoup(content,'html.parser')
# #print(soup.prettify())
# box = soup.find('article',class_='main-article')
#
#
# #when we store multiple links
# links=[]
# for link in box.find_all('a',href=True):
#     links.append(link['href'])
#     print(links)
# title= main_article.find('h1').get_text()
# full_script = main_article.find('div',class_='full-script').get_text()
# print(title)
import requests
from bs4 import BeautifulSoup

website = 'https://subslikescript.com/movies'
result = requests.get(website)
content = result.text
soup = BeautifulSoup(content, 'html.parser')
# print(soup.prettify())
box = soup.find('article', class_='main-article')
links = []
for link in box.find_all('a', href=True):
    links.append(link['href'])
print(links)
# title = box.find('h1').get_text()
# script = box.find('div', class_="full-script").get_text()
# print(title)
# print(script)







#import pandas as pd
#countries= ["pakistan","india","iran","turkey"]
#pupolation= ['222334','99887','766588','86798']
#country_dic= {'Countries':countries,'Papulation':pupolation}
#dt_countries= pd.DataFrame.from_dict(country_dic)
#dt_countries.to_csv('countries.csv', index=False)
#print(countries[-4])
#for country in countries:
#if country == "iran":
#print(country)
