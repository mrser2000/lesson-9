from sqlalchemy import create_engine 


db_connection_string = "postgresql://myuser:mypassword@localhost:5432/mydatabase"
db = create_engine(db_connection_string)

def test_db_connection():
	names = db.table_names()
	assert names[1] == 'users'