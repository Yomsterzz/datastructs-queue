class Queue():

    def __init__(self, length):
        self.head = 0
        self.tail = 0
        self.storage = [None]*length
        self.length = length
        self.availability = length
    
    def enqueue(self, data):
        if self.availability > 0:
            self.storage[self.tail] = data
            self.tail = (self.tail+1)%self.length
            self.availability -= 1
        else:
            print("You may not add any more data.")
    
    def dequeue(self):
        if self.availability == self.length:
            print("Nothing left to dequeue.")
        else:
            self.storage[self.head] = None
            self.head= (self.head+1)%self.length
            self.availability += 1
    
    def peek(self):
        print("The next value to go out will be {}.".format(self.storage[self.head]))
    
    def show(self):
        print(self.storage)

line = Queue(4)
line.enqueue(234)
line.enqueue(532)
line.show()
line.dequeue()
line.enqueue(4)
line.enqueue(5)
line.show()
line.dequeue()
line.enqueue(9)
line.enqueue(2)
line.show()