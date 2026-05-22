import random
import json
from datetime import datetime

methods = ["GET", "POST", "PUT", "DELETE"]
paths = ["/api/users", "/api/login", "/api/orders", "/health"]
statuses = [200, 201, 400, 401, 404, 500]

def random_ip():
    return ".".join(str(random.randint(1, 255)) for _ in range(4))

def generate_standard():
    return f"{datetime.utcnow().isoformat()}Z {random_ip()} {random.choice(methods)} {random.choice(paths)} {random.choice(statuses)} {random.randint(10,500)}ms"

def generate_bad():
    return random.choice(["BAD LINE", "", "incomplete log", "{broken json"])

with open("logs/sample.log", "w") as f:
    for _ in range(1000):
        r = random.random()
        if r < 0.8:
            f.write(generate_standard() + "\n")
        else:
            f.write(generate_bad() + "\n")

print("Logs generated")