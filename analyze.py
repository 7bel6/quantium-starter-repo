import csv
import os

# Define the input files and the output destination
input_files = [
    'data/daily_sales_data_0.csv',
    'data/daily_sales_data_1.csv',
    'data/daily_sales_data_2.csv'
]

output_file = 'formated_sales_data.csv'
TARGET_PRODUCT = "pink morsel"

def process_sales_data():
    with open(output_file, mode='w', newline='') as outfile:
        fieldnames = ['sales', 'date', 'region']
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()

        for file_path in input_files:
            with open(file_path, mode="r") as infile:
                reader = csv.DictReader(infile)
                for row in reader:
                    if row['product'].lower() == TARGET_PRODUCT:
                        price = float(row['price'].replace('$', ''))
                        quantity = int(row['quantity'])
                        sales = price * quantity

                        writer.writerow({
                            'sales': sales,
                            'date' : row['date'],
                            'region': row['region']
                        })

if __name__ == "__main__":
    process_sales_data()
    print("Done!")
