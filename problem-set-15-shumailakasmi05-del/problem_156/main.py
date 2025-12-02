# Read number of process entries
N = int(input())

# Dictionary to store total CPU usage per user
cpu_usage = {}

for _ in range(N):
    line = input().split()
    user = line[0]
    cpu = float(line[2])
    
    if user in cpu_usage:
        cpu_usage[user] += cpu
    else:
        cpu_usage[user] = cpu

# Sort users by total CPU usage descending
sorted_users = sorted(cpu_usage.items(), key=lambda x: -x[1])

# Print results rounded to 1 decimal place
for user, total in sorted_users:
    print(f"{user} {round(total, 1)}")
