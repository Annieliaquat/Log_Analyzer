import sys
from parser import parse_line
from analyzer import analyze

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <logfile>")
        return

    path = sys.argv[1]

    valid_logs = []
    malformed = 0
    total = 0

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            total += 1
            parsed = parse_line(line)

            if parsed:
                valid_logs.append(parsed)
            else:
                malformed += 1

    report = analyze(valid_logs)

    print("\n=== LOG ANALYSIS REPORT ===")
    print(f"Total lines: {total}")
    print(f"Valid logs: {len(valid_logs)}")
    print(f"Malformed lines: {malformed}")

    print("\nTop Endpoints:")
    for endpoint, count in report["top_endpoints"]:
        print(endpoint, count)

    print("\nStatus Codes:")
    for code, count in report["status_codes"]:
        print(code, count)

    print("\nSlowest Endpoints:")
    for endpoint, avg in report["slowest"]:
        print(endpoint, avg)

if __name__ == "__main__":
    main()