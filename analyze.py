"""Compare reported temperature errors. No training data required."""
import csv
from statistics import mean
from pathlib import Path
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent

def read():
    with (ROOT / "cases.csv").open() as f:
        return {int(r["case"]): {k: float(v) for k,v in r.items() if k != "case"}
                for r in csv.DictReader(f)}

def gain(reference, actual):
    return 100 * (reference - actual) / reference

def compare(data, metric):
    u = [data[i]["uniform_"+metric] for i in range(7,17)]
    n = [data[i]["network_"+metric] for i in range(7,17)]
    return mean(u), mean(n), gain(mean(u), mean(n)), sum(a>b for a,b in zip(u,n))

if __name__ == "__main__":
    data = read()
    fig, axes = plt.subplots(1,2,figsize=(10,5),sharey=True)
    for ax,m in zip(axes, ("mae","rmse")):
        print(m, "uniform mean, network mean, gain %, wins:", compare(data,m))
        values = [gain(r["uniform_"+m],r["network_"+m]) for r in data.values()]
        ax.barh(range(11), values, color=["#08796b" if x>0 else "#bf512b" for x in values])
        ax.axvline(0,color="#334155",lw=1)
        ax.axhline(.5,color="gray",ls=":")
        ax.set_yticks(range(11),["Demo"]+list(map(str,range(7,17))))
        ax.set_title(m.upper()+" reduction (%)")
        ax.spines[:].set_visible(False)
    axes[0].invert_yaxis()
    fig.suptitle("Neural vs uniform sampling  |  324 readings per hour",fontsize=16)
    fig.text(.5,.03,"Left: uniform wins     /     Right: neural wins     •     Synthetic temperature signals",ha="center")
    fig.tight_layout(rect=(0,.07,1,.97))
    fig.savefig(ROOT/"comparison.png",dpi=200)
