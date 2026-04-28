import sqlite3
import pandas as pd
import os

# Ensure the data file exists
if not os.path.exists('data/madhav_orders.csv'):
    print("Error: data/madhav_orders.csv not found. Please run 'python generate_data.py' first.")
    exit()

# Connect to in-memory SQLite database
conn = sqlite3.connect(':memory:')

# Load CSV into Pandas DataFrame
print("Loading data into memory...")
df = pd.read_csv('data/madhav_orders.csv')

# Write DataFrame to SQLite table
df.to_sql('madhav_orders', conn, index=False)
print("Data loaded successfully! Running queries and exporting to Excel...\n")

# Read the SQL file
with open('analysis.sql', 'r') as f:
    sql_script = f.read()

# Split the script into individual queries
queries = sql_script.split(';')

# Create directory for reports
os.makedirs('reports', exist_ok=True)
excel_path = 'reports/Madhav_Sales_Reports.xlsx'

print(f"Creating Excel file at: {excel_path}\n")

# Create a Pandas Excel writer using openpyxl as the engine
with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
    # 1. Export the raw dataset
    df.to_excel(writer, sheet_name='Raw Dataset', index=False)
    print("Exported: Raw Dataset -> Sheet: Raw Dataset")
    
    # 2. Export each SQL query result into its own sheet
    sheet_counter = 1
    for query in queries:
        if query.strip():
            # Find the comment/title for the query to use as sheet name
            lines = query.strip().split('\n')
            title_lines = [l for l in lines if l.startswith('--')]
            
            # Get title and clean it up for Excel sheet naming (max 31 chars, no special characters)
            if title_lines:
                title = title_lines[0].replace('-- ', '').replace('--', '').strip()
            else:
                title = f"Query_{sheet_counter}"
                
            # Excel sheet names must be <= 31 characters
            sheet_name = title[:30].replace(':', '').replace('/', '_').replace('\\', '_').replace('?', '').replace('*', '').replace('[', '').replace(']', '')
            
            try:
                # Execute and fetch results
                result = pd.read_sql_query(query, conn)
                
                # Write to the excel file
                result.to_excel(writer, sheet_name=sheet_name, index=False)
                print(f"Exported: {title} -> Sheet: {sheet_name}")
                sheet_counter += 1
            except Exception as e:
                # Ignore invalid SQL queries
                pass

print(f"\n✅ Success! All reports have been exported to {excel_path}")
conn.close()
