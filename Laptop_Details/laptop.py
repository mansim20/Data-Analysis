import pandas as pd
import requests
from bs4 import BeautifulSoup
url = "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops"
r=requests.get(url)
soup = BeautifulSoup(r.text, "lxml")

names= soup.find_all("a", class_ = "title")
product_name = []
for i in names:
    name=i.get("title").strip()
    product_name.append(name)
print(product_name)

prices=soup.find_all("h4", class_ ="price float-end card-title pull-right")
price_list = []
for i in prices:
    price=i.text.strip()
    price_list.append(price)
print(price_list)

description = soup.find_all("p", class_ = "description card-text")
des_list =[]
for i in description:
    descrip = i.text.strip()
    des_list.append(descrip)
print(des_list)

reviews=soup.find_all("p", class_ = "review-count float-end")
rev_list=[]
for i in reviews:
    review=i.text.strip()
    rev_list.append(review)
print(rev_list)

df=pd.DataFrame({"Product Name": product_name, "Prices" : price_list, "Description": des_list, "Reviews": rev_list})
print(df)

df.to_csv("Laptop_details.csv")
