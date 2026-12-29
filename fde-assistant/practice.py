import time

def timer(func):
    def wrapper():
        start=time.time()
        print(time.ctime(start))
        func()
        end=time.time() 
        ended= end-start
        print(time.ctime(end))
        print(ended)
    return wrapper
     

@timer 
def slow():
    time.sleep(1)

slow()