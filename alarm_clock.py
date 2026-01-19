import time
from datetime import datetime
import winsound   # for sound (Windows only)

def set_alarm():
    alarm_time = input("Enter alarm time (HH:MM:SS): ").strip()
    print("Alarm set...")

    while True:
        current_time = datetime.now().strftime("%H:%M:%S")

        if current_time >= alarm_time:
            print("Alarm! Time to wake up!")

            # play sound 5 times
            for _ in range(5):
                winsound.Beep(1000, 500)  # frequency, duration(ms)

            break

        time.sleep(1)

def main():
    print("Set your alarm clock")
    set_alarm()

if __name__ == "__main__":
    main()
