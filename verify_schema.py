"""
Database schema verification script
Shows the actual table structure created by SQLAlchemy
"""

import sqlalchemy as sa
from sqlalchemy import inspect, MetaData
from database import engine

def show_table_structure():
    """Display all tables and their columns"""
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    
    print("\n" + "="*70)
    print("DATABASE SCHEMA STRUCTURE")
    print("="*70)
    
    if not tables:
        print("[ERROR] No tables found. Run init_db() first.")
        return
    
    for table_name in tables:
        print(f"\n[TABLE] TABLE: {table_name.upper()}")
        print("-" * 70)
        
        columns = inspector.get_columns(table_name)
        for col in columns:
            col_type = str(col['type'])
            nullable = "NULL" if col['nullable'] else "NOT NULL"
            default = f" DEFAULT {col['default']}" if col['default'] else ""
            print(f"  - {col['name']:<20} {col_type:<25} {nullable}{default}")
        
        # Show primary keys
        pk = inspector.get_pk_constraint(table_name)
        if pk['constrained_columns']:
            print(f"\n  [PK] Primary Key: {', '.join(pk['constrained_columns'])}")
        
        # Show foreign keys
        fks = inspector.get_foreign_keys(table_name)
        if fks:
            print(f"\n  [FK] Foreign Keys:")
            for fk in fks:
                print(f"     {fk['constrained_columns']} → {fk['referred_table']}.{fk['referred_columns']}")


def create_sql_from_models():
    """Show the SQL that SQLAlchemy will create"""
    from models import Base
    
    print("\n" + "="*70)
    print("SQL CREATION SCRIPT")
    print("="*70 + "\n")
    
    print(sa.schema.CreateTable(Base.metadata.tables['orders']).compile(engine))
    print(";")


if __name__ == "__main__":
    print("\n[INFO] Verifying database structure...\n")
    
    # Initialize database
    from database import init_db
    try:
        init_db()
        print("[OK] Database initialized")
    except Exception as e:
        print(f"[INFO] Database may already exist: {e}")
    
    # Show structure
    show_table_structure()
    
    print("\n" + "="*70)
    print("[OK] Schema verification complete")
    print("="*70 + "\n")
