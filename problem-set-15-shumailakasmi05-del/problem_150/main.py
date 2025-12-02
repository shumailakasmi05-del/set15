# Read input string
s = input()

# Get the length of the string
n = len(s)

# Loop n times to generate all rotations
for i in range(n):
    print(s)
    # Move the last character to the front
    s = s[-1] + s[:-1]
