# Read number of process entries
N = int(input())

# Read all processes into a list
processes = [input() for _ in range(N)]

# Read the pkill command
pkill_line = input().split()
kill_command = pkill_line[1]  # the command to kill

# Filter out processes whose COMMAND matches kill_command
remaining = [p for p in processes if p.split()[4] != kill_command]

# Print the count of remaining processes
print(len(remaining))

# Print the remaining processes in original order
for p in remaining:
    print(p)
