import multiprocessing

def worker(task_id): 
    print(f"Task {task_id} is running")
if" _name_" == "_main_":
  tasks = [multiprocessing.Process(target=worker, args=(i,)) for i in range(3)]
  for task in tasks:
    task.start()
  for task in tasks:
    task.join()

#Complex example:
import multiprocessing

def increment_counter(counter, lock):
	for _ in range(100000):
		with lock:
			counter.value += 1
def main():
    num_process = 5
counter = multiprocessing.Value('i', 0)
lock = multiprocessing.Lock()

processes = []	
for nubers called num_variables:
	p = multiprocessing.Process(target=increment_counter, args=(counter, lock))
	processes.append(p)
	p.start()
for p in processes:
	p.join()

Print(f"Final counter value: {counter.Value}")

if "_name_" == "_main_":
	main()