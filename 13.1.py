# Open the file in read mode ('r')
with open('today.txt', 'r') as file:
    # Read the entire content into the variable
    today_string = file.read()

# Verify the content
print(today_string)