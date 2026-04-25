import random
import time
import queue 

request_queue = queue.Queue()
request_id = 1

def generate_request():
    global request_id
    request = {
        "id": request_id,
        "time": time.strftime("%H:%M:%S")
    }
    request_queue.put(request)
    print(f"Заявка #{request_id} створена та додана в чергу")
    request_id += 1


def process_request():
    if not request_queue.empty():
        request = request_queue.get()
        print(f"Обробка заявки #{request['id']} (створена о {request['time']})")

        time.sleep(random.uniform(0.5, 1.5))
        print(f"Заявка #{request['id']} оброблена")
    else:
        print("Черга пуста, немає заявок для обробки")


def main():
    try:
        while True:
            if random.choice([True, False]):
                generate_request()
            
            process_request()

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nПрограму завершено")


if __name__ == "__main__":
    main()