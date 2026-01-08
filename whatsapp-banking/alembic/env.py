from logging.config import fileConfig
import os
import sys

from sqlalchemy import engine_from_config, pool

from alembic import context

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
fileConfig(config.config_file_name)

# ensure project root is on sys.path so models can be imported
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from models import Base as ModelsBase

target_metadata = ModelsBase.metadata

# If sqlalchemy.url is not set in alembic.ini use DATABASE_URL env var
if not config.get_main_option("sqlalchemy.url"):
	url = os.environ.get("DATABASE_URL")
	if url:
		config.set_main_option("sqlalchemy.url", url)


def run_migrations_offline():
	url = config.get_main_option("sqlalchemy.url") or os.environ.get("DATABASE_URL")
	context.configure(url=url, target_metadata=target_metadata, literal_binds=True)

	with context.begin_transaction():
		context.run_migrations()


def run_migrations_online():
	connectable = engine_from_config(
		config.get_section(config.config_ini_section),
		prefix="sqlalchemy.",
		poolclass=pool.NullPool,
	)

	with connectable.connect() as connection:
		context.configure(connection=connection, target_metadata=target_metadata)

		with context.begin_transaction():
			context.run_migrations()


if context.is_offline_mode():
	run_migrations_offline()
else:
	run_migrations_online()
