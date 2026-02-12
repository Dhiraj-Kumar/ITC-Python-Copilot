def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

# Write a code for converting json data to csv format
import json
import csv
def json_to_csv(json_file, csv_file):
    with open(json_file, 'r') as f:
        data = json.load(f)

    with open(csv_file, 'w', newline='') as f:
        writer = csv.writer(f)
        # Write the header
        writer.writerow(data[0].keys())
        # Write the data
        for item in data:
            writer.writerow(item.values())

if __name__ == "__main__":
    number = 5
    print(f"The factorial of {number} is {factorial(number)}")