import pandas as pd
import matplotlib.pyplot as plt
import time

plt.ion()  # Turn on interactive mode

while True:
    try:
        # Load dataset
        data = pd.read_csv("traffic_data.csv")

        # Process data
        data['time'] = pd.to_datetime(data['time'])
        data['hour'] = data['time'].dt.hour

        traffic_analysis = data.groupby('hour')['vehicle_count'].sum()

        # Clear previous graph
        plt.clf()

        # Plot new graph
        traffic_analysis.plot()

        plt.title("Real-Time Traffic Analysis")
        plt.xlabel("Hour")
        plt.ylabel("Vehicle Count")


        plt.draw()
        plt.pause(2)  # refresh every 2 seconds

        print("\nUpdated Traffic Data:\n")
        print(traffic_analysis)

        time.sleep(2)

    except Exception as e:
        print("Error:", e)