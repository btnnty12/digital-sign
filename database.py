#!/usr/bin/env python3
"""
Database module untuk tracking dan menyimpan riwayat eksekusi sistem DSA.
Menggunakan SQLite untuk simplicity dan portability.
"""

import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Any, Optional
from contextlib import contextmanager

DB_PATH = os.path.join(os.path.dirname(__file__), "history.db")


@contextmanager
def get_db_connection():
    """Context manager untuk koneksi database SQLite."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def init_db():
    """Inisialisasi database dan buat tabel jika belum ada."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        # Tabel untuk menyimpan riwayat operasi
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                operation_type TEXT NOT NULL,
                operation_name TEXT NOT NULL,
                input_data TEXT,
                output_data TEXT,
                execution_time_ms REAL,
                status TEXT NOT NULL DEFAULT 'success',
                error_message TEXT,
                additional_info TEXT
            )
        """)
        
        # Tabel untuk menyimpan statistik
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS statistics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                operation_type TEXT NOT NULL,
                operation_name TEXT NOT NULL,
                total_executions INTEGER DEFAULT 0,
                total_time_ms REAL DEFAULT 0.0,
                last_execution TEXT
            )
        """)

        # Pastikan kombinasi operation_type + operation_name unik agar ON CONFLICT bekerja.
        # Bersihkan duplikat lama jika ada sebelum membuat unique index.
        cursor.execute("""
            DELETE FROM statistics
            WHERE rowid NOT IN (
                SELECT MIN(rowid)
                FROM statistics
                GROUP BY operation_type, operation_name
            )
        """)
        cursor.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS idx_statistics_operation
            ON statistics(operation_type, operation_name)
        """)
        
        conn.commit()


def add_history(
    operation_type: str,
    operation_name: str,
    input_data: Optional[str] = None,
    output_data: Optional[str] = None,
    execution_time_ms: Optional[float] = None,
    status: str = "success",
    error_message: Optional[str] = None,
    additional_info: Optional[str] = None
) -> int:
    """
    Tambahkan record ke history.
    
    Args:
        operation_type: Tipe operasi (e.g., 'key-gen', 'sign', 'verify', 'hash')
        operation_name: Nama operasi yang lebih deskriptif
        input_data: Data input (bisa dipotong untuk preview)
        output_data: Data output (bisa dipotong untuk preview)
        execution_time_ms: Waktu eksekusi dalam milliseconds
        status: Status ('success', 'error', 'warning')
        error_message: Pesan error jika ada
        additional_info: Informasi tambahan dalam JSON atau text
        
    Returns:
        ID dari record yang baru ditambahkan
    """
    timestamp = datetime.now().isoformat()
    
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO history 
            (timestamp, operation_type, operation_name, input_data, output_data, 
             execution_time_ms, status, error_message, additional_info)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            timestamp,
            operation_type,
            operation_name,
            input_data[:500] if input_data else None,  # Limit untuk preview
            output_data[:500] if output_data else None,  # Limit untuk preview
            execution_time_ms,
            status,
            error_message,
            additional_info
        ))
        
        record_id = cursor.lastrowid
        
        # Update statistics
        cursor.execute("""
            INSERT INTO statistics (operation_type, operation_name, total_executions, total_time_ms, last_execution)
            VALUES (?, ?, 1, ?, ?)
            ON CONFLICT(operation_type, operation_name) 
            DO UPDATE SET 
                total_executions = total_executions + 1,
                total_time_ms = total_time_ms + ?,
                last_execution = ?
        """, (
            operation_type,
            operation_name,
            execution_time_ms or 0,
            timestamp,
            execution_time_ms or 0,
            timestamp
        ))
        
        conn.commit()
    
    return record_id


def get_all_history(limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
    """
    Ambil semua riwayat dengan pagination.
    
    Args:
        limit: Jumlah record per halaman
        offset: Offset untuk pagination
        
    Returns:
        List of history records
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM history 
            ORDER BY timestamp DESC 
            LIMIT ? OFFSET ?
        """, (limit, offset))
        
        return [dict(row) for row in cursor.fetchall()]


def get_history_by_type(operation_type: str, limit: int = 50, offset: int = 0) -> List[Dict[str, Any]]:
    """
    Ambil riwayat berdasarkan tipe operasi.
    
    Args:
        operation_type: Tipe operasi (e.g., 'sign', 'verify', 'hash')
        limit: Jumlah record per halaman
        offset: Offset untuk pagination
        
    Returns:
        List of history records
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM history 
            WHERE operation_type = ?
            ORDER BY timestamp DESC 
            LIMIT ? OFFSET ?
        """, (operation_type, limit, offset))
        
        return [dict(row) for row in cursor.fetchall()]


def get_history_count(operation_type: Optional[str] = None) -> int:
    """
    Hitung total records dalam history.
    
    Args:
        operation_type: Filter by type (optional)
        
    Returns:
        Total count
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        if operation_type:
            cursor.execute("SELECT COUNT(*) FROM history WHERE operation_type = ?", (operation_type,))
        else:
            cursor.execute("SELECT COUNT(*) FROM history")
        
        return cursor.fetchone()[0]


