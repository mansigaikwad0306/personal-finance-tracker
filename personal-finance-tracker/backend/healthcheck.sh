#!/bin/bash

# Healthcheck script for the Flask application

# Check if the Flask application is running
if curl -s http://localhost:5000/health | grep -q "OK"; then
  exit 0
else
  exit 1
fi