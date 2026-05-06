
#!/usr/bin/env python

def dot (l1, l2):
    m = len(l1)
    n = len(l2)

    if m !=n:
        return print("List must be the same length")
    else:
        total = 0
        for a, b in zip(l1, l2):
            total += (a * b)
        return print(total)


dot([1, 2, 3], [2, 5, 7])

dot([1, 2], [2, 5, 7])
