# ingest/

dlt pipelines that load raw data into the warehouse before dbt runs. dbt ignores this folder
(it only reads the paths in dbt_project.yml), so it does not change how the dbt project builds.

- One pipeline per `<name>.py`. Do not name a destination: DataKiln points the pipeline at the
  warehouse of the dbt target the run uses, so the same code loads into dev, stage and prod.
- `pipelines.yml`: timeouts, memory limits and requirements per pipeline.
- `requirements.txt` (or `<name>.requirements.txt`): Python packages a pipeline needs.
- `lib/`: shared helpers you can import from any pipeline.
- Keep secrets out of git: set them as the environment's variables in DataKiln.
- Declare the tables a pipeline loads as dbt sources (Ingestion > Generate dbt sources) to get lineage
  from the pipeline through the source to your models.
