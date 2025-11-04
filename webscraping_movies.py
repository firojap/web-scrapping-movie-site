# Import all dependencies
import csv
import requests
from bs4 import BeautifulSoup
import pandas as pd
import sqlite3

# Target URL and other files
URL = "https://web.archive.org/web/20230902185655/https://en.everybodywiki.com/100_Most_Highly-Ranked_Films"
db_name = 'Movies.db'
table_name = 'Top_50'
csv_path = 'top_50_films.csv'
df = pd.DataFrame(columns=["Average Rank","Film","Year"])

count = 0

# Sending request and HTML parser
html_page = requests.get(URL).text
data = BeautifulSoup(html_page, 'html.parser')

# Find all top ranked films
tables = data.find_all('tbody')
rows = tables[0].find_all('tr')

# Iteration through loop
for row in rows:
    if count<50:
        col = row.find_all('td')
        if len(col)!=0:
            data_dict = {"Average Rank": col[0].contents[0],
                         "Film": col[1].contents[0],
                         "Year": col[2].contents[0]}
            df1 = pd.DataFrame(data_dict, index=[0])
            df = pd.concat([df,df1], ignore_index=True)
            count+=1
    else:
        break

#print(df)

# Save as CSV file
df.to_csv(csv_path)

# Save as database file
conn = sqlite3.connect(db_name)
df.to_sql(table_name, conn, if_exists='replace', index=False)
conn.close()