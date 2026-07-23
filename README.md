# Adaptive Grid Trading Platform

Professional automated trading platform for ByBit Spot with Adaptive Grid strategy.

## Features

- **3 Trading Modes**: Simulation, Paper Trading, Real Trading
- **Adaptive Grid Strategy**: Automatic grid building and rebuilding
- **Risk Management**: Comprehensive risk controls and circuit breakers
- **Telegram Bot**: Full control and notifications via Telegram
- **Web Dashboard**: Real-time monitoring, charts, and management
- **Automatic Recovery**: Resume trading after crashes
- **Complete Logging**: Every event is tracked
- **Backup System**: Automatic and manual backups

## Prerequisites

- Python 3.13+
- ByBit API Key (for Real Trading)

## Installation

```bash
# Clone repository
git clone <repository-url>
cd adaptive-grid-trading

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API keys



Configuration
Configuration files are located in config/ directory:

app.json - Application settings

strategy.json - Grid strategy parameters

risk.json - Risk management settings

telegram.json - Telegram bot configuration

web.json - Web Dashboard settings

logging.json - Logging configuration

Running
bash
python app/main.py
Development
Project Structure
text
adaptive-grid-trading/
├── app/          # Entry point
├── core/         # Trading core
├── strategy/     # Grid strategy
├── execution/    # Order execution
├── exchange/     # ByBit integration
├── risk/         # Risk management
├── database/     # SQLite layer
├── analytics/    # Statistics
├── telegram/     # Telegram bot
├── web/          # Web Dashboard
├── config/       # Configuration
├── utils/        # Utilities
└── data/         # Databases and logs
Testing
bash
pytest tests/
License
Private - All rights reserved

text

---

## Що зроблено на Етапі 1?

✅ Повна структура директорій
✅ `requirements.txt` з усіма залежностями
✅ Конфігураційні JSON-файли для всіх модулів
✅ Централізована система логування з ротацією файлів
✅ Менеджер налаштувань з dataclass-моделями
✅ Константи (Enum для статусів, режимів, тощо)
✅ Точка входу `main.py` з graceful shutdown
✅ `.env` та `.gitignore`

---

## Наступний крок

Я готовий перейти до **Етапу 2 — Database Layer**.

Потрібно:
1. Створити клас `Database` для роботи з SQLite
2. Реалізувати міграції (початкова версія)
3. Створити репозиторії для таблиць
4. Реалізувати бек-ап систему

**Продовжуємо?**