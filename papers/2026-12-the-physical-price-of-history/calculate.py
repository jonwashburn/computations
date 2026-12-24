import sys
if not __debug__:raise SystemExit("Optimization forbidden")
import csv,json,unittest
from pathlib import Path
import model,independent,check_paper

def main():
    d=model.calculate()
    error=independent.compare(model.law,(model.H,model.G),d)
    d["max_absolute_error"]=error
    check_paper.verify(Path("main.tex").read_text(encoding="utf8"),d)
    suite=unittest.defaultTestLoader.discover("tests")
    if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():raise SystemExit(1)
    with open("results.json","x") as f:json.dump(d,f,indent=2,sort_keys=True)
    with open("register.csv","x",newline="") as f:
        w=csv.writer(f)
        w.writerow(["provenance","prefix","intact","word","probability"])
        for i in range(4):
            w.writerow(["[Calculated]",i,4-i," ".join(x["label"] for x in d["rows"][:i]),
                        d["rows"][i-1]["probability"] if i else "1"])
    print("[Calculated] Two sources, 729 amplitudes each. Maximum absolute difference",error)
    print("[Calculated] Minimum supply for 100 contacts with 10 returned",d["minimum"])
if __name__=="__main__":main()

