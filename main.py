import os
from heapq import heappop, heappush

# Packed-edge Dijkstra, once per distinct source.
# Edge pack:  (to << 40) | weight        weight < 2**40, node < 2**15
# Heap pack:  (distance << 15) | node    plain ints compare fast in heapq
WMASK = (1 << 40) - 1
NMASK = (1 << 15) - 1
INF = 1 << 62
# For large inputs the C JSON scanner parses a flat list of ints faster than
# split+map(int), by more than the import costs; small inputs skip the import.
# The format is plain decimals separated by one space, LF per line, so
# turning spaces and LFs into commas yields a valid JSON array body.
COMMA_TABLE = bytes(44 if c in b" \n" else c for c in range(256))


def parse_ints(data):
    if len(data) > 900000:
        from json import loads

        body = data.translate(COMMA_TABLE)
        if body.endswith(b","):
            body = body[:-1]
        return loads(b"[" + body + b"]")
    return list(map(int, data.split()))


def solve(data):
    nums = parse_ints(data)
    n, m, q = nums[0], nums[1], nums[2]
    edge_end = 3 + 3 * m
    queries = [(s << 15) | t for s, t in zip(nums[edge_end::2], nums[edge_end + 1::2])]
    if m == 0:
        return "\n".join("0" if p >> 15 == p & NMASK else "-1" for p in queries) + "\n"

    adj = [[] for _ in range(n)]
    appends = [row.append for row in adj]
    for u, v, w in zip(nums[3:edge_end:3], nums[4:edge_end:3], nums[5:edge_end:3]):
        appends[u]((v << 40) | w)
    del nums

    # Group only the distinct pairs; repeats are answered by one dict lookup
    # each through a C-level map at the end.
    by_source = {}
    for pair in dict.fromkeys(queries):
        s = pair >> 15
        bucket = by_source.get(s)
        if bucket is None:
            by_source[s] = [pair & NMASK]
        else:
            bucket.append(pair & NMASK)

    dist = [INF] * n
    is_target = bytearray(n)
    pop = heappop
    push = heappush
    answer = {}
    for s, targets in by_source.items():
        remaining = 0
        for t in targets:
            if not is_target[t]:
                is_target[t] = 1
                remaining += 1
        touched = [s]
        dist[s] = 0
        heap = [s]
        while heap:
            packed = pop(heap)
            u = packed & NMASK
            d = packed >> 15
            if d != dist[u]:
                continue
            if is_target[u]:
                is_target[u] = 0
                remaining -= 1
                if remaining == 0:
                    break
            for edge in adj[u]:
                v = edge >> 40
                nd = d + (edge & WMASK)
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd << 15) | v)
        base = s << 15
        for t in targets:
            d = dist[t]
            answer[base | t] = str(d) if d != INF else "-1"
            is_target[t] = 0
        for v in touched:
            dist[v] = INF
    return "\n".join(map(answer.__getitem__, queries)) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as fh:
        data = fh.read()
    out = solve(data)
    stem = name[:-3] if name.endswith(".in") else name
    with open(out_dir + "/" + stem + ".out", "w") as fh:
        fh.write(out)


if __name__ == "__main__":
    main()
