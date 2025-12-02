# Read number of filenames
N = int(input())

# Loop through each filename
for _ in range(N):
    filename = input()
    # Split by period and take the last part as extension
    extension = filename.split('.')[-1]
    print(extension)
