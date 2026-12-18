#Every Monday at 09:00 AM :Start your weekly goals
#Every Wednesday at 03:00 PM : Review your weekly progress
#Every Friday at 04:00 PM : Weekly work completed

import schedule
import time

def Monday():
    print("Start your weekly goals")

def Wednesday():
    print("Review your weekly progress")

def Friday():
    print("Weekly work completed")

def main():
    print("Automation Started...")

    schedule.every().monday.at("09:00").do(Monday)
    schedule.every().wednesday.at("15:00").do(Wednesday)
    schedule.every().friday.at("16:00").do(Friday)

    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main()


#The schedule library uses lowercase day names.