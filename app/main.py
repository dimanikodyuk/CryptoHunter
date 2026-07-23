#!/usr/bin/env python
"""
Adaptive Grid Trading Platform - Main Entry Point
"""

import sys
import signal
import time
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from utils.logger import get_logger, setup_logging
from config.settings import get_settings
from config.constants import SystemState, TradingMode

logger = get_logger(__name__)


def signal_handler(sig, frame):
    """Handle shutdown signals gracefully."""
    logger.info(f"Received signal {sig}, shutting down...")
    # Trigger graceful shutdown
    sys.exit(0)


def main():
    """Main entry point for the application."""
    try:
        # Setup logging
        setup_logging()
        logger.info("=" * 60)
        logger.info("Adaptive Grid Trading Platform v1.0")
        logger.info("=" * 60)

        # Load configuration
        settings = get_settings()
        logger.info(f"Running in mode: {settings.app.mode}")
        logger.info(f"Trading pair: {settings.app.symbol}")
        logger.info(f"Initial balance: {settings.app.initial_balance} USDT")

        # Setup signal handlers
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)

        # TOD: Initialize components
        # - Database
        # - Exchange Adapter
        # - Strategy Engine
        # - Execution Engine
        # - Risk Manager
        # - Trading Core
        # - Telegram Bot
        # - Web Dashboard

        logger.info("Platform initialized successfully")
        logger.info("Starting Trading Core...")

        # TOD: Start Trading Core

        # Keep the application running
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        logger.info("Shutdown requested by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)
    finally:
        logger.info("Platform shutdown complete")
        logger.info("=" * 60)


if __name__ == "__main__":
    main()