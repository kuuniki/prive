#!/bin/bash

# Simple deployment script for Prive website

echo "Deploying Prive website..."

# Create a simple HTTP server using Python
echo "Starting local server on port 8000..."
python3 -m http.server 8000

echo "Website is now accessible at http://localhost:8000"
echo "Press Ctrl+C to stop the server."