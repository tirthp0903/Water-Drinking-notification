
import time
from plyer import notification

def water_reminder():
    i = 0
    while i < 3: # Send 3 reminders
        notification.notify(
            title='Water Drinking Reminder',
            message='Time to drink water! Stay hydrated.',
            timeout=5  # Notification stays for 5 seconds
        )
        time.sleep(3)  # Wait for 1 hour before sending the next reminder
        i += 1

if __name__ == "__main__":
    water_reminder()