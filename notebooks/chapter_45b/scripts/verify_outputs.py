from pathlib import Path
import json
import pandas as pd
root=Path(__file__).resolve().parents[1]
files=['Figure_45B_1_Monte_Carlo_Precision.png','Figure_45B_2_Distributed_Estimation.png','Figure_45B_3_Privacy_Utility.png','Figure_45B_4_Quantum_Query_Scaling.png']
for file in files: assert (root/'figures'/file).stat().st_size > 10_000, file
summ=json.loads((root/'outputs'/'summary_metrics.json').read_text())
assert abs(summ['weighted_minus_pooled']) < 1e-10
assert summ['n_synthetic_records_distributed']==1200
assert len(pd.read_csv(root/'outputs'/'privacy_utility.csv'))==7
print('Chapter 45B data and figure verification PASS')
