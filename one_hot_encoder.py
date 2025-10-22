import pandas as pd
import numpy as np

some_data = pd.DataFrame(
    {
        "Order_ID": [101, 102, 103, 104, 105, 106, 107],
        "Color": ["Red", "Blue", "Green", "Red", "Blue", "Green", "Red"],
    }
)

all_colors = some_data["Color"].unique()
new_columns = ["Color_" + c for c in all_colors]
ohe_encoded_list = []
for i in some_data["Color"]:
    if i == "Red":
        ohe_encoded_list.append([1, 0, 0])
    elif i == "Green":
        ohe_encoded_list.append([0, 0, 1])
    else:
        ohe_encoded_list.append([0, 1, 0])
ohe_encoded_df = pd.DataFrame(ohe_encoded_list, columns=new_columns)
new_some_data = pd.concat([some_data, ohe_encoded_df], axis=1)
new_some_data = new_some_data.drop(columns=["Color"])


print(new_some_data)
