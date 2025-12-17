# Website Health Monitoring Auto-Fix System

A Python-based system for monitoring website health, tracking response times, and storing health data in a PostgreSQL database. The system automatically checks configured websites at regular intervals and logs their status.

## Features

- **Health Monitoring**: Checks website availability and response times
- **SLA Tracking**: Monitors if response times meet Service Level Agreement thresholds
- **Retry Logic**: Automatically retries failed requests
- **Database Storage**: Stores all health check results in PostgreSQL
- **Logging**: Comprehensive logging of health check results
- **Docker Support**: Containerized deployment with Docker Compose

## Architecture

The system consists of:

- `main.py`: Main script that orchestrates health checks
- `pipelines/health_check.py`: Core health checking logic with retry mechanism
- `pipelines/db_pipeline.py`: Database operations for storing results
- `pipelines/logger.py`: Logging configuration and utilities
- `config/websites.yaml`: Configuration file for monitored websites
- `sql/schema.sql`: Database schema definition

## Prerequisites

- Docker and Docker Compose
- Python 3.8+ (if running locally)

## Quick Start

1. **Clone the repository**

   ```bash
   git clone https://github.com/DipendraChandel/Website-health-monitoring-Auto-Fix-system.git
   cd Website-health-monitoring-Auto-Fix-system
   ```

2. **Configure environment variables**

   Create a `.env` file in the root directory:

   ```env
   DB_HOST=<hostname>
   DB_PORT=<port>
   DB_NAME=<DbName>
   DB_USER=<username>
   DB_PASSWORD=<password>
   ```

3. **Start the services**

   ```bash
   docker-compose up --build
   ```

   This will start:

   - PostgreSQL database on port 5431
   - Health monitoring application

## Configuration

### Websites Configuration

Edit `config/websites.yaml` to add or modify monitored websites:

```yaml
websites:
  - name: Google
    url: https://www.google.com
    timeout: 5
    sla_ms: 500

  - name: Your Website
    url: https://yourwebsite.com
    timeout: 10
    sla_ms: 1000
```

### Environment Variables

The application uses the following environment variables (defined in `.env`):

- `DB_HOST`: Database host
- `DB_PORT`: Database port
- `DB_NAME`: Database name
- `DB_USER`: Database username
- `DB_PASSWORD`: Database password

## Running Locally

1. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Set up PostgreSQL database**

   - Install PostgreSQL locally
   - Create database and user as specified in docker-compose.yml
   - Run the schema.sql to create tables

3. **Run the monitor**
   ```bash
   ./run_monitor.sh
   ```

## Database Schema

The system uses a single table `website_health`:

```sql
CREATE TABLE website_health (
    id SERIAL PRIMARY KEY,
    website_name TEXT,
    url TEXT,
    status_code INT,
    response_time_ms FLOAT,
    is_up BOOLEAN,
    checked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status TEXT
);
```

## Health Check Logic

- Sends HTTP GET requests to configured URLs
- Measures response time in milliseconds
- Checks if response status code < 400 (considered "up")
- Compares response time against SLA threshold
- Status can be: HEALTHY (fast response), SLOW (over SLA), DOWN (unreachable)

## Logging

Logs are stored in the `logs/` directory. The system logs:

- Successful health checks with response times
- Slow responses as warnings
- Failed checks as errors

## Development

### Adding New Features

1. Health check logic in `pipelines/health_check.py`
2. Database operations in `pipelines/db_pipeline.py`
3. Logging utilities in `pipelines/logger.py`

### Testing

Run the health checks manually:

```bash
python main.py
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request
