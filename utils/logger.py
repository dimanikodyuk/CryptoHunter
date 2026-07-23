"""
Centralized logging system for the entire platform.
All modules must use this logger.
"""

import logging
import logging.handlers
import os
from pathlib import Path
from typing import Optional
import json
from datetime import datetime


class LoggerManager:
    """Manages logging configuration and provides logger instances."""

    _instance: Optional['LoggerManager'] = None
    _loggers: dict = {}
    _config: dict = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self, '_initialized'):
            self._initialized = True
            self._load_config()
            self._setup_log_directory()
            self._configure_root_logger()

    def _load_config(self) -> None:
        """Load logging configuration from logging.json."""
        config_path = Path(__file__).parent.parent / 'config' / 'logging.json'
        if config_path.exists():
            with open(config_path, 'r') as f:
                self._config = json.load(f)
        else:
            self._config = {
                'level': 'INFO',
                'max_file_size_mb': 10,
                'backup_count': 5,
                'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                'date_format': '%Y-%m-%d %H:%M:%S'
            }

    def _setup_log_directory(self) -> None:
        """Create log directory if it doesn't exist."""
        log_dir = Path(__file__).parent.parent / 'data' / 'logs'
        log_dir.mkdir(parents=True, exist_ok=True)

    def _configure_root_logger(self) -> None:
        """Configure the root logger with console and file handlers."""
        root_logger = logging.getLogger()
        root_logger.setLevel(self._config.get('level', 'INFO'))

        # Remove existing handlers
        for handler in root_logger.handlers[:]:
            root_logger.removeHandler(handler)

        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(self._config.get('level', 'INFO'))
        console_formatter = logging.Formatter(
            self._config.get('format', '%(asctime)s - %(name)s - %(levelname)s - %(message)s'),
            datefmt=self._config.get('date_format', '%Y-%m-%d %H:%M:%S')
        )
        console_handler.setFormatter(console_formatter)
        root_logger.addHandler(console_handler)

        # File handler (rotating)
        log_file = Path(__file__).parent.parent / 'data' / 'logs' / 'trading.log'
        max_bytes = self._config.get('max_file_size_mb', 10) * 1024 * 1024
        backup_count = self._config.get('backup_count', 5)

        file_handler = logging.handlers.RotatingFileHandler(
            log_file,
            maxBytes=max_bytes,
            backupCount=backup_count
        )
        file_handler.setLevel(self._config.get('level', 'INFO'))
        file_formatter = logging.Formatter(
            self._config.get('format', '%(asctime)s - %(name)s - %(levelname)s - %(message)s'),
            datefmt=self._config.get('date_format', '%Y-%m-%d %H:%M:%S')
        )
        file_handler.setFormatter(file_formatter)
        root_logger.addHandler(file_handler)

    def get_logger(self, name: str) -> logging.Logger:
        """
        Get a logger instance with the specified name.

        Args:
            name: Logger name (typically __name__ of the module)

        Returns:
            Configured Logger instance
        """
        if name not in self._loggers:
            self._loggers[name] = logging.getLogger(name)
        return self._loggers[name]


# Global logger instance
_logger_manager = LoggerManager()


def get_logger(name: str) -> logging.Logger:
    """
    Get a configured logger instance.

    Args:
        name: Logger name (typically __name__ of the module)

    Returns:
        Configured Logger instance
    """
    return _logger_manager.get_logger(name)


def setup_logging():
    """
    Setup logging configuration.
    Called once at application startup.
    """
    # This function exists to ensure the LoggerManager is initialized
    # and to provide a clear API for the bootstrap
    pass


class LoggerMixin:
    """Mixin class to add logging capability to any class."""

    @property
    def logger(self) -> logging.Logger:
        """Get a logger for the class instance."""
        if not hasattr(self, '_logger'):
            self._logger = get_logger(self.__class__.__name__)
        return self._logger