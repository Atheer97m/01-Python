import csv  # Import the CSV module to handle CSV file operations

# Open the CSV file in read mode
with open('phone_book.csv', mode='r') as csv_file:
    csv_reader = csv.DictReader(csv_file)  # Create a CSV DictReader object to read rows as dictionaries

    # Iterate over each row in the CSV file
    for row in csv_reader:
        # Print last name and phone number from each row
        print(f"{row['last_name']}: {row['phone_number']}")  # Access data by column names


