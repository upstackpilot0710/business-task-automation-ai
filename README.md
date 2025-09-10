# Business Task Automation AI

Business Task Automation AI is a Python-powered web platform designed to streamline critical business operations through a unified dashboard. It integrates multiple tools including AI-assisted product description generation, dynamic price tracking, web scraping, professional invoice creation, and OS-level utilities.

---

##  Features

* AI-based Product Description Generator (TinyLLaMA via Ollama)
* E-commerce Price Alert Notification System with automated checking
* Smart Web Scraper using Playwright
* Professional Invoice Generator with PDF support
* Cross-platform OS-Level Task Controller (Windows, macOS, Linux)
* RESTful API Endpoints for integrations
* Secure Authentication with Role-based Access (User/Admin)
* Admin Dashboard with Analytics and Service Management
* Persistent storage using MySQL with SQLAlchemy ORM
* Background job scheduling with APScheduler
* Docker containerization support

---

##  Tech Stack

| Layer     | Technology                            |
| --------- | ------------------------------------- |
| Backend   | Python, Flask, Flask-Login, Flask-WTF |
| Frontend  | HTML5, CSS3, Bootstrap 5, Jinja2      |
| Database  | MySQL , SQLAlchemy ORM        |
| Scraping  | Playwright (headless scraping)        |
| AI Engine | TinyLLaMA (locally hosted via Ollama) |

---

##  Project Structure

```
business-task-automation-ai/
├── app/
│   ├── templates/
│   ├── static/
│   ├── services/
│   ├── routes.py
│   ├── models.py
│   ├── forms.py
│   ├── config.py
│   ├── email_utils.py
│   └── __init__.py
├── migrations/
├── screenshots/
├── requirements.txt
├── README.md
└── run.py
```

---

## 🔧 Installation

### Local Setup
```bash
# Clone the repository
git clone https://github.com/upstackpilot0710/business-task-automation-ai.git
cd business-task-automation-ai

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On macOS/Linux

# Install required packages
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration

# Set up the database
flask db init
flask db migrate -m "Initial"
flask db upgrade

# Start the application
python run.py
```

### Docker Setup
```bash
# Clone the repository
git clone https://github.com/upstackpilot0710/business-task-automation-ai.git
cd business-task-automation-ai

# Build and run with Docker Compose
docker-compose up --build
```

## 📡 API Endpoints

The application provides RESTful APIs for programmatic access:

### Generate Product Description
```http
POST /api/generate-description
Authorization: Bearer <token>
Content-Type: application/json

{
  "product_name": "Wireless Headphones",
  "category": "Electronics",
  "features": "Noise cancelling, 30h battery, Bluetooth 5.0"
}
```

### Web Scraping
```http
POST /api/scrape
Authorization: Bearer <token>
Content-Type: application/json

{
  "url": "https://example.com/product"
}
```

### Price Alerts
```http
GET /api/price-alerts
POST /api/price-alerts
DELETE /api/price-alerts/{id}
```

---

## 📸 Screenshots

### 🔹 Homepage

<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/homepage.png" width="600" style="margin-bottom: 10px;">
<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/homepage2.png" width="600" style="margin-bottom: 10px;">

### 🔹 Signup & Login

<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/signup.png" width="600" style="margin-bottom: 10px;">
<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/login.png" width="600" style="margin-bottom: 10px;">

### 🔹 User Dashboard

<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/user-dashboard.png" width="600" style="margin-bottom: 10px;">

### 🔹 Product Description Generator

<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/description.png" width="600" style="margin-bottom: 10px;">

### 🔹 E-commerce Scraper

<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/scraper.png" width="600" style="margin-bottom: 10px;">
<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/scraper2.png" width="600" style="margin-bottom: 10px;">

### 🔹 Price Alert Notifier

<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/price-alert.png" width="600" style="margin-bottom: 10px;">

### 🔹 Invoice Generator

<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/invoice.png" width="600" style="margin-bottom: 10px;">
<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/invoice2.png" width="600" style="margin-bottom: 10px;">

### 🔹 Admin Dashboard

<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/admin-dashboard.png" width="600" style="margin-bottom: 10px;">

### 🔹 User Management

<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/user-management.png" width="600" style="margin-bottom: 10px;">

### 🔹 Service Management

<img src="https://raw.githubusercontent.com/upstackpilot0710/business-task-automation-ai/main/app/screenshots/service-management.png" width="600" style="margin-bottom: 10px;">

---

## � Upcoming Features

- **API Endpoints**: RESTful APIs for integrating with external systems
- **Advanced Scheduling**: Automated background tasks for price monitoring and alerts
- **AI Chat Assistant**: Integrated chatbot for business queries and automation suggestions
- **Multi-Platform Support**: Cross-platform OS task automation (macOS, Linux, Windows)
- **Analytics Dashboard**: Insights and reports on usage, performance, and business metrics
- **Export Capabilities**: CSV/Excel exports for data and reports
- **Notification Channels**: SMS, Slack, and webhook integrations
- **Docker Support**: Containerized deployment for easy scaling
- **Enhanced Scrapers**: Support for more e-commerce platforms (eBay, Walmart, etc.)
- **User Activity Logs**: Detailed logging and audit trails

---

---

## �‍💻 Developer

Upstack Pilot
GitHub: [@upstackpilot0710](https://github.com/upstackpilot0710)

---

## �📄 License

```
Copyright (c) 2025 Shahan Ahmad

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

This project is licensed under the [MIT License](https://choosealicense.com/licenses/mit/).