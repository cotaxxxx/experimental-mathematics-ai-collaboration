#!/usr/bin/env python3
"""Low-memory driver for the 7-3 checker bundle v2.1 (written by the audit).

The bundle is NOT modified.  This driver imports its solver.py and calls the
same functions as run_production.  Two differences, neither touching a value:
  1. solver._TUPLE_CACHE (a pure cache of lattice points per radius) keeps the
     two search radii and only the newest evidence radius; a dropped table is
     rebuilt identically when needed.
  2. each finished row is saved to disk, so an interrupted run can continue.
Usage: python3 -B run_lowmem_7_3.py <bundle dir> <out dir> <jobs>
"""
import hashlib, importlib.util, os, pickle, resource, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed

SOLVER_SHA = '3753472401d3c734b999c64f01d63828d65b1a34776fb00a471301d785fe423d'

class SmallCache(dict):
    KEEP = (750, 2000)
    def __setitem__(self, key, value):
        for k in [k for k in self if k not in self.KEEP and k != key]:
            del self[k]
        super().__setitem__(key, value)

def load(bundle):
    path = os.path.join(bundle, 'solver.py')
    want = os.environ.get('LOWMEM_TEST_SHA', SOLVER_SHA)
    if hashlib.sha256(open(path, 'rb').read()).hexdigest() != want:
        raise SystemExit('solver.py hash mismatch')
    if 'solver73' in sys.modules:
        return sys.modules['solver73']
    spec = importlib.util.spec_from_file_location('solver73', path)
    m = importlib.util.module_from_spec(spec)
    sys.modules['solver73'] = m
    spec.loader.exec_module(m)
    m._TUPLE_CACHE = SmallCache()
    return m

def save(path, obj):
    with open(path + '.tmp', 'wb') as f:
        pickle.dump(obj, f); f.flush(); os.fsync(f.fileno())
    os.replace(path + '.tmp', path)

def reference(bundle):
    return load(bundle).certified_reference()

def row(bundle, out, i, y_ref):
    t = time.time()
    res = load(bundle)._production_row((i, y_ref))
    save(os.path.join(out, f'row_{i:02d}.pkl'), res)
    return i, time.time() - t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1048576

def main():
    bundle, out, jobs = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), int(sys.argv[3])
    os.makedirs(out, exist_ok=True)
    ref = os.path.join(out, 'y_ref.pkl')
    # one task per child process: memory goes back to the system after each row
    with ProcessPoolExecutor(jobs, max_tasks_per_child=1) as ex:
        if not os.path.exists(ref):
            save(ref, ex.submit(reference, bundle).result())
        y_ref = pickle.load(open(ref, 'rb'))
        # rows with the longest |n1| first: they take the longest
        todo = [i for i in sorted(range(22), key=lambda i: -abs(4 * i - 42))
                if not os.path.exists(os.path.join(out, f'row_{i:02d}.pkl'))]
        print('rows to do', len(todo), flush=True)
        for f in as_completed([ex.submit(row, bundle, out, i, y_ref) for i in todo]):
            i, dt, gb = f.result()
            print(f'row {i:02d} done {dt:.0f}s peak {gb:.2f} GB {time.strftime("%H:%M:%S")}', flush=True)
    S = load(bundle)
    results = [pickle.load(open(os.path.join(out, f'row_{i:02d}.pkl'), 'rb')) for i in range(22)]
    assert [r[0] for r in results] == list(range(22))
    S.write_cells(os.path.join(out, 'cells_main.csv'), [r for _, rows, _, _ in results for r in rows])
    S.write_cells(os.path.join(out, 'cells_check.csv'), [r for _, _, rows, _ in results for r in rows])
    S.write_edges(os.path.join(out, 'edges_main.csv'), [e for _, _, _, e in results])
    print('ALL DONE', flush=True)

if __name__ == '__main__':
    main()
