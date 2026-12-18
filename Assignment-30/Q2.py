#write a python program that displays the current date and time after every one time

import schedule
import time
import datetime

def Display():
    print(datetime.datetime.now())

def main():
    schedule.every(1).minute.do(Display)

    while True:
        schedule.run_pending()
        time.sleep(10)

if __name__ == "__main__":
    main()