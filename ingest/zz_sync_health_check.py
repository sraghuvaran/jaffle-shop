"""Custom Python source.

dlt pipeline run by DataKiln. It loads into the raw_zz_sync_health_check schema of the warehouse of the
environment it runs in: DataKiln sets the destination and its credentials, so the
pipeline names no destination. Put secrets in the environment's variables, named the dlt way (see below).
Run it from the Ingestion page, the IDE, or as a step of a job before dbt builds.
"""
import dlt


@dlt.resource(name="events", primary_key="id", write_disposition="merge")
def events(updated_at=dlt.sources.incremental("updated_at", initial_value="2024-01-01T00:00:00Z")):
    """Yield rows (dicts) or pages of rows. dlt infers the table's columns and types."""
    # Replace with calls to your system, e.g. requests.get(...).json(), reading only rows
    # changed since updated_at.last_value.
    yield [
        {"id": 1, "name": "signup", "updated_at": "2024-01-02T10:00:00Z"},
        {"id": 2, "name": "purchase", "updated_at": "2024-01-03T12:30:00Z"},
    ]


if __name__ == "__main__":
    pipeline = dlt.pipeline(pipeline_name="zz_sync_health_check", dataset_name="raw_zz_sync_health_check", progress="log")
    print(pipeline.run(events()))
