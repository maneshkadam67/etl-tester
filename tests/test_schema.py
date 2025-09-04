from etl_tester.db_helper import DataBaseHelper
from etl_tester.validation import validate_schema

def test_schema():
    db = DataBaseHelper("localhost", "root", "Manish@123", "manesh")
    src_df = db.fetch_rows("SELECT * FROM student LIMIT 10")
    tgt_df = db.fetch_rows("SELECT * FROM student_backup LIMIT 10")
    validate_schema(src_df, tgt_df)
    db.close()
