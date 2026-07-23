"""
Initial database migration for version 1.0.
Creates all tables required by the platform.
"""

import sqlite3
from typing import List, Dict, Any


class MigrationV1:
    """Initial database schema migration."""

    version = 1
    description = "Initial database schema for platform v1.0"

    @staticmethod
    def get_schema() -> Dict[str, str]:
        """
        Get all table schemas.

        Returns:
            Dict[str, str]: Table name to CREATE TABLE statement mapping
        """
        return {
            'settings': """
                CREATE TABLE IF NOT EXISTS settings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    key TEXT UNIQUE NOT NULL,
                    value TEXT NOT NULL,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,

            'symbols': """
                CREATE TABLE IF NOT EXISTS symbols (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    symbol TEXT UNIQUE NOT NULL,
                    tick_size REAL NOT NULL,
                    lot_size REAL NOT NULL,
                    min_qty REAL NOT NULL,
                    min_notional REAL NOT NULL,
                    max_qty REAL,
                    price_precision INTEGER NOT NULL,
                    qty_precision INTEGER NOT NULL,
                    maker_fee REAL DEFAULT 0.001,
                    taker_fee REAL DEFAULT 0.001,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,

            'grid': """
                CREATE TABLE IF NOT EXISTS grid (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    grid_id TEXT NOT NULL,
                    symbol TEXT NOT NULL,
                    level INTEGER NOT NULL,
                    side TEXT NOT NULL,
                    price REAL NOT NULL,
                    quantity REAL NOT NULL,
                    status TEXT NOT NULL,
                    order_id INTEGER,
                    parent_level INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    filled_at TIMESTAMP,
                    UNIQUE(grid_id, level, side),
                    FOREIGN KEY (order_id) REFERENCES orders(id)
                )
            """,

            'orders': """
                CREATE TABLE IF NOT EXISTS orders (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id TEXT UNIQUE NOT NULL,
                    exchange_order_id TEXT,
                    grid_id TEXT,
                    symbol TEXT NOT NULL,
                    side TEXT NOT NULL,
                    type TEXT DEFAULT 'limit',
                    status TEXT NOT NULL,
                    price REAL NOT NULL,
                    quantity REAL NOT NULL,
                    filled_quantity REAL DEFAULT 0,
                    fee REAL DEFAULT 0,
                    fee_asset TEXT,
                    avg_price REAL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    filled_at TIMESTAMP,
                    cancelled_at TIMESTAMP,
                    FOREIGN KEY (grid_id) REFERENCES grid(grid_id)
                )
            """,

            'trades': """
                CREATE TABLE IF NOT EXISTS trades (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    trade_id TEXT UNIQUE NOT NULL,
                    grid_id TEXT,
                    buy_order_id INTEGER,
                    sell_order_id INTEGER,
                    symbol TEXT NOT NULL,
                    buy_price REAL NOT NULL,
                    sell_price REAL NOT NULL,
                    quantity REAL NOT NULL,
                    profit REAL,
                    profit_percent REAL,
                    fee_buy REAL DEFAULT 0,
                    fee_sell REAL DEFAULT 0,
                    roi REAL,
                    duration_seconds INTEGER,
                    opened_at TIMESTAMP,
                    closed_at TIMESTAMP,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (buy_order_id) REFERENCES orders(id),
                    FOREIGN KEY (sell_order_id) REFERENCES orders(id),
                    FOREIGN KEY (grid_id) REFERENCES grid(grid_id)
                )
            """,

            'positions': """
                CREATE TABLE IF NOT EXISTS positions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    position_id TEXT UNIQUE NOT NULL,
                    symbol TEXT NOT NULL,
                    side TEXT NOT NULL,
                    quantity REAL NOT NULL,
                    avg_price REAL NOT NULL,
                    current_price REAL,
                    unrealized_pnl REAL,
                    opened_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    closed_at TIMESTAMP
                )
            """,

            'balance': """
                CREATE TABLE IF NOT EXISTS balance (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    asset TEXT NOT NULL,
                    total REAL NOT NULL,
                    available REAL NOT NULL,
                    locked REAL DEFAULT 0,
                    equity REAL,
                    unrealized_pnl REAL DEFAULT 0,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(asset, timestamp)
                )
            """,

            'analytics': """
                CREATE TABLE IF NOT EXISTS analytics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    metric_type TEXT NOT NULL,
                    symbol TEXT,
                    value REAL NOT NULL,
                    period TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,

            'events': """
                CREATE TABLE IF NOT EXISTS events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_type TEXT NOT NULL,
                    source TEXT NOT NULL,
                    message TEXT NOT NULL,
                    data TEXT,
                    severity TEXT DEFAULT 'info',
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,

            'logs': """
                CREATE TABLE IF NOT EXISTS logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    level TEXT NOT NULL,
                    module TEXT NOT NULL,
                    message TEXT NOT NULL,
                    context TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,

            'backups': """
                CREATE TABLE IF NOT EXISTS backups (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    backup_id TEXT UNIQUE NOT NULL,
                    backup_path TEXT NOT NULL,
                    size_bytes INTEGER,
                    checksum TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    restored_at TIMESTAMP
                )
            """
        }

    @staticmethod
    def get_indexes() -> List[str]:
        """
        Get all indexes to create.

        Returns:
            List[str]: CREATE INDEX statements
        """
        return [
            "CREATE INDEX IF NOT EXISTS idx_grid_grid_id ON grid(grid_id)",
            "CREATE INDEX IF NOT EXISTS idx_grid_status ON grid(status)",
            "CREATE INDEX IF NOT EXISTS idx_grid_side ON grid(side)",
            "CREATE INDEX IF NOT EXISTS idx_orders_status ON orders(status)",
            "CREATE INDEX IF NOT EXISTS idx_orders_symbol ON orders(symbol)",
            "CREATE INDEX IF NOT EXISTS idx_orders_created_at ON orders(created_at)",
            "CREATE INDEX IF NOT EXISTS idx_trades_symbol ON trades(symbol)",
            "CREATE INDEX IF NOT EXISTS idx_trades_closed_at ON trades(closed_at)",
            "CREATE INDEX IF NOT EXISTS idx_positions_symbol ON positions(symbol)",
            "CREATE INDEX IF NOT EXISTS idx_positions_side ON positions(side)",
            "CREATE INDEX IF NOT EXISTS idx_balance_asset ON balance(asset)",
            "CREATE INDEX IF NOT EXISTS idx_balance_timestamp ON balance(timestamp)",
            "CREATE INDEX IF NOT EXISTS idx_events_timestamp ON events(timestamp)",
            "CREATE INDEX IF NOT EXISTS idx_events_type ON events(event_type)",
            "CREATE INDEX IF NOT EXISTS idx_logs_timestamp ON logs(timestamp)",
            "CREATE INDEX IF NOT EXISTS idx_backups_created_at ON backups(created_at)"
        ]

    @staticmethod
    def get_triggers() -> List[str]:
        """
        Get all triggers to create.

        Returns:
            List[str]: CREATE TRIGGER statements
        """
        return [
            """
            CREATE TRIGGER IF NOT EXISTS update_grid_updated_at 
            AFTER UPDATE ON grid
            BEGIN
                UPDATE grid SET updated_at = CURRENT_TIMESTAMP 
                WHERE id = NEW.id;
            END
            """,
            """
            CREATE TRIGGER IF NOT EXISTS update_orders_updated_at 
            AFTER UPDATE ON orders
            BEGIN
                UPDATE orders SET updated_at = CURRENT_TIMESTAMP 
                WHERE id = NEW.id;
            END
            """,
            """
            CREATE TRIGGER IF NOT EXISTS update_positions_updated_at 
            AFTER UPDATE ON positions
            BEGIN
                UPDATE positions SET updated_at = CURRENT_TIMESTAMP 
                WHERE id = NEW.id;
            END
            """
        ]

    @staticmethod
    def get_triggers_drop() -> List[str]:
        """
        Get all triggers to drop (for clean migration).

        Returns:
            List[str]: DROP TRIGGER statements
        """
        return [
            "DROP TRIGGER IF EXISTS update_grid_updated_at",
            "DROP TRIGGER IF EXISTS update_orders_updated_at",
            "DROP TRIGGER IF EXISTS update_positions_updated_at"
        ]

    @staticmethod
    def run(conn: sqlite3.Connection) -> None:
        """
        Run the migration.

        Args:
            conn: SQLite connection
        """
        cursor = conn.cursor()

        # Create tables
        for table_name, schema in MigrationV1.get_schema().items():
            cursor.execute(schema)
            print(f"✓ Table created: {table_name}")

        # Drop old triggers
        for trigger_drop in MigrationV1.get_triggers_drop():
            cursor.execute(trigger_drop)

        # Create triggers
        for trigger in MigrationV1.get_triggers():
            cursor.execute(trigger)
            print(f"✓ Trigger created")

        # Create indexes
        for index in MigrationV1.get_indexes():
            cursor.execute(index)
            print(f"✓ Index created")

        # Insert default settings
        default_settings = [
            ('platform_version', '1.0'),
            ('schema_version', '1'),
            ('mode', 'paper'),
            ('symbol', 'ETHUSDT'),
            ('initial_balance', '200.0'),
        ]

        for key, value in default_settings:
            cursor.execute(
                """
                INSERT OR REPLACE INTO settings (key, value) 
                VALUES (?, ?)
                """,
                (key, value)
            )
            print(f"✓ Setting inserted: {key} = {value}")

        conn.commit()
        print("✓ Migration v1 completed successfully")