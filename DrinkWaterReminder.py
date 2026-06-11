# Build a Drink Water Reminder App in Python that notifies users to drink water at regular intervals. 

import os
import time

while True:
    os.system("afplay /System/Library/Sounds/Glass.aiff")

    os.system("""
    osascript -e 'display alert "💧 Water Reminder" message "Please drink some water!"'
    """)

    time.sleep(10)
    
