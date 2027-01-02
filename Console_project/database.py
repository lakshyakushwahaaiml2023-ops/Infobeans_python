import re
import threading
import mysql.connector
from mysql.connector import Error
from constants import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME
from customErrors import DatabaseError


def sanitize_table_name(planet_name):
    """Convert a planet name into a safe MySQL table name like 'planet_earth'."""
    cleaned = re.sub(r"[^a-zA-Z0-9_]", "_", planet_name.strip().lower())
    cleaned = re.sub(r"_+", "_", cleaned).strip("_")
    if not cleaned:
        raise ValueError("Planet name cannot produce a valid table name")
    return f"planet_{cleaned}"


class DatabaseManager:
    """Thread-safe MySQL helper for storing stars and per-planet trajectories."""

    def __init__(self, host=DB_HOST, user=DB_USER, password=DB_PASSWORD, database=DB_NAME):
        self.__host = host
        self.__user = user
        self.__password = password
        self.__database = database
        self.__lock = threading.Lock()
        self.__conn = None
        self.__created_tables = set()
        self.connect()

    def connect(self):
        try:
            # Ensure the database exists first
            bootstrap = mysql.connector.connect(
                host=self.__host,
                user=self.__user,
                password=self.__password,
            )
            cur = bootstrap.cursor()
            cur.execute(f"CREATE DATABASE IF NOT EXISTS `{self.__database}`")
            cur.close()
            bootstrap.close()

            self.__conn = mysql.connector.connect(
                host=self.__host,
                user=self.__user,
                password=self.__password,
                database=self.__database,
            )
            self._create_stars_table()
        except Error as e:
            raise DatabaseError(f"MySQL connection failed: {e}")

    def _create_stars_table(self):
        query = """
            CREATE TABLE IF NOT EXISTS stars (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL UNIQUE,
                mass DOUBLE NOT NULL,
                x DOUBLE NOT NULL DEFAULT 0,
                y DOUBLE NOT NULL DEFAULT 0,
                radius DOUBLE NOT NULL DEFAULT 10,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """
        with self.__lock:
            cur = self.__conn.cursor()
            cur.execute(query)
            self.__conn.commit()
            cur.close()

    def save_star(self, star):
        """Insert or update an individual star in the `stars` table."""
        query = """
            INSERT INTO stars (name, mass, x, y, radius)
            VALUES (%s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                mass = VALUES(mass),
                x = VALUES(x),
                y = VALUES(y),
                radius = VALUES(radius)
        """
        try:
            with self.__lock:
                cur = self.__conn.cursor()
                cur.execute(query, (star.name, star.mass, star.pos[0], star.pos[1], star.radius))
                self.__conn.commit()
                cur.close()
        except Error as e:
            raise DatabaseError(f"Failed to save star '{star.name}': {e}")

    def ensure_planet_table(self, planet_name):
        """Create a dedicated trajectory table for a planet if it doesn't exist."""
        table = sanitize_table_name(planet_name)
        if table in self.__created_tables:
            return table

        query = f"""
            CREATE TABLE IF NOT EXISTS `{table}` (
                id INT AUTO_INCREMENT PRIMARY KEY,
                step_num INT NOT NULL,
                x DOUBLE NOT NULL,
                y DOUBLE NOT NULL,
                vx DOUBLE NOT NULL,
                vy DOUBLE NOT NULL,
                distance DOUBLE NOT NULL,
                mass DOUBLE NOT NULL,
                star_name VARCHAR(100) NOT NULL,
                recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """
        try:
            with self.__lock:
                cur = self.__conn.cursor()
                cur.execute(query)
                self.__conn.commit()
                cur.close()
                self.__created_tables.add(table)
            return table
        except Error as e:
            raise DatabaseError(f"Failed to create table '{table}': {e}")

    def log_trajectory(self, planet, star_name):
        """Insert one trajectory snapshot into the planet's own table."""
        table = self.ensure_planet_table(planet.name)
        pos = planet.get_pos
        vel = planet.get_vel
        dist = planet.distance()

        query = f"""
            INSERT INTO `{table}` (step_num, x, y, vx, vy, distance, mass, star_name)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        try:
            with self.__lock:
                cur = self.__conn.cursor()
                cur.execute(
                    query,
                    (
                        planet.step_count,
                        float(pos[0]),
                        float(pos[1]),
                        float(vel[0]),
                        float(vel[1]),
                        float(dist),
                        float(planet.mass),
                        star_name,
                    ),
                )
                self.__conn.commit()
                cur.close()
        except Error as e:
            raise DatabaseError(f"Failed to log trajectory for '{planet.name}': {e}")

    def get_stars(self):
        """Return all saved stars from the `stars` table."""
        try:
            with self.__lock:
                cur = self.__conn.cursor()
                cur.execute("SELECT id, name, mass, x, y, radius, created_at FROM stars ORDER BY id")
                rows = cur.fetchall()
                cur.close()
            return rows
        except Error as e:
            raise DatabaseError(f"Failed to fetch stars: {e}")

    def get_planet_trajectory(self, planet_name, limit=10):
        """Return the latest trajectory rows for a planet from its own table."""
        table = sanitize_table_name(planet_name)
        try:
            with self.__lock:
                cur = self.__conn.cursor()
                cur.execute(
                    f"SELECT step_num, x, y, vx, vy, distance, star_name, recorded_at "
                    f"FROM `{table}` ORDER BY id DESC LIMIT %s",
                    (int(limit),),
                )
                rows = cur.fetchall()
                cur.close()
            return table, rows
        except Error as e:
            raise DatabaseError(f"Failed to fetch trajectory from '{table}': {e}")

    def close(self):
        with self.__lock:
            if self.__conn is not None and self.__conn.is_connected():
                self.__conn.close()
                self.__conn = None
