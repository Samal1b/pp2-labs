from con import make_connection



CREATE_TABLE_NEW="""CREATE TABLE NEW(
NEW_ID INT PRIMARY KEY,
NAME VARCHAR(100));"""



def create_table_new(conn):
    with conn.cursor() as cur:
        cur.execute(CREATE_TABLE_NEW)
    conn.commit()

