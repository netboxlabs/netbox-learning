import csv
from collections.abc import Iterable

from netboxlabs.diode.sdk.ingester import Device, Entity, Interface, IPAddress, Site
from worker.backend import Backend
from worker.models import Metadata, Policy


class InventoryCsvBackend(Backend):
    @classmethod
    def describe(cls) -> Metadata:
        return Metadata(
            name="inventory_csv",
            app_name="inventory-csv-worker",
            app_version="0.1.0",
        )

    def run(self, policy_name: str, policy: Policy, **kwargs) -> Iterable[Entity]:
        csv_path = policy.config.model_dump()["csv_path"]

        with open(csv_path, newline="") as f:
            rows = list(csv.DictReader(f))

        for row in rows:
            yield from build_entities(row)


def build_entities(row: dict[str, str]) -> list[Entity]:
    site = Site(name=row["site"].strip())

    device = Device(
        name=row["name"].strip(),
        site=site,
        device_type=row["model"].strip(),
        manufacturer=row["manufacturer"].strip(),
        role=row["role"].strip(),
        serial=row["serial"].strip(),
        status="active",
        tags=["inventory-csv"],
    )

    interface = Interface(
        name=row["interface"].strip(),
        device=device,
        type=row["interface_type"].strip(),
    )

    ip_address = IPAddress(
        address=row["ip_address"].strip(),
        assigned_object_interface=interface,
        status="active",
    )

    return [
        Entity(site=site),
        Entity(device=device),
        Entity(interface=interface),
        Entity(ip_address=ip_address),
    ]
