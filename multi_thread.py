# Multi Threading in Python 

# Multithreading is a concept in Python that allows a single program to execute multiple
#  threads (tasks) at the same time. 

#A thread is the smallest unit of execution within a process.

# import threading
# import time

# class Demo:

#     def m1(self):
#         for i in range(6):
#             print("m1 :",i)
#             time.sleep(1)
                 


#     def m2(self):
#         for i in range(6):
#             print("m2 :",i) 
#             time.sleep(1)


# d = Demo()
# t1 = threading.Thread(target = d.m1)
# t2 = threading.Thread(target = d.m2)

# t1.start()
# t1.start()




# 2.second

# import threading
# import time


# def task1():
#     for i in range(6):
#         print("task 1:",i)
#         time.sleep(1)

# def task2():
#     for i in range(6):
#         print("task 2:",i) 
#         time.sleep(1)       


# t1 = threading.Thread(target = task1)
# t2 = threading.Thread(target = task2)

# t1.start()                    # start method starts the execution of Thread
# t2.start()

# t1.join()     # The join() method makes the main thread wait until the specified thread completes.
# t2.join()

# print("Task Completed !")


# Multithreading using class

# import threading
# import time

# class MyThread(threading.Thread):

#     def run(self):
#         for i in range(6):
#             print("Thread running:", i)
#             time.sleep(2)


# t1 = MyThread()            # thread 1

# t1.start()
# t1.join()

# print("Completed!")            # main thread

 
  
# current thread :- It returns the current thread.

# import threading


# def display():
#     print("current thread :",threading.current_thread().name)


# t1 = threading.Thread(target=display)

# t1.start()



# Active Count
#  active_count() It returns the number/count of currently active Thread.

# import threading
# import time


# def display():
#     time.sleep(3)


# t1 = threading.Thread(target= display)
# t2 = threading.Thread(target= display)

# t1.start()
# t2.start()

# print("Active Threads :",threading.active_count())      # here i use active count

# t2.join()







    











