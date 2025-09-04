from etl_tester.db_helper import DataBaseHelper
from etl_tester.validation import validate_data

def test_data():
    db = DataBaseHelper("localhost", "root", "pass", "etl_db")
    src_df = db.fetch_rows("SELECT id, name, amount FROM source_table")
    tgt_df = db.fetch_rows("SELECT id, name, amount FROM target_table")
    validate_data(src_df, tgt_df, key_cols=["id"])
    db.close()
