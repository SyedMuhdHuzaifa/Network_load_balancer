# Network Load Balancer

A local lab for observing how HAProxy distributes HTTP requests across five Flask backends using round robin, least connections, or source IP hashing.

## Run the container lab

```sh
docker compose up --build -d
```

Open http://localhost:8000. Send a probe through each policy and compare the result and per-backend counts. Repeat round robin to see rotation. Repeating source IP probes from the dashboard demonstrates affinity to the dashboard's request source. Least connections is most informative when requests overlap.

The dashboard records aggregate counts in SQLite and connects only to the internal HAProxy service. Five Flask backends and HAProxy stay on the private Compose network. Only the dashboard is published to loopback. The original service-managed classroom scripts below remain available for the original Linux lab.

## Local setup

Install Python and run `python -m pip install -r requirements.txt`. Start `python backend_servers/app1.py` through `python backend_servers/app5.py` in separate terminals. To open the dashboard, enter `load_balancer_ui/`, run `python app.py`, and browse to `http://127.0.0.1:8000`.

## Architecture

`backend_servers/` contains the backend launchers, `load_balancer_ui/` contains the control dashboard and server registry, `healthe_checker/` contains a standalone checker, and `haproxy/` and `nginx/` contain proxy configurations. See the original [course report](CN%20Project%20Report%20%2822k-4450%2C%2022k-4451%29.pdf) for the lab design.

## Implementation notes

The backends share one implementation and expose a `/health` endpoint that bypasses request logging. The dashboard and standalone checker use that endpoint. The dashboard polls port 80 by default, with `HAPROXY_URL` available as an override.

## Verification checklist

Use Linux with HAProxy for the full demo. Validate the active configuration before starting HAProxy and ensure it reads the lab config before using the dashboard switcher, which reloads the system service. Keep the dashboard on loopback. Verify all five health endpoints and compare response distribution under each algorithm.

## Project report

[Editable report](docs/project-report.md) · [PDF report](docs/project-report.pdf)
