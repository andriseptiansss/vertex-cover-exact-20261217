import os


def mis_size(adj, live):
    # exact maximum independent set = maximum clique of the complement.
    # Tomita-style branch and bound: greedy colouring of the complement
    # gives the bound (a colour class there is a clique here, and an
    # independent set takes at most one vertex from each clique).
    verts = [v for v in range(len(adj)) if (live >> v) & 1]
    if not verts:
        return 0
    cadj = [0] * len(adj)
    for v in verts:
        cadj[v] = live & ~adj[v] & ~(1 << v)
    best = 0

    def color_sort(P):
        order = []
        colors = []
        remaining = P
        color = 0
        while remaining:
            color += 1
            cand = remaining
            remaining = []
            while cand:
                v = cand.pop()
                order.append(v)
                colors.append(color)
                av = cadj[v]
                nxt = []
                for u in cand:
                    if (av >> u) & 1:
                        remaining.append(u)
                    else:
                        nxt.append(u)
                cand = nxt
        return order, colors

    def expand(r, P, colors):
        nonlocal best
        for i in range(len(P) - 1, -1, -1):
            if r + colors[i] <= best:
                return
            v = P[i]
            av = cadj[v]
            new_p = [u for u in P[:i] if (av >> u) & 1]
            if new_p:
                o, c = color_sort(new_p)
                expand(r + 1, o, c)
            elif r + 1 > best:
                best = r + 1

    # sparsest vertices first: they colour into the tightest bound
    start = sorted(verts, key=lambda i: cadj[i].bit_count(), reverse=True)
    o, c = color_sort(start)
    expand(0, o, c)
    return best


def solve(data):
    it = iter(map(int, data.split()))
    t = next(it, 0)
    out = []
    for _ in range(t):
        n = next(it)
        m = next(it)
        adj = [0] * n
        for _ in range(m):
            u = next(it)
            v = next(it)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        live = 0
        for v in range(n):
            if adj[v]:
                live |= 1 << v
        # isolated vertices are never in a cover: cover = live - mis(live)
        out.append(str(live.bit_count() - mis_size(adj, live)) if live else "0")
    return "\n".join(out) + ("\n" if out else "")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out"), "w") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
