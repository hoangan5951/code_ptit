import sys
from bisect import bisect_left
from collections import defaultdict


def has_pair(c2, list_a, set_a, list_b, set_b):
    la = bisect_left(list_a, c2 - list_b[-1])
    ra = bisect_left(list_a, c2 - list_b[0] + 1, la)
    if la >= ra:
        return False

    lb = bisect_left(list_b, c2 - list_a[ra - 1])
    rb = bisect_left(list_b, c2 - list_a[la] + 1, lb)
    if lb >= rb:
        return False

    if ra - la <= rb - lb:
        return not set_b.isdisjoint(map(c2.__sub__, list_a[la:ra]))
    return not set_a.isdisjoint(map(c2.__sub__, list_b[lb:rb]))

input_data = sys.stdin.read().split()
T = int(input_data[0])
idx = 1

for _ in range(T):
    n = int(input_data[idx])
    day = map(int, input_data[idx + 1 : idx + n + 1])
    idx += n + 1

    nums = sorted(set(day))
    if len(nums) < 3:
        print('NO')
        continue

    buckets = defaultdict(list)
    sets = defaultdict(set)
    for x in nums:
        key = (x & -x, x % 3 == 0)
        sq = x * x
        buckets[key].append(sq)
        sets[key].add(sq)

    p2_vals = sorted({k for k, _ in buckets})
    ge4_list = {}
    ge4_set = {}
    acc_t, acc_f = [], []
    j = len(p2_vals) - 1

    for k in reversed(p2_vals):
        while j >= 0 and p2_vals[j] >= 4 * k:
            kj = p2_vals[j]
            acc_t.extend(buckets[(kj, True)])
            acc_f.extend(buckets[(kj, False)])
            j -= 1
        if acc_t:
            s_t = sorted(acc_t)
            ge4_list[(k, True)] = s_t
            ge4_set[(k, True)] = set(s_t)
        if acc_f:
            s_f = sorted(acc_f)
            ge4_list[(k, False)] = s_f
            ge4_set[(k, False)] = set(s_f)

    found = False
    for x in reversed(nums):
        k = x & -x
        c2 = x * x
        if x % 3 == 0:
            if (k, True) in ge4_list and has_pair(
                c2, buckets[(k, True)], sets[(k, True)], ge4_list[(k, True)], ge4_set[(k, True)]
            ):
                found = True
                break
        else:
            if (k, True) in buckets and (k, False) in ge4_list and has_pair(
                c2, buckets[(k, True)], sets[(k, True)], ge4_list[(k, False)], ge4_set[(k, False)]
            ):
                found = True
                break
            if (k, False) in buckets and (k, True) in ge4_list and has_pair(
                c2, buckets[(k, False)], sets[(k, False)], ge4_list[(k, True)], ge4_set[(k, True)]
            ):
                found = True
                break

    print('YES' if found else 'NO')