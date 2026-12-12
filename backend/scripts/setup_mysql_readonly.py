import secrets
from pathlib import Path
from dotenv import dotenv_values
import pymysql

env_file = Path("../.env.docker")
config = dotenv_values(env_file)

root_password = config.get("MYSQL_ROOT_PASSWORD")
if not root_password:
    raise RuntimeError("MySQL root password is missing.")

readonly_password = secrets.token_urlsafe(32)

connection = pymysql.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password=root_password,
    database="querycraft_db",
    autocommit=True,
)

try:
    with connection.cursor() as cursor:
        cursor.execute(
            "CREATE USER IF NOT EXISTS 'qc_readonly'@'%%' IDENTIFIED BY %s",
            (readonly_password,),
        )
        cursor.execute(
            "ALTER USER 'qc_readonly'@'%%' IDENTIFIED BY %s",
            (readonly_password,),
        )
        cursor.execute(
            "GRANT SELECT ON querycraft_db.* TO 'qc_readonly'@'%' "
        )
finally:
    connection.close()

lines = env_file.read_text().splitlines()
updated = False

for index, line in enumerate(lines):
    if line.startswith("MYSQL_READONLY_PASSWORD="):
        lines[index] = f"MYSQL_READONLY_PASSWORD={readonly_password}"
        updated = True
        break

if not updated:
    lines.append(f"MYSQL_READONLY_PASSWORD={readonly_password}")

env_file.write_text("\n".join(lines) + "\n")

print("MySQL read-only account configured successfully.")
print("Password saved securely. No credentials displayed.")
