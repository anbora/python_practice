class Node:
    def __init__(self,key):
        self.data=key
        self.left=None
        self.right=None


def BFS(root):

    if root is None:
        return

    #create an empty queue
    queue=[]

    queue.append(root)

    L=[]
    while(len(queue)>0):

        #print(queue[0].data)
        L.append(queue[0].data)
        node=queue.pop(0)

        if node.left is not None:
            queue.append(node.left)

        if node.right is not None:
            queue.append(node.right)

    return L



root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

print(BFS(root))

