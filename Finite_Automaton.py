def get_next_state(p, q, c):
    s = p[:q] + c
    k = min(len(p), len(s))

    while k > 0:
        if p[:k] == s[-k:]:
            return k
        k -= 1

    return 0


def finite_automaton(t, p):
    n = len(t)
    m = len(p)
    if m == 0 or n < m:
        return

    letters = set(p)
    table = []

    for q in range(m + 1):
        row = {}
        for c in letters:
            row[c] = get_next_state(p, q, c)
        table.append(row)

    q = 0
    for i in range(n):
        q = table[q].get(t[i], 0)
        if q == m:
            print(i + 1 - m)


words = []
while len(words) < 2:
    words += input().split()

if len(words) >= 2:
    finite_automaton(words[0], words[1])
