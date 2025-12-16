import os
from dotenv import load_dotenv

load_dotenv()

print("DB_PORT =", os.getenv("DB_PORT"))
print("DB_PASS =", os.getenv("DB_PASS"))