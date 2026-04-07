from stack import Stack
from queue import Queue
from hashtable import HashTable

def main():
    print("=== STACK ===")
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)

    print(stack.pop())   # 3
    print(stack.peek())  # 2

    print("\n=== QUEUE ===")
    queue = Queue()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)

    print(queue.dequeue())  # 1
    print(queue.front())    # 2

    print("\n=== HASH TABLE ===")
    ht = HashTable()
    ht.insert("nombre", "Juan")
    ht.insert("edad", 20)

    print(ht.get("nombre"))  # Juan
    ht.remove("edad")
    print(ht.contains("edad"))  # False


if __name__ == "__main__":
    main()