def get_statistics() -> List[Dict[str, Any]]:
    """
    Ambil statistik semua operasi.
    
    Returns:
        List of statistics records
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT 
                operation_type,
                operation_name,
                total_executions,
                total_time_ms,
                ROUND(total_time_ms / total_executions, 3) as avg_time_ms,
                last_execution
            FROM statistics 
            ORDER BY total_executions DESC
        """)
        
        return [dict(row) for row in cursor.fetchall()]


def get_history_by_date(start_date: str, end_date: str) -> List[Dict[str, Any]]:
    """
    Ambil riwayat berdasarkan range tanggal (ISO format).
    
    Args:
        start_date: Tanggal awal (ISO format)
        end_date: Tanggal akhir (ISO format)
        
    Returns:
        List of history records
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM history 
            WHERE timestamp BETWEEN ? AND ?
            ORDER BY timestamp DESC
        """, (start_date, end_date))
        
        return [dict(row) for row in cursor.fetchall()]


def clear_history(keep_days: Optional[int] = None) -> int:
    """
    Hapus riwayat (opsional: hanya yang lebih tua dari N hari).
    
    Args:
        keep_days: Jika None, hapus semua. Jika int, hapus yang lebih tua dari N hari.
        
    Returns:
        Jumlah records yang dihapus
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        if keep_days is None:
            cursor.execute("DELETE FROM history")
            cursor.execute("DELETE FROM statistics")
        else:
            cursor.execute("""
                DELETE FROM history 
                WHERE timestamp < datetime('now', '-' || ? || ' days')
            """, (keep_days,))
        
        deleted = cursor.rowcount
        conn.commit()
    
    return deleted


def get_history_detail(history_id: int) -> Optional[Dict[str, Any]]:
    """
    Ambil detail lengkap satu record history.
    
    Args:
        history_id: ID dari history record
        
    Returns:
        Record detail atau None jika tidak ditemukan
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM history WHERE id = ?", (history_id,))
        row = cursor.fetchone()
        return dict(row) if row else None


def export_history_csv(filename: str) -> bool:
    """
    Export history ke file CSV.
    
    Args:
        filename: Path file CSV yang akan dibuat
        
    Returns:
        True jika berhasil, False jika error
    """
    try:
        import csv
        
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM history ORDER BY timestamp DESC")
            rows = cursor.fetchall()
        
        if not rows:
            return False
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            # Header
            writer.writerow([description[0] for description in cursor.description])
            # Data
            for row in rows:
                writer.writerow(row)
        
        return True
    except Exception:
        return False


if __name__ == "__main__":
    # Test database
    init_db()
    print("Database initialized at:", DB_PATH)
