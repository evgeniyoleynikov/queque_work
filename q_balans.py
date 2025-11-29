import threading
import time
import random
import queue

def data_producer():
    for i in range (10):
        number = random.randint(1, 10);
        print(f"number: {number}");
        q.put(number);
        time.sleep(5);
    #теперь нарисуем в очередь флаг что пора останавливаться
    q.put(-1);
    q.put(-1);

def data_reader(th_number):
    while True:
        try:
            number = int(q.get());
        except:
            number = -1;
            
        if number != -1:
            print(f"Поток {th_number}: {number}");
            q.task_done();
            time.sleep(number);
        else:
            print(f"Поток {th_number} работу завершил")
            break;




if __name__ == '__main__':
    q = queue.Queue();
    th_main = threading.Thread(target=data_producer);
    th_main.start();
    
    for i in range(2):
        th_reader = threading.Thread(target=data_reader, args=(i+1,));
        th_reader.start();


