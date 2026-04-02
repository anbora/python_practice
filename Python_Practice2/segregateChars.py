import string

text = "cdbsmd#ch ASA MBU$UYI cddik++m nawe!onmnp @nbmn=bxv$foyriufbtp .uydwyt\% +_sdwqoein FFWAOL NBNBZ"
categories = {}
for c in text:
    if c !='':
        if c in string.ascii_lowercase:
            key = 'lower'
        elif c in string.ascii_uppercase:
            key = 'upper'
        else:
            key = 'other'

        categories.setdefault(key,set()).add(c)
print(categories)

for cat in categories:
    print(f'{cat}: ',''.join(categories[cat]))
