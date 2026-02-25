# 💱 FX Scraper API

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)  
![Flask](https://img.shields.io/badge/Framework-Flask-green.svg)  
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-blue.svg)  
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

Automated finance-grade scraper for collecting real-time exchange rates and transaction fees from Wise, Remitly, and Western Union. Data is stored in PostgreSQL and exposed via a RESTful Flask API. Includes scheduled scraping every 10 minutes, historical queries, health checks, and manual triggering via `/admin/scrape` using Basic Auth.

---

# 📌 Overview

This scraper collects exchange rates for multiple currency pairs, timestamps all records, and exposes them via a REST API. You can query latest or historical data and visualize it in dashboards or reports.

API endpoints include `/rates`, `/historical`, `/health`, and `/admin/scrape`.

---

# ⚙️ Features

- Real-time scraping from Wise, Remitly, Western Union, Instarem, OFX, TransferGo  
- PostgreSQL storage with timestamped records  
- REST API endpoints for latest and historical rates  
- Scheduled scraping every 10 minutes via APScheduler  
- Manual scrape trigger with Basic Auth (`/admin/scrape`)  
- Health check endpoint to verify server and database status  

---

# 🏗 Tech Stack

- Python 3.11+  
- Flask  
- PostgreSQL  
- APScheduler  
- Selenium  
- python-dotenv  

---

# 🚀 Installation

### 1️⃣ Clone Repository

    git clone https://github.com/rayyanasim-code/exchange-rate-api.git
    cd exchange-rate-api

### 2️⃣ Install Dependencies

    pip install -r requirements.txt

### 3️⃣ Setup Environment

Create a `.env` file in the root folder with your PostgreSQL credentials and admin login:

    DB_NAME=your_db_name
    DB_USER=your_postgres_user
    DB_PASSWORD=your_postgres_password
    DB_HOST=localhost
    DB_PORT=5432
    ADMIN_USERNAME=admin
    ADMIN_PASSWORD=secret123

---

# 🗄 Database Setup

Ensure PostgreSQL is running and create the `rates` table:

    CREATE TABLE rates (
        id SERIAL PRIMARY KEY,
        provider TEXT,
        from_currency TEXT,
        to_currency TEXT,
        rate NUMERIC,
        fee NUMERIC,
        timestamp TIMESTAMPTZ
    );

---

# ▶ Usage

Run the Flask API:

    python main.py

The API will be available at: `http://localhost:5000`

Endpoints:

- `/rates` - Returns the latest 10 exchange rates  
- `/historical?from=YYYY-MM-DD&to=YYYY-MM-DD&provider=Provider&limit=10&offset=0` - Returns historical data with optional filters  
- `/health` - Returns server and database status  
- `/admin/scrape` - Manually triggers all scrapers (requires Basic Auth)

Example curl command to trigger scraping:

    curl -X POST http://localhost:5000/admin/scrape -u admin:secret123

---

# 🔄 How It Works

1️⃣ Scraper Initialization  

- Launches scrapers for Wise, Remitly, Western Union, Instarem, OFX, TransferGo  
- Each scraper runs in a separate thread  
- Data is normalized and stored in PostgreSQL with timestamps  

2️⃣ API Response  

- `/rates` returns the latest entries  
- `/historical` allows filtering by provider, date range, limit, and offset  
- All responses are JSON formatted

---

# 🖥 Console Preview

![Console Preview](images/console_preview.png)

---

# 📊 Output / Dashboard Preview

![Dashboard Preview](images/dashboard_preview.png)

---

# 📂 Project Structure

    fx-scraper-api/
    │
    ├── main.py                  # Flask app and scheduler
    ├── db.py                    # PostgreSQL connection and storage
    ├── scrapers/
    │   ├── wise.py
    │   ├── remitly.py
    │   ├── western_union.py
    │   ├── instarem.py
    │   ├── ofx.py
    │   └── transfer_go.py
    ├── requirements.txt
    ├── .env                     # Environment variables
    └── README.md

---

# 📜 License

MIT License