# Installation Guide

## Step 1 — Download the AddOns

Clone the repository:

```bash
git clone https://github.com/<your-username>/vc-safety-configuration-addons.git
```

Or download the ZIP from GitHub and extract it.

## Step 2 — Copy to Visual Components

Copy **all AddOn folders** (not the repo root — the individual folders inside it) to:

```
C:\Users\<Your_Account>\Documents\Visual Components\4.10\My Commands\Python 2\
```

The result should look like this:

```
Python 2\
├── Axis Monitoring\
│   ├── __init__.py
│   ├── Axis_Monitoring.py
│   └── Axis_Monitoring.svg
├── Brake Test\
├── CellConfiguration\
├── CommunicationParameters\
├── HardwareOptions\
├── Monitoring Spaces\
├── Tools\
├── VelocityMonitoring\
├── XML\
├── XML-Safety_Configuration-ABB\
└── Xmltotxt\
```

## Step 3 — Disable KUKA.Sim

1. Open Visual Components 4.10
2. Go to **File → Options → Add-Ons**
3. Find **KUKA.Sim** and **disable** it
4. Restart Visual Components if prompted

## Step 4 — Verify Installation

After launching VC, open the **Home** tab. You should see a **Safety Configuration** section in the ribbon with all AddOn buttons visible.

## Troubleshooting

| Problem | Solution |
|---|---|
| AddOns not visible in ribbon | Check the folder was copied to the correct `Python 2` path |
| AddOn crashes on start | Confirm KUKA.Sim is disabled |
| File save errors | Update hardcoded paths in `Monitoring_Spaces.py` and `Cell_Configuration.py` to your local username |
| Wrong robot selected | Deselect everything, then re-select only the robot component |
