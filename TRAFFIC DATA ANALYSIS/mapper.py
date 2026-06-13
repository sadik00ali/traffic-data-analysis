import pandas    as pd

# Load dataset
data = pd.read_csv("traffic_data.csv")

# Convert time column
data['time'] = pd.to_datetime(data['time'])

# Extract hour (Map step)
data['hour'] = data['time'].dt.hour

# Reduce step (grouping like MapReduce)
traffic_analysis = data.groupby('hour')['vehicle_count'].sum()

# Print result
print("\n🚦 Traffic Analysis (Peak Hours):\n")
print(traffic_analysis)

# Find peak hour
peak_hour = traffic_analysis.idxmax()
print(f"\n🔥 Peak Traffic Hour: {peak_hour}:00")