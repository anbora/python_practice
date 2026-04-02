import string
import random

#print(''.join(random.choice(string.ascii_uppercase) for i in range(3992)))

with open('out.txt', 'w') as f:
    f.write(''.join(random.choice(string.ascii_uppercase) for i in range(3992)))