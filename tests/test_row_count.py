import pytest
from etl_tester.db_helper import DataBaseHelper
from etl_tester.validation import validate_row_count

@pytest.fixture(scope="module")
def db():
    db = DataBaseHelper("localhost", "root", "Manish@123", "manesh")
    yield db
    db.close()

def test_row_count(db):
    src_count = db.row_count("student")
    tgt_count = db.row_count("student_backup")

    validate_row_count(src_count, tgt_count)
