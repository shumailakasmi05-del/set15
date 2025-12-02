# Read number of filenames
N = int(input())

# List to store image filenames
images = []

# Valid image extensions
valid_exts = ['png', 'jpg', 'jpeg']

for _ in range(N):
    filename = input()
    # Extract the extension (after last '.') and convert to lowercase
    ext = filename.split('.')[-1].lower()
    
    # Check if it's a valid image
    if ext in valid_exts:
        images.append(filename)

# Sort image filenames alphabetically
images.sort()

# Print the results
print(len(images))
for img in images:
    print(img)
