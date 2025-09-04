from etl_tester.db_helper import DataBaseHelper
from etl_tester.validation import validate_data

def test_data():
    db = DataBaseHelper("localhost", "root", "Manish@123", "manesh")
    # src_df = db.fetch_rows("SELECT id, name, amount FROM student")
    # tgt_df = db.fetch_rows("SELECT id, name, amount FROM student_backup")

    src_df = db.fetch_rows("SELECT st_id, st_name, st_class, st_email FROM student")
    tgt_df = db.fetch_rows("SELECT st_id, st_name, st_class, st_email FROM student_backup")

    validate_data(src_df, tgt_df, key_cols=["st_id"])
    db.close()

