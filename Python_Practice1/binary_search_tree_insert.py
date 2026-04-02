class Node:
    def __init__(self,key):
        self.val=key
        self.left=None
        self.right=None


r=Node(50)



def insert(root,node):
    if root==None:
        root=node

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

def inorder(root):

    if root:
        inorder(root.left)
        L.append(root.val)
        inorder(root.right)
    return L


#print inorder traversal
print(inorder(r))







