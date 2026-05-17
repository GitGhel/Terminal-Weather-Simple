#!/bin/bash

# Setup script for Terminal Weather App

echo "Setting up Terminal Weather App..."

# Check if python3 is installed
if ! command -v python3 &> /dev/null
then
    echo "Error: python3 could not be found. Please install Python 3."
    exit 1
fi

# Install dependencies
echo "Installing dependencies from requirements.txt..."
pip3 install -r requirements.txt

# Make weather.py executable
echo "Making weather.py executable..."
chmod +x weather.py

echo "Setup complete! You can now run the app using ./weather.py"
