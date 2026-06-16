#Q10
import requests
import json

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )

        for user in users:
            print(user["name"])
            print(user["email"])
            print(user["phone"])

        with open("users.json","w") as f:
            json.dump(users,f,indent=4)

        print("Total Users:", len(users))

except Exception as e:
    print(e)
    
    
#Q11
import requests
from bs4 import BeautifulSoup
import json

response = requests.get(
    "http://quotes.toscrape.com"
)

soup = BeautifulSoup(
    response.text,
    "html.parser"
)

all_quotes = []

quotes = soup.find_all("div", class_="quote")

for q in quotes:
    quote = q.find("span", class_="text").text
    author = q.find("small", class_="author").text

    all_quotes.append({
        "quote": quote,
        "author": author
    })

    if author == "Albert Einstein":
        print(quote)

with open("quotes.json","w") as f:

print("Total Quotes:", len(all_quotes))