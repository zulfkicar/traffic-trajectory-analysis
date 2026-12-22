"""Run from the traffic directory with the environment in METHODS.md."""
import os
import sys
import asyncio
if not __debug__:
    raise SystemExit("Verification requires assertions. Disable Python optimization.")
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
for key in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[key] = '1'

from copy import deepcopy
import base64
from pathlib import Path

# Build the font cache before starting the kernel. On first use Matplotlib
# may otherwise emit a startup message into the notebook's captured stderr.
import matplotlib.font_manager
import nbformat
from nbclient import NotebookClient

saved = nbformat.read(Path('study.ipynb'), as_version=4)
nbformat.validate(saved)

def inspect_outputs(book):
    numbers, tables, plots = [], [], 0
    for cell in book.cells:
        if cell.cell_type != 'code':
            continue
        numbers.append(cell.execution_count)
        for out in cell.outputs:
            assert out.output_type != 'error'
            if out.output_type == 'stream':
                assert out.name == 'stdout', out.text
                tables.append(out.text)
            elif 'image/png' in out.data:
                assert base64.b64decode(out.data['image/png']).startswith(b'\x89PNG\r\n\x1a\n')
                plots += 1
            else:
                tables.append(out.data['text/plain'])
    assert numbers == list(range(1,len(numbers)+1))
    assert plots == 10, plots
    return tables

expected = inspect_outputs(saved)
fresh = deepcopy(saved)
for cell in fresh.cells:
    if cell.cell_type == 'code':
        cell.outputs = []
        cell.execution_count = None
NotebookClient(fresh, timeout=120, record_timing=False).execute()
nbformat.validate(fresh)
actual = inspect_outputs(fresh)
assert actual == expected, 'Regenerated tables or printed results differ from saved outputs'
print(f'PASS: fresh kernel, 10 PNG figures, {len(actual)} matching text and table outputs.')
