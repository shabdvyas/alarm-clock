"""Alarm Clock — by Shabd Vyas."""
import sys, time
from datetime import datetime

def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}. Waiting...")
    while True:
        now = datetime.now().strftime("%H:%M")
        if now == alarm_time:
            print("\a\a\a TIME UP! Alarm ringing!")
            break
        time.sleep(10)

if __name__ == "__main__":
    set_alarm(sys.argv[1] if len(sys.argv) > 1 else "07:00")
