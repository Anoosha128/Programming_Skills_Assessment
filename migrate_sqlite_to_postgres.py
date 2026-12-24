
import os
from pathlib import Path

from sqlalchemy import create_engine, MetaData, select, func, text

from app import create_app
from app.models import db


# Check that Neon connection string is available
if not os.environ.get("DATABASE_URL"):
    raise RuntimeError("DATABASE_URL environment variable is missing.")

# Find the original SQLite database
base_folder = Path(__file__).resolve().parent
sqlite_path = base_folder / "instance" / "assessment.db"

if not sqlite_path.exists():
    raise FileNotFoundError(f"SQLite database not found: {sqlite_path}")

# Connect to the local SQLite database
source_engine = create_engine(
    f"sqlite:///{sqlite_path.as_posix()}"
)

# Connect to Neon PostgreSQL through Flask
app = create_app()

with app.app_context():

    target_engine = db.engine

    # Read table structures from both databases
    source_metadata = MetaData()
    source_metadata.reflect(bind=source_engine)

    target_metadata = MetaData()
    target_metadata.reflect(bind=target_engine)

    required_tables = ["users", "languages", "questions"]

    # Make sure all required tables exist
    for table_name in required_tables:
        if table_name not in source_metadata.tables:
            raise RuntimeError(f"Source table missing: {table_name}")

        if table_name not in target_metadata.tables:
            raise RuntimeError(f"Target table missing: {table_name}")

    # Never overwrite existing Neon data
    with target_engine.connect() as connection:
        for table_name in required_tables:
            table = target_metadata.tables[table_name]

            count = connection.execute(
                select(func.count()).select_from(table)
            ).scalar_one()

            if count > 0:
                raise RuntimeError(
                    f"Neon table '{table_name}' is not empty. "
                    "Migration stopped to protect existing data."
                )

    # Copy records in foreign-key dependency order
    copied_counts = {}

    with source_engine.connect() as source_connection:
        with target_engine.begin() as target_connection:

            for source_table in source_metadata.sorted_tables:

                table_name = source_table.name

                if table_name not in required_tables:
                    continue

                target_table = target_metadata.tables[table_name]

                records = source_connection.execute(
                    select(source_table)
                ).mappings().all()

                if records:
                    target_connection.execute(
                        target_table.insert(),
                        [dict(record) for record in records]
                    )

                copied_counts[table_name] = len(records)

            # Reset PostgreSQL ID sequences after preserving original IDs
            for table_name in required_tables:

                target_connection.execute(
                    text(f"""
                        SELECT setval(
                            pg_get_serial_sequence('{table_name}', 'id'),
                            COALESCE(
                                (SELECT MAX(id) FROM {table_name}),
                                1
                            ),
                            EXISTS (
                                SELECT 1 FROM {table_name}
                            )
                        )
                    """)
                )

    print("\nDATABASE MIGRATION SUCCESSFUL!")

    for table_name, count in copied_counts.items():
        print(f"{table_name}: {count} records copied")

source_engine.dispose()

print("\nYour original SQLite database was not changed.")


