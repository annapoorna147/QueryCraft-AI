from pathlib import Path
from getpass import getpass
from dotenv import dotenv_values

env_file = Path("../.env.docker")
config = dotenv_values(env_file)

password = getpass("Enter your PostgreSQL qc_readonly password: ")

if not password:
    raise ValueError("Password cannot be empty.")

lines = env_file.read_text().splitlines()
key = "POSTGRES_READONLY_PASSWORD="
updated = False

for index, line in enumerate(lines):
    if line.startswith(key):
        lines[index] = key + password
        updated = True
        break

if not updated:
    lines.append(key + password)

env_file.write_text("\n".join(lines) + "\n")

print("PostgreSQL read-only password saved securely.")
print("MySQL read-only password configured:", bool(config.get("MYSQL_READONLY_PASSWORD")))
