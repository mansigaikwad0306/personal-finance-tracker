# Personal Finance Tracker

## Overview
The Personal Finance Tracker is a 3-tier web application designed to help users manage their personal finances. It consists of a frontend built with Nginx, a backend API developed using Flask, and a MySQL database for data storage. Redis is utilized for caching to enhance performance. The application is containerized using Docker, ensuring easy deployment and scalability.

## Project Structure
```
personal-finance-tracker
├── frontend
│   ├── nginx.conf
│   ├── Dockerfile
│   └── src
│       └── index.html
├── backend
│   ├── app
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   ├── models.py
│   │   └── cache.py
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── config
│   │   ├── config_dev.py
│   │   ├── config_prod.py
│   │   └── secrets.env.example
│   └── healthcheck.sh
├── db
│   ├── init.sql
│   └── Dockerfile
├── redis
│   └── Dockerfile
├── monitoring
│   ├── prometheus
│   │   ├── prometheus.yml
│   │   └── Dockerfile
│   └── grafana
│       ├── dashboards
│       │   └── finance-dashboard.json
│       └── Dockerfile
├── compose
│   ├── docker-compose.yml
│   └── .env.example
├── security
│   ├── trivy-scan.sh
│   └── README.md
└── README.md
```

## Features
- **Frontend**: Serves the user interface using Nginx.
- **Backend**: Provides a RESTful API using Flask.
- **Database**: Stores user data and transactions in MySQL.
- **Caching**: Improves performance with Redis caching.
- **Monitoring**: Uses Prometheus and Grafana for real-time metrics and dashboards.
- **Security**: Implements vulnerability scanning and environment-specific secrets management.

## Getting Started

### Prerequisites
- Docker
- Docker Compose

### Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   cd personal-finance-tracker
   ```

2. Build and run the application using Docker Compose:
   ```
   docker-compose up --build
   ```

3. Access the application:
   - Frontend: `http://localhost`
   - Grafana: `http://localhost:3000` (default credentials: admin/admin)

### Security Practices
- Use the provided `trivy-scan.sh` script to scan Docker images for vulnerabilities.
- Store sensitive information in the `.env` file and ensure it is not committed to version control.

## Monitoring
- Configure Prometheus to scrape metrics from the Flask application.
- Use Grafana to visualize the metrics and create dashboards.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.