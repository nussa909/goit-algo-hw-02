from queue import Queue


class Request:
    count = 0

    @classmethod
    def generate_id(cls):
        cls.count += 1
        return cls.count

    def __init__(self):
        self.id = Request.generate_id()

    def process(self):
        print(f"process request # {self.id}")


queue = Queue()


def generate_request():
    req = Request()
    queue.put(req)


def process_request():
    if not queue.empty():
        req = queue.get()
        req.process()
    else:
        print("Queue is empty")


def main():

    is_running = True
    while is_running:
        user_input = input(">>>")
        is_running = user_input != "exit"
        if not is_running:
            break

        generate_request()
        process_request()


if __name__ == "__main__":
    main()
