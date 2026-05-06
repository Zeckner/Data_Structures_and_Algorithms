
#!/usr/bin/env python

def norm(v, p = 2):
    total = 0
    for val in v:
        total += val ** p
    N = total ** (1/p)
    return print(N)

norm([3, 4, 5, 6], 3)

norm([2, 3, 4])
