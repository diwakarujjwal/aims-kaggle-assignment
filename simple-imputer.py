import pandas as pd
import numpy as np

some_data = pd.DataFrame(
    {
        "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111],
        "prices": [
            10.5,
            np.nan,
            12.0,
            9.5,
            15.0,
            11.0,
            np.nan,
            13.5,
            14.0,
            np.nan,
            8.0,
        ],
    }
)
prices_median = some_data["prices"].median(skipna=True)
some_data["prices"].fillna(prices_median, inplace=True)

print(some_data)
