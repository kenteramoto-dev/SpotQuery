import pandas as pd

df = pd.read_csv("spots.csv")

df_new = {"SpotID" : [],
      "catagory" : [],
      "CityProvince" : [],
      "District" : [],
      "Contact" : [],
      "PriceRange" : [],
      "Rating" : [],
      "OpeningYear" : [],
      "Status" : []}
amount = int(input("Amount of places to add: "))
for i, box in df:
    for box in range(amount):
        print(f"#{amount + 1} {i}")
        df[box] = input("")
df = pd.concat([df, df_new], index = False)

df.to_csv("spots.csv", index = False)