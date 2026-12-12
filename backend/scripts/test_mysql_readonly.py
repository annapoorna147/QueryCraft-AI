from pathlib import Path
from dotenv import dotenv_values
import pymysql

config = dotenv_values(Path("../.env.docker"))

connection = pymysql.connect(
    host="127.0.0.1",
    port=3306,
    user="qc_readonly",
    password=config["MYSQL_READONLY_PASSWORD"],
    database="querycraft_db",
)

try:
    with connection.cursor() as cursor:
        cursor.execute("SELECT name, salary FROM employees")
        rows = cursor.fetchall()

        print("SELECT successful:", len(rows), "records")

        try:
            cursor.execute("DELETE FROM employees WHERE id = 101")
            raise AssertionError("DELETE was unexpectedly allowed.")
        except pymysql.err.OperationalError as error:
            if error.args[0] != 1142:
                raise
            print("DELETE blocked: permission denied")
finally:
    connection.close()

print("MYSQL READ-ONLY TEST PASSED")
