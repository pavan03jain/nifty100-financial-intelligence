import pandas as pd
from typing import List, Dict

class DataValidator:
    def __init__(self):
        self.failures: List[Dict] = []
        
    def log_failure(self, rule_id: str, severity: str, table: str, row_id: str, issue: str):
        """Logs a DQ violation to be exported later."""
        self.failures.append({
            "Rule_ID": rule_id,
            "Severity": severity,
            "Table": table,
            "Row_Identifier": row_id,
            "Issue": issue
        })

    # --- CRITICAL RULES ---
    def check_pk_uniqueness(self, df: pd.DataFrame, pk_columns: List[str], table_name: str) -> bool:
        """DQ-01 & DQ-02: Ensures Primary Keys are absolutely unique."""
        if df.empty:
            return True
            
        duplicates = df[df.duplicated(subset=pk_columns, keep=False)]
        if not duplicates.empty:
            for idx, row in duplicates.iterrows():
                row_id = " | ".join([f"{col}: {row[col]}" for col in pk_columns])
                self.log_failure("DQ-01/02", "CRITICAL", table_name, row_id, "Duplicate Primary Key detected.")
            return False
        return True

    # --- WARNING RULES ---
    def check_positive_sales(self, df: pd.DataFrame, sales_col: str, pk_col: str) -> None:
        """DQ-06: Flags if a company reports negative sales."""
        if sales_col in df.columns:
            negatives = df[df[sales_col] < 0]
            for idx, row in negatives.iterrows():
                self.log_failure("DQ-06", "WARNING", "ProfitAndLoss", str(row.get(pk_col, 'Unknown')), f"Negative sales reported: {row[sales_col]}")

    def export_audit_log(self, filepath: str = "output/validation_failures.csv"):
        """Exports all failures to the sprint deliverable format."""
        if not self.failures:
            # Create an empty success file with headers if no errors
            pd.DataFrame(columns=["Rule_ID", "Severity", "Table", "Row_Identifier", "Issue"]).to_csv(filepath, index=False)
            print(f"Validation clean. Empty audit log saved to {filepath}")
        else:
            df_failures = pd.DataFrame(self.failures)
            df_failures.to_csv(filepath, index=False)
            print(f"Validation completed with {len(self.failures)} issues. Log saved to {filepath}")