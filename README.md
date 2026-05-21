# AI Doctor Simulator

Minimal CLI runner for the `agent.yaml` doctor-simulator persona.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Set your API key:

```bash
export OPENAI_API_KEY="..."
```

## Run

```bash
python doctor_cli.py
```

Optional: point to a different config:

```bash
AGENT_CONFIG=/path/to/agent.yaml python doctor_cli.py
```
