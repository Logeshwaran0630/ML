import pandas as pd
import numpy as np

zones = ["TNAGAR", "VELACHERY", "GUINDY"]

data = []

for zone in zones:
    for i in range(200):  # 200 time points
        rainfall = np.random.randint(0, 120)
        temp = np.random.randint(25, 40)
        humidity = np.random.randint(40, 90)
        aqi = np.random.randint(50, 400)
        traffic = np.random.uniform(0.2, 1.0)
        workers = np.random.randint(20, 100)

        # Disruption logic
        score = (
            (rainfall / 100) * 0.4 +
            (aqi / 400) * 0.3 +
            traffic * 0.2 +
            (1 - workers / 100) * 0.1
        )

        disruption = 1 if score > 0.6 else 0

        data.append([
            zone, rainfall, temp, humidity,
            aqi, traffic, workers, disruption
        ])

df = pd.DataFrame(data, columns=[
    "zone", "rainfall", "temp", "humidity",
    "aqi", "traffic", "workers", "disruption"
])

df.to_csv("../data/dataset.csv", index=False)

print("Dataset created!")