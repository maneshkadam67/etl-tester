from etl_tester.db_helper import DataBaseHelper
from etl_tester.validation import validate_schema

def test_schema():
    db = DataBaseHelper("localhost", "root", "pass", "etl_db")
    src_df = db.fetch_rows("SELECT * FROM source_table LIMIT 10")
    tgt_df = db.fetch_rows("SELECT * FROM target_table LIMIT 10")
    validate_schema(src_df, tgt_df)
    db.close()
