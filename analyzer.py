from collections import Counter, defaultdict

def analyze(logs):
    endpoint_counter = Counter()
    status_counter = Counter()
    response_times = defaultdict(list)

    for log in logs:
        endpoint = f"{log['method']} {log['path']}"
        endpoint_counter[endpoint] += 1

        if log["status"]:
            status_counter[log["status"]] += 1

        if log["response_time"]:
            response_times[endpoint].append(log["response_time"])

    slowest = []
    for endpoint, times in response_times.items():
        avg = sum(times) / len(times)
        slowest.append((endpoint, avg))

    slowest.sort(key=lambda x: x[1], reverse=True)

    return {
        "top_endpoints": endpoint_counter.most_common(5),
        "status_codes": status_counter.most_common(),
        "slowest": slowest[:5]
    }