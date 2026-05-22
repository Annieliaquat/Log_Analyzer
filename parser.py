import json
import re
from dateutil import parser as dateparser

LOG_PATTERN = re.compile(
    r'^(.*?)\s+(\d+\.\d+\.\d+\.\d+)\s+(GET|POST|PUT|DELETE)\s+(\S+)\s+(\d+|-)?\s*([\d\.]+)?(ms|s)?'
)

def normalize_response_time(value, unit):
    if value is None:
        return None

    value = float(value)

    if unit == "s":
        return value * 1000

    return value

def parse_line(line):
    line = line.strip()

    if not line:
        return None

    # JSON logs
    if line.startswith("{"):
        try:
            data = json.loads(line)
            return {
                "timestamp": data.get("timestamp"),
                "ip": data.get("ip"),
                "method": data.get("method"),
                "path": data.get("path"),
                "status": data.get("status"),
                "response_time": data.get("response_time"),
            }
        except json.JSONDecodeError:
            return None

    match = LOG_PATTERN.match(line)

    if not match:
        return None

    timestamp, ip, method, path, status, response_time, unit = match.groups()

    try:
        parsed_time = dateparser.parse(timestamp)
    except:
        parsed_time = None

    return {
        "timestamp": parsed_time,
        "ip": ip,
        "method": method,
        "path": path,
        "status": status,
        "response_time": float(response_time) if response_time else None
    }