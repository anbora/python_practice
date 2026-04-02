from python_practice7.stack import Stack


stack=Stack()
def reverse_string(str):
    for i in str:
        stack.push(i)

    rev = ""
    while not stack.isEmpty():
        rev=rev + stack.pop()

    return rev

print(reverse_string("anirban"))
