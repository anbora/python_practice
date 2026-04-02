text = "cdbsmdch ASA MBUUYI cddikm naweonmnp nbmnbxvfoyriufbtp uydwyt sdwqoein FFWAOL NBNBZ"
counts = dict()

for c in text:
    key = c.lower().strip()
    if key:
        counts[key] = counts.get(key,0) + 1

print(counts)