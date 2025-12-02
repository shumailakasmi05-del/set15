# Read number of filenames
N = int(input())

# Dictionary to store extension counts
ext_count = {}

for _ in range(N):
    filename = input()
    # Extract extension and convert to lowercase
    ext = filename.split('.')[-1].lower()
    
    # Count each extension
    if ext in ext_count:
        ext_count[ext] += 1
    else:
        ext_count[ext] = 1

# Sort extensions alphabetically
sorted_exts = sorted(ext_count.keys())

# Print extension and count
for ext in sorted_exts:
    print(ext + '\t' + str(ext_count[ext]))
