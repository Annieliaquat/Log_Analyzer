from parser import parse_line

def test_valid():
    line = "2024-03-15T14:23:01Z 192.168.1.1 GET /api/users 200 100ms"
    assert parse_line(line) is not None

def test_invalid():
    assert parse_line("BAD LINE") is None