import threading
def hello_world():
	print("Hello, world!")

t = threading.Thread(target=hello_world)
t.start()

import time

def worker():
	print("Thrad execution starts")
	time.sleep(4)
	print("thread execution ends")

t1 = threading.Thread(target = worker)
t2 = threading.Thread(target = worker)

t1.start()
t2.start()
t1.join()
t2.join()
print("Maintain thread execution ends")

#Complex Example:
import time

def process_file(filename):
	print(f'Processing{filename}')
	time.sleep(2)
	print(f'{filename}processed')

files = ['file1.txt', 'file2,txt', 'file3.txt']
threads = []
for file in files:
  t = threading.Thread(target=process_file, args=(file,))
  threads.append(t)
  t.start()
for t in threads: 
	t.join()
print('All files processed.')

#Advancced Examples:

import time
class StoppableThread(threading.Thread):
 def _init_(self):
	 super()._init_()
	 self._stop_event=threading.Event()
def stop (self):
	self._stop_event.set()
def run (self):
	while not self._stop_event.is_set():
		print("Thread running..")
		time.sleep(1)

monitor=StoppableThread()
monitor.start()
time.sleep(3)

monitor.join()
print("Thread stopped")



