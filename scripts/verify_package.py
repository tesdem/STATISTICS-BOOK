from pathlib import Path
import json, nbformat
root = Path(__file__).resolve().parents[1]
m = json.loads((root / 'docs/notebook_manifest.json').read_text())
paths = [x['path'] for x in m]
assert len(paths) == len(set(paths)), 'Duplicate manifest paths'
actual = {p.relative_to(root).as_posix() for p in (root / 'notebooks').rglob('*.ipynb') if '.ipynb_checkpoints' not in p.parts}
assert set(paths) == actual, f'Unlisted: {actual-set(paths)}; missing: {set(paths)-actual}'
assert len(m) == 57, f'Expected 57 MASTER V11 notebooks, got {len(m)}'
assert len({x['chapter'] for x in m}) == 54, 'Expected 54 chapter units'
for path in paths:
    nbformat.validate(nbformat.read(root / path, as_version=4))
print('Manifest and notebook structure verified:', len(m), 'files across 54 chapter units')
