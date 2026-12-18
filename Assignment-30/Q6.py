#write a script that schedules the following tasks:
#print Lunch Time! every day at 1:00 PM
#printWrap up Work every day at 6:00 PM
#Both tasks should be handled by seperate functions

import schedule
import time

def Lunch_Time():
    print("Lunch Time !")

def Wrap_Up():
    print("Wrap Up work")

def main():
    print("Automation Started...")
    schedule.every().day.at("13:00").do(Lunch_Time)
    schedule.every().day.at("18:00").do(Wrap_Up)

    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ =="__main__":
    main()