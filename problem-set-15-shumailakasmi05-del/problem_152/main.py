# Read number of names
N = int(input())

# Loop through each name
for _ in range(N):
    name = input()
    parts = name.split()  # Split into first and last name
    # Take first letter of first and last name, convert to uppercase, and print
    abbr = parts[0][0].upper() + parts[1][0].upper()
    print(abbr)
