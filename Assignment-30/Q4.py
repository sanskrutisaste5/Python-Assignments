# create a task that executes everyday at 9:00 AM and prints Namaskar...

import schedule
import time

def Display():
    print("Namaskar...")

def main():
    print("Automation Started..")
    schedule.every().day.at("09:00").do(Display)

    while True:
        schedule.run_pending()
        time.sleep((60))

if __name__ == "__main__":
    main()