#write a program that schedules a function to print coding kar..! every 30 minutes

import schedule
import time

def Display():
    print("Coding Kar..!")

def main():
    schedule.every(30).minutes.do(Display)

    while True:
        schedule.run_pending()
        time.sleep((60))

if __name__ == "__main__":
    main()