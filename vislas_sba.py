import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file into a pandas DataFrame
df = pd.read_csv('woocommerce-product-export.csv')
# Display the first few rows of the DataFrame
print("DataFrame loaded successfully!")
print(df.head())
print("\nDataFrame Info:")
print(df.info())
print("\nSummary Statistics:")
print(df.describe())
print("\nFirst 5 rows: ")
print(df.head().to_string(index=False))
print("\nLast 5 rows: ")
print(df.tail().to_string(index=False))
print("\nTotal_profit and month_number columns: ")
print(df[["total_profit", "month_number"]].to_string(index=False))
# Print all product sales data
print("\nAll Product Sales Data:")
print(df.to_string(index=False))
# Bar plot of total_profit by month_number
df.set_index('month_number')[['total_profit']].plot(kind="bar", width=0.8)
plt.xlabel("Month Number")
plt.ylabel("Total Profit")
plt.title("Company Profit by Month")
plt.xticks(range(1, 13))
plt.grid(True, linestyle='--', zorder=0)
plt.show()

print("\nLine plot of total_profit by month_number: ")
df.set_index('month_number')['total_profit'].plot(kind='line', linestyle=':', color='red', marker='o', markerfacecolor='black', linewidth=3, label='Total Profit')
plt.xlabel("Month number")
plt.ylabel("Total profit")
plt.title("Company profit per month")
plt.xticks(range(1, 13)) # Set x-ticks to show month numbers from 1 to 12
plt.legend(loc='lower right') # Add legend to the plot
plt.show()

# Multi-line plot for units sold per month for each product
products = ['facecream', 'facewash', 'toothpaste', 'bathingsoap', 'shampoo', 'moisturizer']
plt.figure(figsize=(12, 8))
for product in products: # Loop through each product and plot its sales data
    plt.plot(df['month_number'], df[product], marker='o', label=product, linewidth=2)
plt.xlabel('Month Number')
plt.ylabel('Units Sold')
plt.title('Units Sold per Month for Each Product')
plt.xticks(range(1, 13))
plt.legend()
plt.grid(True, linestyle='--')
plt.show()

# Scatter plot for bathing soap sales data
plt.figure(figsize=(10, 6))
plt.scatter(df['month_number'], df['bathingsoap'], color='blue', s=50)
plt.xlabel('Month Number')
plt.ylabel('Bathing Soap Units Sold')
plt.title('Bathing Soap Sales Data')
plt.xticks(range(1, 13))
plt.grid(True, linestyle='--')
plt.show()

# Line Chart
# Dataset
date = ["25/12", "26/12", "27/12"]
temp = [8.5, 10.5, 6.8]
# Create line chart
plt.figure(figsize=(8, 6))
plt.plot(date, temp, marker='o', linestyle='-', color='blue', linewidth=2)
# Add labels and title
plt.xlabel('Date')
plt.ylabel('temperature')
plt.title('Date-wise Temperature')
plt.grid(True, linestyle='--', alpha=0.7)
plt.show()

# Height vs Weight line chart
height = [121.9, 124.5, 129.5, 134.6, 139.7, 147.3, 152.4, 157.5, 162.6]
weight = [19.7, 21.3, 23.5, 25.9, 28.5, 32.1, 35.7, 39.6, 43.2]
plt.figure(figsize=(8, 6))
plt.plot(weight, height, linestyle='-.', color='green', marker='o', markersize=10, markerfacecolor='green', label='Height vs Weight')
plt.xlabel('Weight in kg')
plt.ylabel('Height in cm')
plt.title('Average weight with respect to average height')
plt.legend(loc='lower right')
plt.grid(True, linestyle='--')
plt.show()
