# Reachy Mini

Development workspace for the [Reachy Mini](https://huggingface.co/docs/reachy_mini) robot by Pollen Robotics.

## Setup

> Requires Python 3.11+

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install "reachy-mini[mujoco]"
```

## Running the Simulation

Since this is macOS, use `mjpython` (required for MuJoCo's GUI on Apple Silicon / Intel):

```bash
# Activate the virtual environment first
source .venv/bin/activate

# Start the simulator (empty scene)
mjpython -m reachy_mini.daemon.app.main --sim

# Or with a table and objects to interact with
mjpython -m reachy_mini.daemon.app.main --sim --scene minimal
```

A 3D viewer window will open. Use your mouse to navigate:
- **Drag** — rotate the view
- **Right-click drag** — pan
- **Scroll** — zoom

The simulation dashboard is available at **http://localhost:8000** once the daemon is running.

## Running Example Scripts

With the simulation daemon running in one terminal, open another and run:

```bash
source .venv/bin/activate
python examples/hello_sim.py
```

## Project Structure

```
.
├── examples/
│   └── hello_sim.py   # Basic head + antenna movement example
└── README.md
```

## Resources

- [Reachy Mini Docs](https://huggingface.co/docs/reachy_mini)
- [Simulation Setup Guide](https://huggingface.co/docs/reachy_mini/platforms/simulation/get_started)
- [Python SDK Reference](https://huggingface.co/docs/reachy_mini/SDK/python-sdk)
