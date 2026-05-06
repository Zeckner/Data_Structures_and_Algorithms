
#!/usr/bin/env python

def scramble(letters):

    l = len(letters)

    words = []

    for x in letters:
        word = x
        words.append(word)
        for y in letters:
            if y == x:
                pass
            else:
                word += y
                words.append(word)

    return print(words)

trial = ['c','a','t','d','o','g']

scramble(trial)
