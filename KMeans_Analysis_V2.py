# Batikent V2 — reconstructed from QGIS console history, 12 December 2026.
# Run in QGIS Python console. Read-only: no layer edits or file writes.
# Original algorithm preserved; unused sklearn imports removed.
from qgis.core import QgsProject
from collections import Counter

layer = QgsProject.instance().mapLayersByName('Grid_Park_Durak_V2')[0]
print(layer.featureCount())
fields = ['park_oran', 'durak_yogunluk', 'park_erisim', 'durak_erisim', 'ortak_erisim']
print([(f, f in layer.fields().names()) for f in fields])
rows = [(f.id(), [float(f[n]) for n in fields]) for f in layer.getFeatures()]
print(len(rows))
assert len(rows) == 216, "Unexpected grid count"
import statistics as st
means = [st.mean(r[1][j] for r in rows) for j in range(len(fields))]
stds = [st.pstdev(r[1][j] for r in rows) for j in range(len(fields))]
print(list(zip(fields, means, stds)))
print(sorted([r[1][1] for r in rows], reverse=True)[:10])
print([(f.id(), f['grid_m2'], f['durak_sayi'], f['durak_yogunluk']) for f in layer.getFeatures() if f['durak_yogunluk'] > 1000])
import math
rows_adj = [(fid, [v[0], math.log1p(v[1]), v[2], v[3], v[4]]) for fid, v in rows]
print(len(rows_adj))
means = [st.mean(r[1][j] for r in rows_adj) for j in range(len(fields))]
stds = [st.pstdev(r[1][j] for r in rows_adj) for j in range(len(fields))]
X = [[(v[j]-means[j])/stds[j] for j in range(len(fields))] for fid, v in rows_adj]
print(len(X), len(X[0]))
import random
random.seed(42)
k = 4
centers = random.sample(X, k)
print(len(centers))
dist = lambda a, b: sum((x-y)**2 for x, y in zip(a, b))
labels = [min(range(k), key=lambda c: dist(x, centers[c])) for x in X]
print([labels.count(c) for c in range(k)])
for iteration in range(100):
    new_centers = [
        [st.mean(X[i][j] for i in range(len(X)) if labels[i] == c)
         for j in range(len(fields))]
        if c in labels else centers[c]
        for c in range(k)
    ]
    new_labels = [
        min(range(k), key=lambda c: dist(x, new_centers[c]))
        for x in X
    ]
    centers = new_centers
    if new_labels == labels:
        print('Converged:', iteration + 1)
        break
    labels = new_labels
else:
    print('Maximum iterations reached')
print('Cluster counts:', [labels.count(c) for c in range(k)])
for c in range(k):
    members = [rows[i][1] for i in range(len(rows)) if labels[i] == c]
    print('CLUSTER', c)
    for j, name in enumerate(fields):
        print(name, round(st.mean(v[j] for v in members), 2))
for c in range(k):
    members = [rows[i][1] for i in range(len(rows)) if labels[i] == c]
    print(c, [round(st.mean(v[j] for v in members), 2) for j in range(len(fields))])
wcss = sum(dist(x, centers[labels[i]]) for i, x in enumerate(X))
print(round(wcss, 4))
best_wcss = wcss
best_labels = labels[:]
best_centers = centers[:]
for seed in range(20):
    rng = random.Random(seed)
    C = rng.sample(X, k)
    for iteration in range(100):
        L = [min(range(k), key=lambda c: dist(x, C[c])) for x in X]
        new_C = [
            [st.mean(X[i][j] for i in range(len(X)) if L[i] == c)
             for j in range(len(fields))]
            if c in L else C[c]
            for c in range(k)
        ]
        if new_C == C:
            break
        C = new_C
    L = [min(range(k), key=lambda c: dist(x, C[c])) for x in X]
    score = sum(dist(x, C[L[i]]) for i, x in enumerate(X))
    if len(set(L)) == k and score < best_wcss:
        best_wcss = score
        best_labels = L[:]
        best_centers = C[:]
print('Initial WCSS:', round(wcss, 4))
print('Best WCSS:', round(best_wcss, 4))
print('Cluster counts:', [best_labels.count(c) for c in range(k)])
for c in range(k):
    members = [rows[i][1] for i in range(len(rows)) if best_labels[i] == c]
    print(c, [round(st.mean(v[j] for v in members), 2) for j in range(len(fields))])
scores = []
for i, x in enumerate(X):
    own = best_labels[i]
    same = [j for j in range(len(X)) if best_labels[j] == own and j != i]
    if not same:
        scores.append(0.0)
        continue
    a = st.mean(math.sqrt(dist(x, X[j])) for j in same)
    b = min(
        st.mean(math.sqrt(dist(x, X[j])) for j in range(len(X)) if best_labels[j] == c)
        for c in range(k) if c != own
    )
    scores.append((b-a)/max(a,b) if max(a,b) > 0 else 0.0)
print('Silhouette Score:', round(st.mean(scores), 4))

# Verify reproduced assignments against the existing map (no edits).
stored = {f.id(): int(f['cluster_id']) for f in layer.getFeatures()}
print('Stored counts:', sorted(Counter(stored.values()).items()))
print('Exact label matches:', sum(stored[fid] == best_labels[i] for i, (fid, _) in enumerate(rows)), '/', len(rows))
# Label numbers can be permuted without changing the partition.
from itertools import permutations
print('Best permutation matches:', max(sum(stored[fid] == perm[best_labels[i]] for i, (fid, _) in enumerate(rows)) for perm in permutations(range(k))), '/', len(rows))
