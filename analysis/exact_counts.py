"""Exact event counts for a complete kill (Table 11).

For every method and every seed 1000-1029 the smallest budget at which all
1295 mutants (resp. all 220 wrong-target-state mutants) are killed is found
by bisection over the budget in steps of one event. Kills are monotone in the
budget because a smaller budget executes a prefix of the same seeded sequence.
"""
from torfsm import *
from fastkill import kill_profile

UIO = unique_io(); WS, _ = w_method_suite(); WPS = wp_method_suite(); US = uio_method_suite(UIO)
F = {"MDT (B3, ablation)": lambda s, B: mdt(s, B),
     "MDT+SV (B4, proposed)": lambda s, B: mdt(s, B, uio=UIO),
     "UIO method": lambda s, B: run_suite(US, s, B),
     "Wp-method": lambda s, B: run_suite(WPS, s, B),
     "W-method": lambda s, B: run_suite(WS, s, B)}
SEEDS = range(1000, 1030)

def smallest(f, s, hi, ok):
    if not ok(kill_profile(f(s, hi))):
        return None
    lo = 1
    while lo < hi:
        m = (lo + hi) // 2
        if ok(kill_profile(f(s, m))): hi = m
        else: lo = m + 1
    return lo

def rng(v):
    v = [x for x in v if x is not None]
    return "not reached" if not v else (str(min(v)) if min(v) == max(v) else f"{min(v)}-{max(v)}")

print("method | complete suite (events) | all 220 wrong-target killed | all 1295 killed")
for n, f in F.items():
    full = [f(s, 10**6).used for s in SEEDS]
    wt = [smallest(f, s, full[i], lambda k: k[1] == 220) for i, s in enumerate(SEEDS)]
    al = [smallest(f, s, full[i], lambda k: sum(k) == 1295) for i, s in enumerate(SEEDS)]
    print(f"{n} | {rng(full)} | {rng(wt)} | {rng(al)}")
