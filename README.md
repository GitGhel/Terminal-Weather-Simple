# Terminal Weather App

A lightweight, visually appealing weather application for the Linux terminal. It uses the `wttr.in` service to provide detailed weather reports with beautiful ASCII art.

## Features

- **ASCII Art:** Beautiful terminal-optimized weather visualizations.
- **Location Detection:** Automatically detects your location based on your IP.
- **Custom Locations:** Check the weather for any city in the world.
- **Unit Options:** Supports both Metric (Celsius) and Imperial (Fahrenheit) units.

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/GitGhel/Terminal-Weather-Simple.git
   cd Terminal-Weather-Simple
   ```

2. **Install dependencies:**
   The app requires the `requests` library.
   ```bash
   pip install -r requirements.txt
   ```

3. **Make the script executable:**
   ```bash
   chmod +x weather.py
   ```

## Usage

Check weather for your current location:
```bash
./weather.py
```

Check weather for a specific city (e.g., London):
```bash
./weather.py London
```

Use imperial units:
```bash
./weather.py "New York" --imperial
```

## Credits

Weather data provided by [wttr.in](https://wttr.in).
