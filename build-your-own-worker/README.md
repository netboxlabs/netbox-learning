# Build your own integration: an Orb Agent worker

The code from the NetBox Labs blog post on building your own integration. It's a small Orb Agent worker that reads devices from a CSV file and sends them to NetBox through Diode. The post walks through each file and explains how the pieces fit together.

## What's in here

```txt
build-your-own-worker/
├── agent.yaml              Orb Agent config with a policy that runs the worker every hour
├── workers.txt             The worker packages Orb Agent installs when it starts
├── inventory.csv           The example data: three devices across two sites
├── try_worker.py           Runs the worker once and writes what it would send to a file
└── inventory-csv-worker/   The worker itself, a normal Python package
```

The worker depends on `netboxlabs-orb-worker` 1.16.3 and `netboxlabs-diode-sdk` 1.14.3. Both are pinned in `inventory-csv-worker/pyproject.toml` so the example keeps working as those libraries change.

## Try it without NetBox

You need Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ./inventory-csv-worker
python try_worker.py inventory.csv
```

It prints `12 entities` and writes a JSON file to `dryrun/` with every object the worker would send to Diode.

## Run it with Orb Agent

You need NetBox with Diode running. The [Diode getting started guide](https://netboxlabs.com/docs/diode/getting-started/) walks through setting it up.

Set `target` in `agent.yaml` to your Diode server, then start Orb Agent from this folder:

```bash
docker run \
  -v ${PWD}:/opt/orb/ \
  -e DIODE_CLIENT_ID=<your client id> \
  -e DIODE_CLIENT_SECRET=<your client secret> \
  -e INSTALL_WORKERS_PATH=/opt/orb/workers.txt \
  netboxlabs/orb-agent:latest run -c /opt/orb/agent.yaml
```

The first run happens at the top of the next hour. To run it once straight away while you're testing, remove the `schedule` line from `agent.yaml`.

The [Orb Agent docs](https://netboxlabs.com/docs/orb-agent/) and [worker docs](https://netboxlabs.com/docs/orb-agent/backends/worker/) cover the rest of the config file and the other ways to install a worker.
