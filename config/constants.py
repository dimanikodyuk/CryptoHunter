"""
Global constants used throughout the application.
"""

from enum import Enum, auto
from datetime import timedelta


class TradingMode(Enum):
    """Trading modes supported by the platform."""
    SIMULATION = "simulation"
    PAPER = "paper"
    REAL = "real"


class OrderSide(Enum):
    """Order side."""
    BUY = "buy"
    SELL = "sell"


class OrderStatus(Enum):
    """Order statuses."""
    NEW = "new"
    OPEN = "open"
    PARTIALLY_FILLED = "partially_filled"
    FILLED = "filled"
    CANCELLED = "cancelled"
    REJECTED = "rejected"
    EXPIRED = "expired"


class GridLevelStatus(Enum):
    """Grid level statuses."""
    WAITING = "waiting"
    ACTIVE = "active"
    FILLED = "filled"
    CANCELLED = "cancelled"
    REPLACED = "replaced"


class SystemState(Enum):
    """System lifecycle states."""
    STARTING = "starting"
    INITIALIZING = "initializing"
    CONNECTING = "connecting"
    SYNCHRONIZING = "synchronizing"
    RUNNING = "running"
    PAUSED = "paused"
    STOPPING = "stopping"
    STOPPED = "stopped"
    ERROR = "error"
    SAFE_MODE = "safe_mode"
    RECOVERY = "recovery"


# Time constants
SECONDS_PER_MINUTE = 60
SECONDS_PER_HOUR = 3600
SECONDS_PER_DAY = 86400

# Default timeouts (seconds)
DEFAULT_HTTP_TIMEOUT = 30
DEFAULT_WEBSOCKET_TIMEOUT = 60
DEFAULT_SHUTDOWN_TIMEOUT = 30

# Database constants
DB_PAPER = "data/paper.db"
DB_REAL = "data/real.db"
DB_SIMULATION = "data/simulation.db"

# Backup constants
BACKUP_DIR = "data/backups"
BACKUP_PREFIX = "backup_"

# ByBit constants
BYBIT_BASE_URL = "https://api.bybit.com"
BYBIT_WS_PUBLIC = "wss://stream.bybit.com/v5/public/spot"
BYBIT_WS_PRIVATE = "wss://stream.bybit.com/v5/private/spot"

# Telegram constants
TELEGRAM_MAX_MESSAGE_LENGTH = 4096

# Grid defaults
GRID_DEFAULT_LEVELS = 10
GRID_DEFAULT_STEP_PERCENT = 0.5
GRID_MIN_ORDER_INTERVAL_SECONDS = 1

# Risk defaults
RISK_MAX_DAILY_LOSS_PERCENT = 5.0
RISK_MAX_DRAWDOWN_PERCENT = 15.0
RISK_EMERGENCY_STOP = True