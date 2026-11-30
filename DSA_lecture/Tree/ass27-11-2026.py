class Node: 
 
    def __init__(self,data): 
        self.left = None 
        self.data = data 
        self.right = None 
 
 
class BST: 
 
    def __init__(self): 
        self.root = None 
 
# 1.Insert the following examination scores out of 100 into the BST. 
# 6. Find the average of all scores. 
 
    def insertionOfNode(self,root,newNode): 
        rootCopy = root 
 
        if rootCopy is None: 
            return newNode 
 
        if rootCopy.data > newNode.data: 
            rootCopy.left =  self.insertionOfNode(rootCopy.left,newNode) 
        else: 
           
            rootCopy.right = self.insertionOfNode(rootCopy.right,newNode) 
 
        return rootCopy

# Display scores in ascending order. 
 
    def inorder(self, root): 
     rootCopy = root 
     total = 0 
     count = 0 
 
     if rootCopy is None: 
        return total, count 
 
     leftSum, leftCount = self.inorder(rootCopy.left) 
 
     print(rootCopy.data, end=",") 
     total += leftSum + rootCopy.data 
     count += leftCount + 1 
 
     rightSum, rightCount = self.inorder(rootCopy.right) 
 
     total += rightSum 
     count += rightCount 
 
     return total, count

      #  Find the highest and lowest scores.  
 
    def highScore(self,root): 
        rootCopy = root 
 
        if rootCopy is None: 
            return None 
 
        if rootCopy.right is None: 
            return rootCopy.data 
 
        return self.highScore(rootCopy.right)

    def lowestScore(self,root): 
 
        rootCopy = root 
 
        if rootCopy is None : 
            return None 
 
        if rootCopy.left is None: 
            return rootCopy.data 
 
        return self.lowestScore(rootCopy.left)

    # . Count the number of students scoring above 50. 
 
    def scoringAbove50(self, root): 
        if root is None: 
            return 0 
 
        count = 0 
        count += self.scoringAbove50(root.left) 
 
        if root.data > 50: 
           count += 1 
 
        count += self.scoringAbove50(root.right) 
 
        return count

    # 5. Search for a particular score. 
 
    def perticularScore(self, root, score): 
     rootCopy = root 
 
     while rootCopy: 
        if rootCopy.data == score: 
            return True 
 
        elif rootCopy.data > score: 
            rootCopy = rootCopy.left 
 
        else: 
            rootCopy = rootCopy.right 
 
     return False 



bst = BST() 
arr = [45,78,32,89,56,92,67,34,85,73,61,98] 

for i in arr: 
   bst.root = bst.insertionOfNode(bst.root,Node(i)) 


print(" Display scores in ascending order : ") 
total, count = bst.inorder(bst.root) 
print() 
print(" Find the highest and lowest scores. ") 
print("high score : ", bst.highScore(bst.root)) 
print("Lowest Score : " , bst.lowestScore(bst.root)) 
print("Score Above 50 : " , bst.scoringAbove50(bst.root)) 
score = int(input("Enter perticular Score to find : ")) 

if bst.perticularScore(bst.root, score): 
 print(f"perticular score {score} : is found in tree ") 
else: 
 print(f"perticular score {score} : not is found in tree ") 

print("\nAverage Score:", total / count)