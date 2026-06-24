import requests
import pandas as pd
import sqlite3


#indicator_name = "unemployment"

indicators = {
    "gdp": "NY.GDP.MKTP.CD",
    "population": "SP.POP.TOTL",
    "inflation": "FP.CPI.TOTL.ZG",
    "unemployment": "SL.UEM.TOTL.ZS"
}

master_data = []
conn = sqlite3.connect("data/worldbank.db")
for indicator_name in indicators:
    print(f"\nProcessing {indicator_name}")
    table_name = "india_" + indicator_name

    indicator_code = indicators[indicator_name]

    #url based on indicator code
    url = f"https://api.worldbank.org/v2/country/IND/indicator/{indicator_code}?format=json"



    response = requests.get(url)

    data = response.json()

    years = []
    indicator_values = []

    for record in data[1]:
        years.append(record['date'])
        indicator_values.append(record['value'])

    df = pd.DataFrame({
        'year': years,
        indicator_name : indicator_values
    })

    master_df = pd.DataFrame({
    "year": years,
    "indicator": indicator_name,
    "value": indicator_values
    })

    master_data.append(master_df)


    df = df.dropna()
    #print(df.shape)
    df["year"] = df["year"].astype(int)
    df[indicator_name] = df[indicator_name].astype(float)

    #print(df.dtypes)
    df.to_csv(
        f"data/india_{indicator_name}_clean.csv",
        index=False
    )

    #print("CSV saved successfully for table: " + str(table_name))

    df.to_sql(
        table_name,
        conn,
        if_exists="replace",
        index=False
    )

    query = f"""
    SELECT
        MAX({indicator_name}) AS max_value
    FROM {table_name}
    """

    result = pd.read_sql(query, conn)

    print(result)

    ##conn.close()

master_df = pd.concat(master_data, ignore_index=True)

master_df = master_df.dropna()

master_df.to_sql(
    "india_economic_indicators",
    conn,
    if_exists="replace",
    index=False
)

print("Master table created")

query = """
SELECT *
FROM india_economic_indicators
WHERE year = 2024
"""

result = pd.read_sql(query, conn)

print(result)
conn.close()