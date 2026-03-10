from pathlib import Path

# Path to .env in the current folder
env_path = Path(__file__).parent / ".env"

# Your Weatherstack API key
api_key = "3ee0decf"

# Create the file if it doesn't exist
if not env_path.exists():
    with open(env_path, "w") as f:
        f.write(f"WEATHERSTACK_API_KEY={api_key}\n")
    print(f".env file created at {env_path}")
else:
    print(".env file already exists.")
