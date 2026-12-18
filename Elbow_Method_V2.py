"""Reconstructed Elbow analysis for Batikent V2; not the original plotting script.
Run with Python 3 and matplotlib: python Elbow_Method_V2.py path/to/grid.gpkg
"""
import sqlite3
import statistics as st
import math
import random
import sys
from pathlib import Path

FIELDS = ['park_oran', 'durak_yogunluk', 'park_erisim', 'durak_erisim', 'ortak_erisim']

def main(path):
    with sqlite3.connect(path) as db:
        table = db.execute('SELECT table_name FROM gpkg_contents WHERE data_type=\'features\'').fetchone()[0]
        rows = db.execute('SELECT '+','.join(FIELDS)+' FROM "'+table.replace('"','""')+'" ORDER BY fid').fetchall()
    assert len(rows) == 216
    adjusted = [[v[0], math.log1p(v[1]), *v[2:]] for v in rows]
    means = [st.mean(v[j] for v in adjusted) for j in range(5)]
    stds = [st.pstdev(v[j] for v in adjusted) for j in range(5)]
    X = [[(v[j]-means[j])/stds[j] for j in range(5)] for v in adjusted]
    def dist(a,b): return sum((x-y)**2 for x,y in zip(a,b))
    scores = []
    for k in range(1,11):
        best = float('inf')
        for seed in [42, *range(20)]:
            C = random.Random(seed).sample(X,k)
            for _ in range(100):
                L = [min(range(k),key=lambda c:dist(x,C[c])) for x in X]
                new = [[st.mean(X[i][j] for i in range(len(X)) if L[i]==c) for j in range(5)] if c in L else C[c] for c in range(k)]
                if new == C: break
                C = new
            L = [min(range(k),key=lambda c:dist(x,C[c])) for x in X]
            if len(set(L)) == k:
                best = min(best,sum(dist(x,C[L[i]]) for i,x in enumerate(X)))
        scores.append(best)
        print(f'K={k}: WCSS={best:.4f}')
    import matplotlib.pyplot as plt
    plt.plot(range(1,11),scores,marker='o')
    plt.axvline(4,linestyle='--',label='Selected K = 4')
    plt.xlabel('Number of clusters (K)'); plt.ylabel('Within-cluster sum of squares (WCSS)')
    plt.title('Elbow Method – Batikent V2 (216 grid cells)'); plt.xticks(range(1,11)); plt.legend(); plt.tight_layout()
    plt.savefig(Path('Elbow_Method_V2_reconstructed.png'),dpi=180)

if __name__ == '__main__':
    main(sys.argv[1])
