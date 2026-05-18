#!/usr/bin/env python3
import sys

def main():
    try:
        import requests
    except ImportError:
        sys.stderr.write("Missing 'requests' library. Install with: pip install requests\n")
        sys.exit(1)
    url = "https://official-joke-api.appspot.com/random_joke"
    try:
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
    except Exception as e:
        sys.stderr.write(f"Error fetching joke: {e}\n")
        sys.exit(1)
    data = resp.json()
    setup = data.get("setup")
    punchline = data.get("punchline")
    if setup and punchline:
        print(setup)
        print(punchline)
    else:
        sys.stderr.write("Unexpected response format.\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
