"""Spawn supervision and CPU accounting for one source at a time.

The parent never enters an original-file parser. SIGKILL and SQLite recovery
therefore remain available even when a native parser cannot handle signals.
"""
import math
import multiprocessing
import os
import resource
import signal
import sys
import time
import json
from pathlib import Path

from catalog_io import canonical


def cpu_seconds():
    """User + system CPU seconds, including all reaped children (not wall time)."""
    return sum(usage.ru_utime + usage.ru_stime for usage in
               (resource.getrusage(resource.RUSAGE_SELF), resource.getrusage(resource.RUSAGE_CHILDREN)))


class CpuBudget:
    """Persist actual CPU work; an unmeasured hard interruption fails closed."""
    def __init__(self, home, generation, limit):
        self.path = home/(generation+'.cpu-time.json')
        self.limit = limit
        self.record = json.loads(self.path.read_text()) if self.path.exists() else {'charged_seconds': 0, 'invocations': []}
        if self.record.get('active'):
            raise ValueError('hard-interrupted CPU timing is unknown; coordinator must reconcile the time ledger')
        self.base = self.record['charged_seconds']
        self.start = cpu_seconds()
        self.last = -math.inf

    @property
    def elapsed(self):
        return self.base + cpu_seconds() - self.start

    def save(self, reserve=True, live_cpu_seconds=0):
        self.record.update(active=reserve, charged_seconds=self.elapsed+live_cpu_seconds,
                           measurement='user+system CPU seconds, parent and children')
        temp = self.path.with_suffix('.tmp')
        temp.write_bytes(canonical(self.record)+b'\n')
        os.replace(temp, self.path)
        self.last = time.monotonic()

    def tick(self, live_cpu_seconds=0):
        if time.monotonic()-self.last >= 1:
            self.save(live_cpu_seconds=live_cpu_seconds)
        if self.elapsed+live_cpu_seconds >= self.limit:
            raise TimeoutError('cumulative four-hour CPU budget reached')

    def finish(self):
        self.record['invocations'].append(cpu_seconds()-self.start)
        self.save(reserve=False)


class SourceTimeout(TimeoutError):
    def __init__(self, stage, elapsed, cpu, kind, limit):
        super().__init__(f'source {kind} limit reached ({limit:g} seconds)')
        self.failure = dict(reason='source-timeout', stage=stage, error_type='TimeoutError',
                            message=str(self), elapsed_seconds=elapsed, cpu_seconds=cpu,
                            limit_kind=kind, limit_seconds=limit)


def process_usage(pid):
    """Read live CPU and combined RSS without entering the worker or using ps."""
    def read(process):
        if sys.platform == 'darwin':
            import ctypes
            # sys/resource.h: rusage_info_v0; CPU fields are Mach absolute ticks.
            class Usage(ctypes.Structure):
                _fields_ = [('uuid', ctypes.c_ubyte*16)] + [(name, ctypes.c_uint64) for name in
                    ('user', 'system', 'idle', 'interrupt', 'pageins', 'wired', 'rss', 'footprint', 'start', 'exit')]
            usage = Usage()
            library = ctypes.CDLL('/usr/lib/libproc.dylib', use_errno=True)
            if library.proc_pid_rusage(process, 0, ctypes.byref(usage)) != 0:
                raise OSError(ctypes.get_errno(), 'cannot sample source process')
            scale = (ctypes.c_uint32*2)()
            ctypes.CDLL(None).mach_timebase_info(ctypes.byref(scale))
            return (usage.user+usage.system)*scale[0]/scale[1]/1e9, usage.rss
        # proc(5): after the process name, utime/stime are fields 14/15 and RSS 24.
        fields = Path(f'/proc/{process}/stat').read_text().rsplit(')', 1)[1].split()
        return ((int(fields[11])+int(fields[12]))/os.sysconf('SC_CLK_TCK'),
                int(fields[21])*os.sysconf('SC_PAGE_SIZE'))
    _, parent_rss = read(os.getpid())
    try:
        child_cpu, child_rss = read(pid)
    except (ProcessLookupError, FileNotFoundError):
        child_cpu = child_rss = 0  # exited between is_alive() and sampling
    return child_cpu, parent_rss+child_rss


