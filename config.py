"""Configuration for the Weather App.

This module loads the OpenWeatherMap API key from the environment variable
`OPENWEATHER_API_KEY`. For local development you can create a `.env` file and
the key will be loaded automatically by python-dotenv.

If the environment variable is not set the module will raise a RuntimeError to
prevent accidental use of a committed key.
"""
from pathlib import Path
import os

try:
	# optional: load from a local .env file for development
	from dotenv import load_dotenv
	env_path = Path(__file__).parent / '.env'
	# load if .env exists
	if env_path.exists():
		load_dotenv(env_path)
except Exception:
	# python-dotenv is optional at runtime; we'll still read os.environ below
	pass

API_KEY = os.environ.get('OPENWEATHER_API_KEY')
if not API_KEY:
	raise RuntimeError(
		"OPENWEATHER_API_KEY is not set. Set it in your environment or create a .env file (see README)."
	)
