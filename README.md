# jokester-cli

A tiny command‑line tool that fetches a random joke from the Official Joke API and prints it to the console.

## Usage

```bash
python jokester.py
```

## Requirements

- Python 3.7+
- `requests` library (install via `pip install requests`)

## How it works

The script sends a GET request to `https://official-joke-api.appspot.com/random_joke`, parses the JSON response, and prints the setup and punchline.

## License

MIT © 2026
