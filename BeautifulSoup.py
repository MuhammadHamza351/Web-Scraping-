import requests
from bs4 import BeautifulSoup
import csv
import time

file = open("products.csv", "w", newline="", encoding="utf-8")
writer = csv.writer(file)

writer.writerow(["Title", "Price", "Description", "Availability"])

for page in range(1, 21):

    url = f"https://tiedex.co.uk/collections/all-products?page={page}"

    response = requests.get(url)

    if response.status_code != 200:
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    products = soup.find_all("div", class_="product-card")

    for product in products:

        title = "N/A"
        price = "N/A"
        description = "N/A"
        availability = "N/A"

        title_tag = product.find("a", class_="full-unstyled-link")

        if title_tag:
            title = title_tag.get_text(strip=True)
            product_url = "https://tiedex.co.uk" + title_tag["href"]
        else:
            product_url = ""

        price_tag = product.find("span", class_="price-item")

        if price_tag:
            price = price_tag.get_text(strip=True)

        if product_url != "":

            product_response = requests.get(product_url)

            if product_response.status_code == 200:

                product_soup = BeautifulSoup(product_response.text, "html.parser")

                desc = product_soup.find("div", class_="product__description")

                if desc:
                    description = desc.get_text(strip=True)

                stock = product_soup.find("span", class_="product__inventory")

                if stock:
                    availability = stock.get_text(strip=True)
                else:
                    availability = "In Stock"

        writer.writerow([title, price, description, availability])

        print(title)

        time.sleep(1)

file.close()

print("Done")