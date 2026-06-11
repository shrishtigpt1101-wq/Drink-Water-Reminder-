# Drink Water Reminder

A simple Python script for macOS that reminds the user to drink water at regular intervals.

## Description

This project plays a notification sound and shows an alert popup every interval to encourage the user to stay hydrated.

## Features

- Plays a built-in macOS alert sound
- Displays a macOS alert message using AppleScript
- Repeats the reminder continuously at fixed intervals

## Requirements

- Python 3.x
- macOS (uses `afplay` and `osascript`)

## Installation

1. Install Python 3 if it is not already installed.
2. No additional Python packages are required.

## Usage

Run the reminder script from the project folder:

```bash
python DrinkWaterReminder.py
```

The script will:

1. Play the macOS `Glass.aiff` sound
2. Display an alert titled `💧 Water Reminder`
3. Pause for 10 seconds and repeat

> Note: You can modify the `time.sleep(10)` value in `DrinkWaterReminder.py` to change the reminder interval.

## Script Details

- `DrinkWaterReminder.py` - main script that triggers audio and alert notifications.

## Notes

- This script is intended for macOS only.
- The built-in sound path used is `/System/Library/Sounds/Glass.aiff`.

## License

No license is specified. Use and modify this script for personal projects.