def run_source(job, budget):
    # Imported here so tests can supply an importable parser fake to spawn.
    from build_representation import source_worker
    context = multiprocessing.get_context('spawn')
    progress, child_progress = context.Pipe(duplex=False)
    job = dict(job, cpu_hard_limit=max(1, math.ceil(min(job['cpu_seconds'], budget.limit-budget.elapsed))))
    child = context.Process(target=source_worker, args=(job, child_progress))
    started = time.monotonic()
    stage = 'source-start'
    live_cpu = 0.0
    finished = False
    error = None
    last_sample = -math.inf
    timeout = None
    children_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    children_cpu_start = children_start.ru_utime+children_start.ru_stime

    def drain(final=False):
        nonlocal stage, finished, error
        # A busy producer cannot postpone the deadline indefinitely. Once the
        # child has exited the pipe is finite and can safely be drained in full.
        remaining = None if final else 128
        while remaining is None or remaining > 0:
            if not progress.poll():
                break
            try:
                message = progress.recv()
            except EOFError:
                break
            stage = message.get('stage', stage)
            finished |= message.get('done', False)
            error = message.get('error', error)
            if remaining is not None:
                remaining -= 1

    def joined_cpu():
        usage = resource.getrusage(resource.RUSAGE_CHILDREN)
        return usage.ru_utime+usage.ru_stime-children_cpu_start

    try:
        child.start()
        child_progress.close()
        while True:
            # Drain the small progress messages before testing deadlines, including
            # messages written immediately before a native call stops yielding.
            drain()
            if error is not None:
                raise error
            alive = child.is_alive()
            elapsed = time.monotonic()-started
            if not alive:
                child.join()
                drain(final=True)  # completion may have arrived between poll and exit
                live_cpu = joined_cpu()
                budget.tick()  # joined CPU is now in RUSAGE_CHILDREN
                if error is not None:
                    raise error
                cpu_killed = child.exitcode == -signal.SIGXCPU or (
                    child.exitcode == -signal.SIGKILL and live_cpu >= job['cpu_hard_limit']-0.05)
                if cpu_killed:
                    raise SourceTimeout(stage, elapsed, live_cpu, 'cpu', job['cpu_seconds'])
                if child.exitcode != 0 or not finished:
                    raise RuntimeError(f'source worker exited without completion (exit {child.exitcode}, stage {stage})')
                if elapsed >= job['wall_seconds']:
                    raise SourceTimeout(stage, elapsed, live_cpu, 'wall', job['wall_seconds'])
                if live_cpu >= job['cpu_seconds']:
                    raise SourceTimeout(stage, elapsed, live_cpu, 'cpu', job['cpu_seconds'])
                return
            if time.monotonic()-last_sample >= 0.1:
                live_cpu, rss = process_usage(child.pid)
                last_sample = time.monotonic()
                # One sequential worker; reserve 1 GiB below the 6 GiB total cap
                # for allocation between samples and multiprocessing overhead.
                if rss >= 5*1024**3:
                    raise MemoryError('source worker and coordinator reached 5 GiB RSS guard')
            budget.tick(live_cpu)
            if elapsed >= job['wall_seconds']:
                raise SourceTimeout(stage, elapsed, live_cpu, 'wall', job['wall_seconds'])
            if live_cpu >= job['cpu_seconds']:
                raise SourceTimeout(stage, elapsed, live_cpu, 'cpu', job['cpu_seconds'])
            child.join(timeout=0.02)
    except SourceTimeout as caught:
        timeout = caught
        raise
    finally:
        if child.pid is not None:
            if child.is_alive():
                child.kill()  # no cooperative SIGINT/SIGTERM dependency
            child.join()
            if timeout is not None:
                timeout.failure['cpu_seconds'] = joined_cpu()
                timeout.failure['elapsed_seconds'] = time.monotonic()-started
            child.close()
        child_progress.close()
        progress.close()


def configure_worker(job):
    for name in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
                 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
        os.environ[name] = str(job['threads'])
    # The kernel backstop still works while Python is inside native code. The
    # parent samples fractional limits; RLIMIT_CPU requires whole CPU seconds.
    resource.setrlimit(resource.RLIMIT_CPU, (job['cpu_hard_limit'], job['cpu_hard_limit']))
    if sys.platform != 'darwin':
        resource.setrlimit(resource.RLIMIT_AS, (5*1024**3, 5*1024**3))
