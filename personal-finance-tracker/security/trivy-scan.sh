#!/bin/bash

# This script performs vulnerability scanning on the Docker images using Trivy.

# Define the images to scan
IMAGES=("personal-finance-tracker-frontend" "personal-finance-tracker-backend" "personal-finance-tracker-db" "personal-finance-tracker-redis" "personal-finance-tracker-prometheus" "personal-finance-tracker-grafana")

# Loop through each image and scan for vulnerabilities
for IMAGE in "${IMAGES[@]}"; do
    echo "Scanning $IMAGE for vulnerabilities..."
    trivy image --severity HIGH,CRITICAL --exit-code 1 --no-progress $IMAGE
    if [ $? -ne 0 ]; then
        echo "Vulnerabilities found in $IMAGE. Please review the report."
    else
        echo "$IMAGE has no high or critical vulnerabilities."
    fi
done

echo "Vulnerability scanning completed."