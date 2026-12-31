import copy, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import fu_fits as F

X2 = {"system": "Windows", "python": [3, 12], "memory_gb": 126.0, "card_gb": 15.9, "disk_gb": 878.0, "ollama": True}
def j(**k): m = copy.deepcopy(X2); m.update(k); return F.judge(m)["verdict"]

def test_home(): assert j() == "tested"
def test_other_big_pc_is_only_likely(): assert j(memory_gb=32.0) == "likely"
def test_small_card(): assert j(card_gb=8.0) == "small" and j(card_gb=0) == "small"
def test_not_windows(): assert j(system="Linux") == "no" and j(system="") == "no"
def test_no_room(): assert j(disk_gb=5) == "no" and j(memory_gb=4.0) == "no" and j(python=[3, 8]) == "no"
def test_unknown_memory_is_said(): assert j(memory_gb=None) == "likely" and "could not read" in " ".join(F.judge({**X2, "memory_gb": None})["why"])
def test_look_runs(): F.judge(F.look())
