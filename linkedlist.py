class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Linkedlist :
    def __init__(self):
        self.head = None
        self._size = 0
    
    def is_empty(self):
        """check if list is empty"""
        return self.head is None
    
    def display(self):
        """display all elements in the list"""
        
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next

        print(" -> ".join(elements))

    def append(self, data):
        """adding element to the end"""
        new_node = Node(data)
        #if list is empty new node becomes the head
        if self.is_empty():
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

        self._size += 1

    def prepend(self, data):
        """adding element to the begging"""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    def insert_at_position(self, data, position):
        if position == 0:
            self.prepend(data)
            return

        new_node = Node(data)
        current = self.head
        for i in range(position - 1):
            if not current:
                print("position out of bounds")
                return 
            current = current.next

        new_node.next = current.next
        current.next = new_node
        self._size += 1

    def delete_by_value(self, value):
        """delete first occurence of value"""
        if self.is_empty():
            print("list is empty")
            return False

        if self.head.data == value:
            self.head = self.head.next
            self._size -= 1
            return True

        current = self.head
        while current.next and current.next.data != value:
            current = current.next

        if current.next:
            current.next = current.next.next
            self._size -= 1
            return True

        print(f"value {value} not found")
        return False

    def search(self, value):
        """find element and return index"""
        current = self.head
        index = 0

        while current:
            if current.data == value:
                return index
            current = current.next
            index += 1

        return -1

    def size(self):
        """return number of nodes"""
        return self._size

#TEST CASE
if __name__ == "__main__":
    print("=" * 60)
    print("linked list test")
    print("=" * 60)

    #creating a linked list
    my_list = Linkedlist()

    #checking if empty
    print("\n1. Is empty?", my_list.is_empty())

    #append(at end)
    print("\n2. Adding nodes with append():")
    my_list.append(30)
    my_list.append(40)
    my_list.append(50)
    my_list.display()

    #prepend(begging)
    print("\n3. Adding nodes with prepend():")
    my_list.prepend(25)
    my_list.prepend(15)
    my_list.display()

    #insert at position
    print("\n4. Insert at position:")
    my_list.insert_at_position(35, 3)
    my_list.display()

    #search
    print("\n5. Serach for 40:", my_list.search(40))
    print(" search for 99:", my_list.search(99))

    #delete
    print("\n6. Delete value 15:")
    my_list.delete_by_value(15)
    my_list.display

    #size
    print(f"\n7. Final size: {my_list.size()}")
    print(f"    is empty? {my_list.is_empty()}")