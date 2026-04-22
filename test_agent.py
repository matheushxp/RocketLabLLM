"""
Test script for E-Commerce Text-to-SQL Agent
"""

import os
import sys
from agent import ECommerceAgent

# Example queries covering all 5 analysis categories
TEST_QUERIES = {
    "sales": [
        "Quais são os 10 produtos mais vendidos?",
        "Qual é a receita total por categoria?",
    ],
    "delivery": [
        "Quantos pedidos temos por status?",
        "Qual é o percentual de pedidos entregues no prazo?",
    ],
    "satisfaction": [
        "Qual é a nota média dos pedidos?",
        "Top 10 vendedores com melhor avaliação",
    ],
    "customers": [
        "Estados com maior volume de pedidos",
        "Qual é o ticket médio por estado?",
    ],
    "sellers": [
        "Quais produtos são mais vendidos por estado?",
        "Categorias com maior taxa de avaliação negativa",
    ],
}


def test_agent():
    """Test the agent with various queries"""
    
    print("=" * 80)
    print("E-Commerce Text-to-SQL Agent - Test Suite")
    print("=" * 80)
    
    # Initialize agent
    try:
        agent = ECommerceAgent(db_path="./banco.db")
        print("\n✅ Agent initialized successfully")
    except Exception as e:
        print(f"\n❌ Failed to initialize agent: {e}")
        sys.exit(1)
    
    # Test schema retrieval
    print("\n" + "=" * 80)
    print("Database Schema")
    print("=" * 80)
    try:
        schema = agent.get_schema_info()
        print(f"✅ Retrieved schema for {len(schema)} tables:")
        for table, info in schema.items():
            print(f"   - {table}: {info['row_count']} rows")
    except Exception as e:
        print(f"❌ Schema retrieval failed: {e}")
    
    # Test queries by category
    for category, queries in TEST_QUERIES.items():
        print("\n" + "=" * 80)
        print(f"Testing {category.upper()} Queries")
        print("=" * 80)
        
        for i, question in enumerate(queries, 1):
            print(f"\n[{category.upper()} {i}] {question}")
            print("-" * 80)
            
            try:
                result = agent.query(question)
                
                if result["success"]:
                    print(f"✅ Query successful")
                    print(f"   Rows returned: {result['row_count']}")
                    print(f"   Query: {result['query']}")
                    
                    # Show first few results
                    if result['results']:
                        print(f"\n   Results (first 3 rows):")
                        for j, row in enumerate(result['results'][:3], 1):
                            print(f"   {j}. {row}")
                    
                    # Show analysis
                    if result['analysis']:
                        print(f"\n   Analysis:")
                        for line in result['analysis'].split('\n')[:5]:
                            if line.strip():
                                print(f"   {line}")
                else:
                    print(f"❌ Query failed: {result['error']}")
                    if 'query' in result and result['query']:
                        print(f"   Generated SQL: {result['query']}")
            
            except Exception as e:
                print(f"❌ Error executing query: {e}")
    
    print("\n" + "=" * 80)
    print("Test Suite Complete")
    print("=" * 80)


def test_single_query(question: str):
    """Test a single query"""
    try:
        agent = ECommerceAgent(db_path="./banco.db")
        result = agent.query(question)
        
        print(f"Question: {question}")
        print(f"Success: {result['success']}")
        if result['success']:
            print(f"Rows: {result['row_count']}")
            print(f"SQL: {result['query']}")
            print(f"\nResults:")
            for row in result['results'][:5]:
                print(f"  {row}")
            if result['analysis']:
                print(f"\nAnalysis:\n{result['analysis']}")
        else:
            print(f"Error: {result['error']}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Test specific query
        query = " ".join(sys.argv[1:])
        test_single_query(query)
    else:
        # Run full test suite
        test_agent()
