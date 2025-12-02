# Read number of process entries
N = int(input())

# Initialize total memory usage
total_mem = 0.0

for _ in range(N):
    line = input().split()
    mem = float(line[3])  # %MEM is the 4th field
    total_mem += mem

# Check thresholds and print status
if total_mem > 90:
    print("Critical!")
elif total_mem > 70:
    print("Warning!")
else:
    print("OK")
