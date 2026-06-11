# Using Environment Variables from a `.env` File in Python

To load and use environment variables from a `.env` file in Python, here are the main approaches:

## 1. Using `python-dotenv` (Recommended)

First, install the package:

```bash
pip install python-dotenv
```

Create a `.env` file in your project directory with content like:

```env
API_KEY=your_api_key_here
DATABASE_URL=postgres://user:password@localhost/dbname
```

Then load the variables in Python:

```python
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("API_KEY")
database_url = os.getenv("DATABASE_URL")
```

## 2. Using `os.environ` directly

Set environment variables outside Python, then access them with `os.environ`:

```python
import os

api_key = os.environ["API_KEY"]
```

This method does not automatically load a `.env` file and will raise a `KeyError` if the variable is missing.

## 3. Using `environs` (Alternative)

Install:

```bash
pip install environs
```

Then use it like this:

```python
from environs import Env

env = Env()
env.read_env()

api_key = env("API_KEY")
```

## Notes

- `python-dotenv` is the recommended approach for local development.
- Keep your `.env` file out of version control by adding it to `.gitignore`.
- Use `os.getenv()` when you want a default value or to avoid exceptions if a variable is missing.
