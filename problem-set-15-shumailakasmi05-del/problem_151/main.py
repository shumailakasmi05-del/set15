# Read number of rows
N = int(input())

# Initialize the first number
num = 1

# Loop through each row
for row in range(1, N + 1):
    # Print numbers for the current row
    for i in range(row):
        print(num, end=" " if i < row - 1 else "")
        num += 1
    print()  # Move to the next line
