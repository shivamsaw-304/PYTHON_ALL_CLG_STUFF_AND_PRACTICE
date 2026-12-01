# Linked List
# A supermarket maintains product information using a singly linked list. Each node contains Product ID, Product Name, Quantity, and Price.
# Requirements:
# 1.	Add a new product.
# 2.	Search for a product using Product ID.
# 3.	Update product quantity.
# 4.	Delete a product that is discontinued.
# 5.	Display all products.
# 6.	Find the product with the highest price.
# 7.	Display products whose quantity is below a specified limit.


class Node :

    def __init__(self,productId, productName,quantity,price):
       self.productId = productId
       self.productName = productName
       self.quantity = quantity
       self.price = price
       self.next = None



class Products:

    def __init__(self):
        self.head = None

    def addProduct(self,product):

        if self.head == None:
            self.head = product
        else:
            product.next = self.head
            self.head = product

        return

    def display(self):
        temp = self.head

        while temp:
           
            print(f"{temp.productId} , {temp.quantity} , {temp.productName}  " ,end="---> ")
            temp = temp.next



    def findProduct(self , id):

        temp = self.head

        while  temp and temp.productId != id:
            temp = temp.next
            
 
        if temp is  None:
            print("product not found ")
        else:
            print(temp.productId , temp.productName , temp.quantity , )


    def updateQuantity(self,id,quantity):
        copyHead = self.head

        while copyHead and copyHead.productId != id:
            copyHead = copyHead.next
  
        if copyHead is None:
             print("no product found ")
             return

        print("prev quantity : " , copyHead.quantity)
        copyHead.quantity = quantity
        print("Udated quantiy : " , copyHead.quantity)

    





productsList = Products()

for i in range(1,10+1):
    # print(f"{i} - product ")
    id = i
    name = str(i)+"000"
    quant = i+1*2
    productsList.addProduct(Node(productName=name ,productId=id,quantity=quant))


# productsList.display()
# productsList.findProduct(9)

productsList.updateQuantity(2,1000)
productsList.display()


