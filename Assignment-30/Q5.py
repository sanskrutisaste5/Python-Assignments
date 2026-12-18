#schedule a task that executes every five minutes
#the task should write the current date and time into a file named:  Marvellous.txt
#new entries should be appended without removing previous entries

import schedule
import time
import datetime

def file():
    fobj = open("Marvellous","a")

    fobj.write(str(datetime.datetime.now()) + "\n")

    fobj.close()

    print("Date and time written successfully")

def main():
    print("Automation Script Started...")

    schedule.every(5).minutes.do(file)

    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main()