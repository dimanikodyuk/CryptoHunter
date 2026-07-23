"""
Application configuration management.
All settings are loaded from JSON files and environment variables.
"""

import os
import json
from pathlib import Path
from typing import Any, Optional
from dataclasses import dataclass, field
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


@dataclass
class AppConfig:
    """Application configuration."""
    version: str = "1.0"
    mode: str = "paper"
    exchange: str = "bybit"
    symbol: str = "ETHUSDT"
    initial_balance: float = 200.0
    timezone: str = "UTC"
    auto_backup: bool = True
    backup_interval_hours: int = 24
    health_check_interval_seconds: int = 60
    max_restart_attempts: int = 3
    shutdown_timeout_seconds: int = 30


@dataclass
class StrategyConfig:
    """Strategy configuration."""
    levels_buy: int = 10
    levels_sell: int = 10
    step_percent: float = 0.5
    grid_type: str = "percent"
    max_grid_width_percent: float = 30.0
    min_grid_width_percent: float = 5.0
    auto_rebuild: bool = True
    rebuild_threshold_percent: float = 10.0
    order_size_percent: float = 10.0
    reserve_percent: float = 20.0
    min_profit_percent: float = 0.1
    max_buy_orders: int = 5
    max_sell_orders: int = 5


@dataclass
class RiskConfig:
    """Risk management configuration."""
    max_daily_loss_percent: float = 5.0
    max_drawdown_percent: float = 15.0
    max_open_orders: int = 20
    max_position_size_percent: float = 80.0
    min_balance_usdt: float = 10.0
    max_fee_percent: float = 0.5
    emergency_stop: bool = True
    duplicate_order_protection: bool = True
    min_order_interval_seconds: int = 1
    slippage_protection_percent: float = 0.5


@dataclass
class TelegramConfig:
    """Telegram bot configuration."""
    enabled: bool = True
    token: str = ""
    chat_id: str = ""
    notification_level: str = "info"
    send_critical: bool = True
    send_daily_report: bool = True
    send_weekly_report: bool = False
    commands_enabled: bool = True


@dataclass
class WebConfig:
    """Web Dashboard configuration."""
    host: str = "127.0.0.1"
    port: int = 5000
    debug: bool = False
    secret_key: str = ""
    refresh_interval_seconds: int = 2
    chart_interval_seconds: int = 60
    theme: str = "dark"
    max_log_lines: int = 1000
    enable_websocket: bool = True


@dataclass
class LoggingConfig:
    """Logging configuration."""
    level: str = "INFO"
    max_file_size_mb: int = 10
    backup_count: int = 5
    log_sql: bool = False
    log_api: bool = True
    log_grid: bool = True
    log_telegram: bool = True
    log_websocket: bool = True
    format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    date_format: str = "%Y-%m-%d %H:%M:%S"


class Settings:
    """
    Central settings manager.
    Loads configuration from JSON files and environment variables.
    """

    _instance: Optional['Settings'] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance

    def _initialize(self) -> None:
        """Initialize settings by loading all configuration files."""
        self._config_dir = Path(__file__).parent

        self.app = self._load_config('app.json', AppConfig)
        self.strategy = self._load_config('strategy.json', StrategyConfig)
        self.risk = self._load_config('risk.json', RiskConfig)
        self.telegram = self._load_config('telegram.json', TelegramConfig)
        self.web = self._load_config('web.json', WebConfig)
        self.logging = self._load_config('logging.json', LoggingConfig)

        # Load secrets from environment
        self._load_secrets()

    def _load_config(self, filename: str, config_class) -> Any:
        """Load a JSON configuration file and map to dataclass."""
        config_path = self._config_dir / filename
        if not config_path.exists():
            # Create default config file
            self._create_default_config(filename, config_class)

        try:
            with open(config_path, 'r') as f:
                data = json.load(f)
            # Filter out keys that don't exist in the dataclass
            valid_keys = {f.name for f in config_class.__dataclass_fields__.values()}
            filtered_data = {k: v for k, v in data.items() if k in valid_keys}
            return config_class(**filtered_data)
        except (json.JSONDecodeError, TypeError) as e:
            print(f"Error loading config {filename}: {e}")
            return config_class()

    def _create_default_config(self, filename: str, config_class) -> None:
        """Create a default configuration file."""
        config_path = self._config_dir / filename
        config = config_class()
        data = {f.name: getattr(config, f.name) for f in config.__dataclass_fields__.values()}
        with open(config_path, 'w') as f:
            json.dump(data, f, indent=2)

    def _load_secrets(self) -> None:
        """Load secret values from environment variables."""
        self.bybit_api_key = os.getenv('BYBIT_API_KEY', '')
        self.bybit_api_secret = os.getenv('BYBIT_API_SECRET', '')
        self.telegram_token = os.getenv('TELEGRAM_TOKEN', '')
        self.web_secret_key = os.getenv('SECRET_KEY', 'default-secret-key-change-me')

        # Update telegram config with token from env
        if self.telegram_token:
            self.telegram.token = self.telegram_token

        # Update web config with secret key from env
        if self.web_secret_key:
            self.web.secret_key = self.web_secret_key

    def save_config(self, filename: str, data: dict) -> None:
        """Save configuration to a JSON file."""
        config_path = self._config_dir / filename
        with open(config_path, 'w') as f:
            json.dump(data, f, indent=2)

    def reload(self) -> None:
        """Reload all configurations."""
        self._initialize()


# Global settings instance
settings = Settings()


def get_settings() -> Settings:
    """Get the global settings instance."""
    return settings