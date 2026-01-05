import time
print("python app.py started")
count=1
while True:
    print("count=",count)
    count+=1
    time.sleep(1)
    if count==3:
        break