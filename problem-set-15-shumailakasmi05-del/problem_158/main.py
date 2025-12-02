# Read number of process entries
N = int(input())

# Dictionary to store total memory per command
mem_usage = {}

for _ in range(N):
    line = input().split()
    command = line[4]      # COMMAND is the 5th field
    mem = float(line[3])   # %MEM is the 4th field
    
    # Accumulate memory usage for each command
    mem_usage[command] = mem_usage.get(command, 0) + mem

# Print results in alphabetical order, rounded to 1 decimal
for cmd in sorted(mem_usage.keys()):
    print(f"{cmd} {round(mem_usage[cmd], 1)}")
