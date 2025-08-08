import sys

if len(sys.argv) != 2:
    print("Usage: python3 task1-3.py <log_file>")
    sys.exit(1)

filename = sys.argv[1]
agents = {}

with open(filename, "r") as f:
    for line in f:
        parts = line.split('"')
        if len(parts) > 5:
            agent = parts[5]
            agents[agent] = agents.get(agent, 0) + 1

print(f"Unique user-agents: {len(agents)}\n")
for agent, count in agents.items():
    print(f"{count} - {agent}")
