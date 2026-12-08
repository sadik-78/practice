import sys
def min_length_after_ops(s: str) -> int:
    chars = list(s)
    changed = True
    while changed:
        changed = False
        for i in range(len(chars) - 1):
            if chars[i] != chars[i + 1]:              
                del chars[i + 1]
                changed = True
                break
    return len(chars)

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    
    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        n = int(data[idx])
        s = data[idx + 1]
        idx += 2
        out.append(str(min_length_after_ops(s)))
    print("\n".join(out))

if __name__ == "__main__":
    solve()