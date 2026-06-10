import csv

file_path = 'youtube_links.csv'

# Open the CSV file safely using a context manager
with open(file_path, mode='r', newline='', encoding='utf-8') as file:
    reader = csv.reader(file)
    
    # Optional: Skip the header row if your file has one
    # next(reader)
    
    # Loop through each row and extract the second column
    for row in reader:
        # Check to ensure the row actually has a second column to prevent errors
        if len(row) > 1:
            print(row[1])
