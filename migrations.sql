"""
Simple database migration for Week 1
Just the core orders table
"""

# Simple Orders table
CREATE_ORDERS = """
CREATE TABLE IF NOT EXISTS orders (
    id SERIAL PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    status VARCHAR(50) DEFAULT 'PLACED',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""

# Create index for faster queries
CREATE_INDEXES = """
CREATE INDEX IF NOT EXISTS idx_orders_status ON orders(status);
CREATE INDEX IF NOT EXISTS idx_orders_created_at ON orders(created_at);
"""

# Combined migration script
ALL_MIGRATIONS = f"""
{CREATE_ORDERS}
{CREATE_INDEXES}
"""

if __name__ == "__main__":
    print("="*70)
    print("SUPABASE SQL MIGRATIONS - WEEK 1 (SIMPLE SCHEMA)")
    print("="*70)
    print("\nCopy and paste the following into Supabase SQL Editor:\n")
    print(ALL_MIGRATIONS)
    print("\n" + "="*70)
    print("✓ Orders table will be created")
    print("="*70)
