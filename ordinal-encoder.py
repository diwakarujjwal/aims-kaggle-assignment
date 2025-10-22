import pandas as pd
import numpy as np

some_data = pd.DataFrame(
    {
        "Order_ID": [101, 102, 103, 104, 105, 106],
        "Priority": ["medium", "high", "low", "high", "medium", "low"],
    }
)

ordinal_encoding = {"low": 0, "medium": 1, "high": 2}

some_data = pd.DataFrame(
    some_data["Priority"].map(ordinal_encoding), columns=["Priority"]
)


print(some_data)
