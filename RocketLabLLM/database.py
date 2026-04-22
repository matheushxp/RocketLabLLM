"""
Database module for E-Commerce Text-to-SQL Agent
Handles SQLite connections and schema management
"""

import sqlite3
import os
from typing import List, Dict, Any, Tuple
from contextlib import contextmanager
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DatabaseManager:
    """Manages SQLite database connections and queries"""
    
    def __init__(self, db_path: str = "./banco.db"):
        """Initialize database manager"""
        self.db_path = db_path
        if not os.path.exists(db_path):
            raise FileNotFoundError(f"Database file not found at {db_path}")
        logger.info(f"Database initialized: {db_path}")
    
    @contextmanager
    def get_connection(self):
        """Context manager for database connections"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
        finally:
            conn.close()
    
    def get_schema(self) -> Dict[str, List[Dict[str, str]]]:
        """Get full database schema"""
        schema = {}
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Get all tables
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = cursor.fetchall()
            
            for table in tables:
                table_name = table[0]
                cursor.execute(f"PRAGMA table_info({table_name})")
                columns = cursor.fetchall()
                
                schema[table_name] = [
                    {
                        "name": col[1],
                        "type": col[2],
                        "notnull": col[3],
                        "pk": col[5]
                    }
                    for col in columns
                ]
        
        return schema
    
    def get_table_names(self) -> List[str]:
        """Get all table names"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            return [row[0] for row in cursor.fetchall()]
    
    def get_table_info(self, table_name: str) -> List[Dict[str, Any]]:
        """Get detailed info about a specific table"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            
            # Get row count
            cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
            row_count = cursor.fetchone()[0]
            
            return {
                "name": table_name,
                "row_count": row_count,
                "columns": [
                    {
                        "name": col[1],
                        "type": col[2],
                        "nullable": not col[3],
                        "primary_key": col[5] == 1
                    }
                    for col in columns
                ]
            }
    
    def execute_query(self, query: str, params: Tuple = ()) -> List[Dict[str, Any]]:
        """Execute a SELECT query safely"""
        if not query.strip().upper().startswith("SELECT"):
            raise ValueError("Only SELECT queries are allowed")
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            
            # Get column names
            columns = [description[0] for description in cursor.description]
            
            # Fetch results
            rows = cursor.fetchall()
            return [dict(zip(columns, row)) for row in rows]
    
    def get_sample_data(self, table_name: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Get sample data from a table"""
        query = f"SELECT * FROM {table_name} LIMIT ?"
        return self.execute_query(query, (limit,))


# Schema context for LLM prompts
SCHEMA_CONTEXT = """
## E-Commerce Database Schema

### Tables:

1. **dim_consumidores** (Customers)
   - id_consumidor: Customer ID (Primary Key)
   - nm_consumidor: Customer Name
   - tp_persona_consumidor: Customer Type
   - nm_cidade: City
   - nm_estado: State
   - nm_pais: Country
   - email: Email
   - data_criacao: Creation Date

2. **dim_produtos** (Products)
   - id_produto: Product ID (Primary Key)
   - nm_produto: Product Name
   - ds_produto: Product Description
   - nm_categoria: Category Name
   - vl_preco: Price
   - vl_peso_gramas: Weight (grams)
   - vl_altura_cm: Height (cm)
   - vl_comprimento_cm: Length (cm)
   - vl_largura_cm: Width (cm)

3. **dim_vendedores** (Sellers)
   - id_vendedor: Seller ID (Primary Key)
   - nm_vendedor: Seller Name
   - nm_cidade: City
   - nm_estado: State
   - nm_pais: Country
   - dt_entrada_vendedor: Entry Date

4. **fat_pedidos** (Orders)
   - id_pedido: Order ID (Primary Key)
   - id_consumidor: Customer ID (FK)
   - id_vendedor: Seller ID (FK)
   - dt_pedido: Order Date
   - dt_entrega_prevista: Expected Delivery Date
   - dt_entrega: Actual Delivery Date
   - tp_status_pedido: Order Status
   - vl_frete: Shipping Cost

5. **fat_pedido_total** (Order Totals)
   - id_pedido: Order ID (Primary Key)
   - vl_subtotal: Subtotal
   - vl_desconto: Discount
   - vl_frete: Shipping Cost
   - vl_total: Total Value

6. **fat_itens_pedidos** (Order Items)
   - id_item_pedido: Item ID (Primary Key)
   - id_pedido: Order ID (FK)
   - id_produto: Product ID (FK)
   - id_vendedor: Seller ID (FK)
   - qty_item: Item Quantity
   - vl_unitario: Unit Price
   - vl_total_item: Total Item Value

7. **fat_avaliacoes_pedidos** (Order Ratings)
   - id_avaliacao: Rating ID (Primary Key)
   - id_pedido: Order ID (FK)
   - vl_nota_avaliacao: Rating (1-5)
   - ds_comentario_avaliacao: Comment
   - dt_avaliacao: Rating Date
   - id_vendedor: Seller ID (FK)

### Common Queries:

- Top products: SELECT id_produto, nm_produto, COUNT(*) as qty FROM fat_itens_pedidos...
- Revenue by category: SELECT nm_categoria, SUM(vl_total_item)...
- Orders by status: SELECT tp_status_pedido, COUNT(*) as qty...
- Average rating: SELECT AVG(vl_nota_avaliacao) FROM fat_avaliacoes_pedidos...
- On-time delivery: Check dt_entrega <= dt_entrega_prevista
"""
