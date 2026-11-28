

# code block of Creating Node and Linked List
#  creation of node block 
class Node :

    def __init__(self,value):
        self.data = value
        self.next = None

# creation of link list and implementatiion of codes of questions
class LinkList :

    def __init__(self):
        self.head = None
        


    def append(self,newNode):
        if self.head == None:
            self.head = newNode
            return 
        else:
            temp = self.head

        while temp.next :
            temp = temp.next

        temp.next = newNode
        newNode = self.head


    def delete(self,value):

        if self.head is None:
            print("list is empty ")
            return

        if self.head.data == value:
            prevHead =    self.head   
            self.head = self.head.next

            last = self.head.next

            
            while last.next != prevHead :
                last = last.next

            last.next  = self.head
            prevHead = None

            return
        else:
            temp = self.head
            prev = None

       
            while temp.data !=  value:
                prev = temp
                temp = temp.next

            prev.next = temp.next   
            temp.next = None

            return

            



        

            



    def  printLL(self):

        temp = self.head

        while(temp != None):
            print(temp.data , end="-->")
 
            temp = temp.next
        print("none")


node1 = Node("last")
node2 = Node("shivam")
node3  = Node(21)
node4 = Node(22)
node5 = Node(23)
node6 = Node(24)
node7 = Node(25)

ll = LinkList()

ll.append(node4)
ll.append(node3)
ll.append(node2)
ll.append(node1)
ll.append(node5)
ll.append(node6)
ll.append(node7)
ll.printLL()

ll.delete(23)
ll.printLL()


    