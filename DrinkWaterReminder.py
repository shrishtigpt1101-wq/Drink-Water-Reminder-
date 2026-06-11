# Build a Drink Water Reminder App in Python that notifies users to drink water at regular intervals. 

import os
import time

while True:
    os.system("afplay /System/Library/Sounds/Glass.aiff")

    os.system("""
    osascript -e 'display alert "💧 Water Reminder" message "Please drink some water!"'
    """)

    time.sleep(10)
    

'''
os.system() runs a Terminal command from Python.
afplay is a macOS command used to play audio files.
/System/Library/Sounds/Glass.aiff is the path to a built-in macOS sound.



osascript lets Python run AppleScript commands.
display alert creates a popup alert window.
"💧 Water Reminder" is the alert title.
"Please drink some water!" is the message shown.
'''
