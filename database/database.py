"""
Database layer for SQLite operations.
Handles connection, schema management, and basic CRUD operations.
"""

import sqlite3
import json
import os
from pathlib import Path
from typing import Optional, Any, Dict, List, Tuple, Union
from datetime import datetime
from contextlib import contextmanager

from utils.logger import get_logger
from config.settings import get_settings
from config.constants import TradingMode

logger = get_logger(__name__)


class Database:
    """
    Main database manager for SQLite operations.
    Provides connection management, schema initialization, and query execution.
    """

    _instances: Dict[str, 'Database'] = {}

    def __new__(cls, db_path: str):
        """Singleton per database path."""
        if db_path not in cls._instances:
            instance = super().__new__(cls)
            cls._instances[db_path] = instance
        return cls._instances[db_path]

    def __init__(self, db_path: str):
        """
        Initialize database connection.

        Args:
            db_path: Path to SQLite database file
        """
        if hasattr(self, '_initialized'):
            return

        self._initialized = True
        self.db_path = Path(db_path)
        self._connection: Optional[sqlite3.Connection] = None

        # Ensure data directory exists
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        logger.info(f"Database initialized: {self.db_path}")

    @contextmanager
    def get_connection(self):
        """
        Get a database connection with context manager.
        Automatically handles commits and rollbacks.
        """
        conn = self._get_connection()
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            logger.error(f"Database error, rolling back: {e}")
            raise
        finally:
            conn.close()
            self._connection = None

    def _get_connection(self) -> sqlite3.Connection:
        """Get or create a database connection."""
        if self._connection is None:
            self._connection = sqlite3.connect(
                str(self.db_path),
                detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES
            )
            self._connection.row_factory = sqlite3.Row

            # Enable foreign keys
            self._connection.execute("PRAGMA foreign_keys = ON")

            # Enable WAL mode for better concurrency
            self._connection.execute("PRAGMA journal_mode = WAL")

            # Set timeout for busy connections
            self._connection.execute("PRAGMA busy_timeout = 5000")

        return self._connection

    def execute(self, query: str, params: tuple = ()) -> sqlite3.Cursor:
        """
        Execute a query and return cursor.

        Args:
            query: SQL query string
            params: Query parameters

        Returns:
            sqlite3.Cursor: Query cursor
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            return cursor

    def execute_many(self, query: str, params_list: List[tuple]) -> int:
        """
        Execute a query with multiple parameter sets.

        Args:
            query: SQL query string
            params_list: List of parameter tuples

        Returns:
            int: Number of rows affected
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.executemany(query, params_list)
            return cursor.rowcount

    def fetch_one(self, query: str, params: tuple = ()) -> Optional[sqlite3.Row]:
        """
        Fetch a single row from the database.

        Args:
            query: SQL query string
            params: Query parameters

        Returns:
            Optional[sqlite3.Row]: Query result or None
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            return cursor.fetchone()

    def fetch_all(self, query: str, params: tuple = ()) -> List[sqlite3.Row]:
        """
        Fetch all rows from the database.

        Args:
            query: SQL query string
            params: Query parameters

        Returns:
            List[sqlite3.Row]: Query results
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            return cursor.fetchall()

    def insert(self, table: str, data: Dict[str, Any]) -> int:
        """
        Insert a record into the database.

        Args:
            table: Table name
            data: Dictionary of column-value pairs

        Returns:
            int: Last inserted row ID
        """
        columns = ', '.join(data.keys())
        placeholders = ', '.join(['?'] * len(data))
        values = list(data.values())

        query = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"

        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, values)
            return cursor.lastrowid

    def update(self, table: str, data: Dict[str, Any],
               where: Dict[str, Any]) -> int:
        """
        Update records in the database.

        Args:
            table: Table name
            data: Dictionary of column-value pairs to update
            where: Dictionary of column-value pairs for WHERE clause

        Returns:
            int: Number of rows affected
        """
        set_clause = ', '.join([f"{k} = ?" for k in data.keys()])
        where_clause = ' AND '.join([f"{k} = ?" for k in where.keys()])

        values = list(data.values()) + list(where.values())
        query = f"UPDATE {table} SET {set_clause} WHERE {where_clause}"

        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, values)
            return cursor.rowcount

    def delete(self, table: str, where: Dict[str, Any]) -> int:
        """
        Delete records from the database.

        Args:
            table: Table name
            where: Dictionary of column-value pairs for WHERE clause

        Returns:
            int: Number of rows affected
        """
        where_clause = ' AND '.join([f"{k} = ?" for k in where.keys()])
        values = list(where.values())

        query = f"DELETE FROM {table} WHERE {where_clause}"

        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, values)
            return cursor.rowcount

    def table_exists(self, table_name: str) -> bool:
        """
        Check if a table exists in the database.

        Args:
            table_name: Table name to check

        Returns:
            bool: True if table exists
        """
        query = """
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name=?
        """
        result = self.fetch_one(query, (table_name,))
        return result is not None

    def get_table_info(self, table_name: str) -> List[Dict[str, Any]]:
        """
        Get table schema information.

        Args:
            table_name: Table name

        Returns:
            List[Dict[str, Any]]: Table schema information
        """
        query = f"PRAGMA table_info({table_name})"
        rows = self.fetch_all(query)
        return [dict(row) for row in rows]

    def vacuum(self) -> None:
        """Vacuum the database to reclaim space."""
        self.execute("VACUUM")
        logger.info(f"Database vacuumed: {self.db_path}")

    def close(self) -> None:
        """Close the database connection."""
        if self._connection:
            self._connection.close()
            self._connection = None
            logger.info(f"Database connection closed: {self.db_path}")