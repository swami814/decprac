servers = ["Server1", "Server2", "Server3"]
requests = 10

for i in range(requests):
    server = servers[i % len(servers)]
    print(f"Request {i + 1} is allocated to {server}")