import datetime as dt 
import time 

print ("This is a pyhton Code which is to print the date and time for every 10 seconds ")

while True:
    print ("Current date and time : ", dt.datetime.now())
    time.sleep(10)

