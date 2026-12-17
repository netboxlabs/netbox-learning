import sys

from netboxlabs.diode.sdk import DiodeDryRunClient
from worker.backend import load_class
from worker.models import Policy

backend_class = load_class("inventory_csv_worker")
backend = backend_class()
policy = Policy(
    config={"package": "inventory_csv_worker", "csv_path": sys.argv[1]},
    scope={},
)
entities = list(backend.run("inventory", policy))
print(f"{len(entities)} entities")

with DiodeDryRunClient(app_name="inventory-csv-worker", output_dir="dryrun") as client:
    client.ingest(entities)
