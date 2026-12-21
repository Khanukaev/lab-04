class Queue:
    def __init__(self):
        self.queue = []
    
    def put(self, item):
        self.queue.append(item)

    def del_item(self):
        return self.queue.pop(0)

    def get_item(self):
        return self.queue[0]
    
    def __len__(self) -> int:
        return len(self.queue)
    
    def __bool__(self) -> bool:
        return bool(self.queue)
