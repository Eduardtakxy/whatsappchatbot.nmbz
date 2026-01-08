import os

# Read secrets from environment for production safety
SECRET_KEY = os.environ.get("SECRET_KEY") or "dev-secret-change-this"
ALGORITHM = os.environ.get("JWT_ALGORITHM", "HS256")
# Access token expiry in minutes
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.environ.get("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
