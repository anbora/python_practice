class Node:
    def __init__(self,key):
        self.val=key
        self.left=None
        self.right=None


r=Node(50)



def insert(root,node):
    if root==None:
        root = node

    else:
        if root.val > node.val:
            if root.left is None:
                root.left=node

            else:
                insert(root.left,node)

        else:
            if root.right is None:
                root.right=node
            else:
                insert(root.right,node)

insert(r,Node(60))
insert(r,Node(40))
insert(r,Node(20))
insert(r,Node(70))
insert(r,Node(30))
insert(r,Node(80))

L=[]
def iterative_inorder(root):
    #set current to root
    current = root
    s=[] #initialize a stack
    while True:
        if current:
            s.append(current)
            # Reach the left most Node of the current Node
            current=current.left
        else:
            if(len(s)>0):
                current=s.pop()
                L.append(current.val) #same as printing
                current=current.right

            else:
                break

    return L
print(iterative_inorder(r))




