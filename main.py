import csv
import re
import sys
import uuid
from pathlib import Path
from time import time

from pynput import keyboard


CSV_FIELDS = [
    'participant_id',
    'session_id',
    'sample_id',
    'event',
    'key_code',
    'timestamp_ms',
    'press_id',
    'key',
]
DATA_DIR = Path(__file__).resolve().parent / 'data'
THRESHOLD = 1  # seconds between samples


def key_name(key):
    try:
        return key.char
    except AttributeError:
        return str(key)


def get_key_code(key):
    virtual_key = getattr(key, 'vk', None)
    if virtual_key is not None:
        return virtual_key
    return str(key)


def main():
    print('This records keyboard input system-wide while it runs.')
    print('Do not enter passwords or other sensitive information.')
    print('Press Ctrl+C in this terminal to stop recording.\n')

    print('Your user ID (e.g., P01):', end=' ')
    user_id = input().strip()
    if not re.fullmatch(r'[A-Za-z0-9_-]+', user_id):
        raise SystemExit('Use a non-empty ID with only letters, numbers, _ or -.')

    keys = {}
    sample_id = uuid.uuid4()
    session_id = uuid.uuid4()
    last_key_time = 0

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    output_file = DATA_DIR / f'{user_id}-{session_id}.csv'

    with output_file.open('w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(CSV_FIELDS)
        file.flush()

        def on_press(key):
            nonlocal last_key_time, sample_id

            event = 'down'
            key_code = get_key_code(key)
            current_key_time = time()
            press_id = uuid.uuid4()

            if current_key_time - last_key_time > THRESHOLD:
                sample_id = uuid.uuid4()
            last_key_time = current_key_time
            keys[key_code] = press_id

            write_event(event, key_code, current_key_time, press_id, key)

            # To use Ctrl+C on Windows
            if key_name(key) == '\x03' and sys.platform == 'win32':
                return False

        def on_release(key):
            event = 'up'
            key_code = get_key_code(key)
            current_key_time = time()
            press_id = keys.pop(key_code, 0)
            write_event(event, key_code, current_key_time, press_id, key)

        def write_event(event, key_code, current_key_time, press_id, key):
            writer.writerow([
                user_id,
                session_id,
                sample_id,
                event,
                key_code,
                int(current_key_time * 1000),
                press_id,
                key_name(key),
            ])
            file.flush()

        print(f'Recording to {output_file}.')
        listener = keyboard.Listener(on_press=on_press, on_release=on_release)
        try:
            listener.start()
            listener.join()
        except KeyboardInterrupt:
            listener.stop()
            listener.join()
        finally:
            print(f'\nSaved recording: {output_file}')


if __name__ == '__main__':
    main()
