"""Chaque règle du harnais est testée dans les deux sens : le modèle réel passe,
et un modèle cassé exprès est bien refusé (sinon la règle ne prouve rien)."""
import copy, pytest
from harness.check import load, check

M = load()
rules = lambda m, lvl="error": {f.rule for f in check(m) if f.level == lvl}

def test_real_model_has_no_errors():
    assert rules(M) == set()

def mutate(fn):
    m = copy.deepcopy(M); fn(m); return m

def flow(m, fid): return next(f for f in m["flows"] if f["id"] == fid)

@pytest.mark.parametrize("rule,breaker", [
    ("R0-unique-id", lambda m: m["flows"].append(copy.deepcopy(m["flows"][0]))),
    ("R1-ends-exist", lambda m: flow(m, "F17").__setitem__("to", "nope")),
    ("R1-ends-exist", lambda m: flow(m, "F19").__setitem__("states", ["S0"])),  # Zuora n'existe pas en S0
    ("R2-flow-described", lambda m: flow(m, "F13").__setitem__("data", "")),
    ("R3-no-direct-db", lambda m: flow(m, "F04").__setitem__("states", ["S0", "S3"])),
    ("R4-no-bad-mix", lambda m: flow(m, "F18").__setitem__("mode", "sync")),
    ("R5-single-master", lambda m: next(d for d in m["data_objects"] if d["object"] == "Client (entreprise)").__setitem__("target_master_ids", ["mdm", "sf"])),
    ("R6-no-orphan", lambda m: m["flows"].__setitem__(slice(None), [f for f in m["flows"] if "cdp" not in (f["from"], f["to"])])),
])
def test_rule_fires(rule, breaker):
    assert rule in rules(mutate(breaker))

def test_every_target_flow_has_pattern():
    assert all(f["pattern"] for f in M["flows"] if "S3" in f["states"])
