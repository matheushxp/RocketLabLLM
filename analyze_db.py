#!/usr/bin/env python
import sqlite3
import os

# Connect to banco.db
db_path = os.path.join(os.path.dirname(__file__), 'banco.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Get all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print("=" * 80)
print("DATABASE SCHEMA ANALYSIS: banco.db")
print("=" * 80)
print()

if not tables:
    print("No tables found in the database.")
else:
    for table_info in tables:
        table_name = table_info[0]
        print(f"\n{'='*80}")
        print(f"TABLE: {table_name}")
        print(f"{'='*80}")
        
        # Get column information
        cursor.execute(f"PRAGMA table_info({table_name});")
        columns = cursor.fetchall()
        
        print("\nColumns:")
        print("-" * 80)
        for col in columns:
            col_id, col_name, col_type, notnull, default_val, pk = col
            pk_marker = 'PRIMARY KEY' if pk else ''
            print(f"  {col_name:<30} {col_type:<15} {pk_marker}")
        
        # Get row count
        cursor.execute(f"SELECT COUNT(*) FROM {table_name};")
        row_count = cursor.fetchone()[0]
        print(f"\nRow Count: {row_count}")
        
        # Get sample rows (up to 3)
        if row_count > 0:
            print("\nSample Rows (up to 3):")
            print("-" * 80)
            cursor.execute(f"SELECT * FROM {table_name} LIMIT 3;")
            rows = cursor.fetchall()
            
            # Print header
            col_names = [col[1] for col in columns]
            header = " | ".join(str(name).ljust(20) for name in col_names)
            print(header)
            print("-" * 80)
            
            # Print rows
            for row in rows:
                row_str = " | ".join(str(val)[:20].ljust(20) if val is not None else "NULL".ljust(20) for val in row)
                print(row_str)
        
        print()

conn.close()
print("=" * 80)
print("END OF SCHEMA ANALYSIS")
print("=" * 80)
