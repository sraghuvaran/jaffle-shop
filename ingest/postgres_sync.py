"""A SQL database.

dlt pipeline run by DataKiln. It loads into the staging schema of the warehouse of the
environment it runs in: DataKiln sets the destination and its credentials, so the
pipeline names no destination. Put secrets in the environment's variables, named the dlt way (see below).
Run it from the Ingestion page, the IDE, or as a step of a job before dbt builds.
"""
import dlt
from dlt.sources.sql_database import sql_database

# Docs: https://dlthub.com/docs/dlt-ecosystem/verified-sources/sql_database
# Add the secret SOURCES__POSTGRES_SYNC__CREDENTIALS to the environment, for example
# postgresql://user:password@host:5432/app_db (needs SQLAlchemy and the database's driver).
source = sql_database(
    credentials=dlt.secrets["sources.postgres_sync.credentials"],
    table_names=["customers", "orders"],  # leave out to load every table
)

if __name__ == "__main__":
    pipeline = dlt.pipeline(pipeline_name="postgres_sync", dataset_name="raw", progress="log")
    print(pipeline.run(source, write_disposition="replace"))
