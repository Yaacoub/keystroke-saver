# Keystroke Saver

A small, interactive Python utility that records keyboard press and release events to a CSV file. It is intended for collecting keystroke timing data in a session you explicitly start.

> [!WARNING]
> While active, this program listens for keyboard events system-wide, including text entered in other applications. Run it only on a device you control and with the knowledge and consent of anyone whose typing may be recorded. Close sensitive apps and do not type passwords, private messages, or other sensitive information during a session.

> [!IMPORTANT]
> Recordings contain key names and timestamps as plain text. CSV files are ignored by Git by default. Review each recording before sharing it, and do not commit recordings containing personal or sensitive data.

## Privacy and consent

Start a session only for a clear, disclosed data collection purpose. Stop recording before using other applications normally. The program writes each session to a separate CSV file in `data/`.

## Requirements

- Python 3.9 or newer
- macOS, Windows, or Linux with a graphical session supported by `pynput`

Some operating systems require granting the terminal or Python permission to monitor keyboard input. On macOS, allow the app under **System Settings → Privacy & Security → Input Monitoring** (and Accessibility if prompted).

## Setup

From this directory, create a virtual environment and install the dependency:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, create and activate the environment, then install the dependency:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Record

```sh
python main.py
```

Enter a participant ID (for example, `P01`) when prompted. Recording starts immediately afterward and continues until you stop the program with **Ctrl+C** in the terminal.

Each session creates `data/<participant-id>-<session-id>.csv`, where the session ID is a random UUID. The output folder is resolved relative to `main.py`, so you can launch the script from another working directory. The CSV columns are `participant_id`, `session_id`, `sample_id`, `event`, `key_code`, `timestamp_ms`, `press_id`, and `key`.

`key_code` uses pynput's OS-provided virtual key value when available. It identifies the same key across lowercase and uppercase input, and distinguishes keypad keys from top-row keys on platforms that report separate values. Values are platform-specific, so do not compare them directly across operating systems. The `key` column still records the resulting character, such as `i` or `I`.

## Before publishing

This project does not include a license. Add one before publishing if you want to grant others permission to reuse, modify, or distribute the code. Check `git status` before committing to confirm that no CSV recordings are staged.
