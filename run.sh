#!/bin/bash
# Quick Start Guide for Voitext on Linux/macOS

# Ensure Python 3.8+ is installed
python3 --version

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# For macOS, you might need:
# brew install portaudio
# LDFLAGS=-L/usr/local/opt/portaudio/lib CPPFLAGS=-I/usr/local/opt/portaudio/include pip install pyaudio

# For Linux (Ubuntu/Debian):
# sudo apt-get install python3-dev portaudio19-dev

# Run the application
python main.py
