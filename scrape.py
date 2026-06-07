pip install beautifulsoup4

from bs4 import BeautifulSoup
import requests
import csv
html_doc = requests.get('https://www.worldometers.info/coronavirus/')
soup = BeautifulSoup(html_doc.content, 'html.parser')
table_content = soup.find("table")
table_head = table_content.find("thead")
table_body = table_content.find("tbody")
table_row = table_body.find_all('tr')
for data in table_row[8: ]:
    print(data.text)
    print("--------")
with open('covid_data.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    for row in table_row[8:]:
        cells = row.find_all('td')
        row_data = [cell.text.strip() for cell in cells]
        writer.writerow(row_data)
        print("Successfully saved data. Previewing content:")
with open('covid_data.csv', 'r', encoding='utf-8') as file:
    print(file.read())