import pytest
from etl_tester.db_helper import DataBaseHelper
from etl_tester.validation import validate_row_count

@pytest.fixture(scope="module")
def db():
    db = DataBaseHelper(host="localhost", user="root", password="pass", database="etl_db")
    yield db
    db.close()

def test_row_count(db):
    src_count = db.row_count("source_table")
    tgt_count = db.row_count("target_table")
    validate_row_count(src_count, tgt_count)
