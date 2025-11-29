import queue
import time
import threading



def data_producer():
    # создадим в основном потоке вечный цикл
    # в котором мы будем писать текстовое сообщение и номер потока
    while True:
        try:
            number = int(input("Введите число от 1 до 3: "))
        except ValueError:
            print("Число ввдено не правильно...");
            continue;
        if number < 1 or number > 3:
            print("Число вне указанного диапазона");
            continue;
        message = input("Введите сообщение: ").strip();

        # теперь создадим словарь
        mess_dict = dict(number=number, message=message);
        #print(mess_dict);
        if message !="exit":
            if number==1:
                q1.put(mess_dict);
            elif number==2:
                q2.put(mess_dict);
            elif number==3:
                q3.put(mess_dict);
        if message == "exit":
            q1.put(mess_dict);
            q2.put(mess_dict);
            q3.put(mess_dict);


            break;  # выходим из цикла


def reader(th_number: int):
    while True:
        time.sleep(10)
        #проверим, что есть в очереди и если что, выведем на экран
        if th_number ==1:
            data = q1.get()
            q1.task_done()
        elif th_number ==2:
            data = q2.get()
            q2.task_done()
        elif th_number ==3:
            data = q3.get()
            q3.task_done()
        #тепеь выведем это на экран
        if data['message'] == "exit":
            break;
        else:
            print(f"Поток {th_number}: {data['message']}");
    print(f"Поток {th_number}: Работа закончена...")


if __name__ == '__main__':
    #создадим очереди для каждого потока
    q1=queue.Queue();
    q2=queue.Queue();
    q3=queue.Queue();

    #основной поток
    main_thread = threading.Thread(target=data_producer);
    main_thread.start();

    for nthread in range(3):
        #print(f"nthread: {nthread}");
        t = threading.Thread(target=reader, args=(nthread + 1,));
        t.start();

