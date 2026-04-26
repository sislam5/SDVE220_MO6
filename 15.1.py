import multiprocessing
import time
import random
from datetime import datetime

def wait_and_print():
    # Wait a random number of seconds between zero and one
    wait_time = random.random() 
    time.sleep(wait_time)
    
    # Print the current time
    now = datetime.now().strftime("%H:%M:%S.%f")
    print(f"Process {multiprocessing.current_process().name} waited {wait_time:.4f}s. Time: {now}")

if __name__ == "__main__":
    processes = []
    
    # Create and start three separate processes
    for i in range(3):
        p = multiprocessing.Process(target=wait_and_print)
        processes.append(p)
        p.start()
    
    # Wait for all processes to complete
    for p in processes:
        p.join()