"""Read-only Mac load checks. Process arguments are inspected, never returned.

oMLX is a tenant only when its authenticated GET /api/status reports loaded or
loading models. An existing oMLX process with unavailable/invalid status refuses.
Known inference/training launch identities remain tenants by name. Other Python
workers count only when RSS exceeds --python-rss-gb (default 4 GiB), excluding
known MCP/tooling launch identities: subagent-mcp, pyright,
multiprocessing.resource_tracker and MCP servers. RSS is a no-sudo proxy for GPU
model residency, not device attribution; ps supplies KiB, converted using 1024.
Allowlisting inspects launch identity, never arbitrary prompts or arguments.
Other KB servers are conservative tenants: they can retain an MPS reranker.
The latency checker's --allow-idle-kb-servers opt-in allows KB workers only at
or below the Python RSS threshold. Health snapshots record the opt-in and count
of allowed KB servers; all other tenant rules remain unchanged.
"""
import argparse
import json
import math
import os
import re
import shlex
import subprocess
import sys
from contextlib import closing
from http.client import HTTPConnection, HTTPException
from pathlib import Path


class Refusal(RuntimeError):
    """A safe, explicit reason a latency receipt cannot be accepted."""


def parse_memory_pressure(output):
    match = re.search(r'System-wide memory free percentage:\s*(\d+)%', output)
    if not match or not 0 <= int(match[1]) <= 100:
        raise Refusal('memory_pressure did not report a valid free percentage')
    return int(match[1])


# Named inference/training workers stay conservative; oMLX additionally needs
# status evidence of model residency, not merely an idle app/server process.
TENANTS = {
    'omlx': r'\bomlx\b',
    'ollama': r'\bollama\b',
    'mlx': r'\bmlx[_-](?:lm|vlm|audio|whisper)\b',
    'llama.cpp': r'\bllama[._-](?:server|cli|cpp)\b',
    'LM Studio': r'\b(?:LM Studio|lmstudio|llmster)\b',
    'KB model worker': r'(?:^|/)knowledge_base(?:\.|/)(?:server|search)(?:\.py)?$',
    'training/image model': (r'\b(?:torchrun|torch(?:\.[\w]+)+|ComfyUI|'
                             r'stable[-_ ]diffusion|diffusionbee)\b|'
                             r'(?:^|/)(?:train|training|finetune)(?:[-_][\w.-]+)?\.py$'),
}

CHECKER = Path(__file__).with_name('check_latency.py').resolve()
DEFAULT_PYTHON_RSS_GB = 4
TOOLING = re.compile(
    r'(?:^|[/\.])(?:subagent[-_]mcp|pyright(?:[-_]langserver)?)(?:[/\.]|$)|'
    r'\bmultiprocessing\.resource_tracker\b|'
    r'(?:^|[/\.])(?:mcp(?:[-_]server[s]?)?|mcp[-_]server[s]?[-_][\w-]+)'
    r'(?:[/\.]|$)', re.IGNORECASE)


def read_omlx_status():
    """Read counters only; never expose the bearer key, response or error text."""
    try:
        settings = json.loads((Path.home() / '.omlx/settings.json').read_text())
        key = settings['auth']['api_key']
        if not isinstance(key, str) or not key:
            raise ValueError
        # HTTPConnection never follows redirects or sends the key to a proxy.
        with closing(HTTPConnection('127.0.0.1', 8000, timeout=5)) as connection:
            connection.request('GET', '/api/status', headers={'Authorization': f'Bearer {key}'})
            response = connection.getresponse()
            if response.status != 200:
                raise ValueError
            status = json.load(response)
        counters = {name: status[name] for name in ('models_loaded', 'models_loading')}
        if any(type(count) is not int or count < 0 for count in counters.values()):
            raise ValueError
        return counters
    except (OSError, ValueError, KeyError, TypeError, HTTPException):
        raise Refusal('oMLX process present but /api/status is unavailable or invalid; '
                      'GPU occupancy is unknown') from None


def find_gpu_tenants(output, *, python_rss_gb=DEFAULT_PYTHON_RSS_GB,
                     allow_idle_kb_servers=False):
    tenants, _ = _gpu_tenant_inventory(output, python_rss_gb=python_rss_gb,
                                      allow_idle_kb_servers=allow_idle_kb_servers)
    return tenants


def _gpu_tenant_inventory(output, *, python_rss_gb, allow_idle_kb_servers):
    """Return tenants and the allowed KB count from one scan, without argv."""
    if (isinstance(python_rss_gb, bool) or not isinstance(python_rss_gb, (int, float))
            or not math.isfinite(python_rss_gb) or python_rss_gb <= 0):
        raise Refusal('Python RSS threshold must be a positive finite number of GiB')
    tenants = []
    kb_servers_allowed = 0
    process_count = 0
    omlx_status = None
    for line in output.splitlines():
        parts = line.strip().split(None, 2)
        if not parts or not parts[0].isdigit():
            continue
        if len(parts) != 3 or not parts[1].isdigit():
            raise Refusal('GPU tenant process inventory has unreadable RSS (KiB)')
        process_count += 1
        command = parts[2]
        rss_kib = int(parts[1])
        # Match executable/script/module identity, never prompts, grep patterns,
        # or other arbitrary arguments (which can also contain credentials).
        if command.startswith(('/Applications/LM Studio.app/',
                               str(Path.home() / 'Applications/LM Studio.app/') + '/')):
            tenants.append({'pid': int(parts[0]), 'kind': 'LM Studio'})
            continue
        # ps renders argv without quoting every argument. Read only the launch
        # identity; parsing arbitrary trailing text as shell syntax is unreliable.
        lexer = shlex.shlex(command, posix=True)
        lexer.whitespace_split = True
        try:
            identity = next(lexer)
            # ps leaves executable paths with spaces unquoted. Recover a real
            # Python executable prefix, without mistaking an argument for one.
            if identity.startswith('/') and not Path(identity).is_file():
                match = re.match(r'(/.+?/pythonw?(?:\d+(?:\.\d+)*)?)(?:\s|$)',
                                 command, re.IGNORECASE)
                if match and Path(match[1]).is_file():
                    identity = match[1]
                    lexer = shlex.shlex(command[len(identity):], posix=True)
                    lexer.whitespace_split = True
        except (ValueError, StopIteration):
            raise Refusal('GPU tenant process inventory has an unparseable executable') from None
        is_python = bool(re.fullmatch(r'pythonw?(?:\d+(?:\.\d+)*)?',
                                     Path(identity).name, re.IGNORECASE))
        if is_python:
            try:
                target = next(lexer, '')
                while target.startswith('-') and not target.startswith(('-m', '-c')):
                    if target == '--':
                        target = next(lexer, '')
                        break
                    if target in {'-W', '-X', '--check-hash-based-pycs'}:
                        next(lexer, '')
                    target = next(lexer, '')
                # ps drops argument quotes; resource_tracker uses Python -c.
                # Recognize only its fixed launch prefix, not arbitrary code.
                if target.startswith('-c'):
                    code = (re.split(r'\s-c\s+', command, maxsplit=1)[-1]
                            if target == '-c' else target[2:])
                    identity = ('multiprocessing.resource_tracker' if re.match(
                        r"[\"']?from multiprocessing\.resource_tracker import main;", code)
                                else '')
                elif target == '-m':
                    identity = next(lexer, '')
                elif target.startswith('-m'):
                    identity = target[2:]
                else:
                    identity = target
            except ValueError:
                identity = ''
            is_checker = identity and (Path(identity).resolve() == CHECKER
                or re.search(r'(?:^|/)check_latency\.py$|^scripts\.fp\.check_latency$', identity))
            if is_checker:
                if int(parts[0]) != os.getpid():
                    tenants.append({'pid': int(parts[0]), 'kind': 'another latency checker'})
                continue
        for kind, pattern in TENANTS.items():
            if re.search(pattern, identity, re.IGNORECASE):
                if (kind == 'KB model worker' and allow_idle_kb_servers
                        and rss_kib <= python_rss_gb * 1024 ** 2):
                    kb_servers_allowed += 1
                    break
                if kind == 'omlx':
                    if omlx_status is None:
                        omlx_status = read_omlx_status()
                    if not any(omlx_status.values()):
                        break
                tenants.append({'pid': int(parts[0]), 'kind': kind})
                break
        else:
            if (is_python and rss_kib > python_rss_gb * 1024 ** 2
                    and not TOOLING.search(identity)):
                tenants.append({'pid': int(parts[0]), 'kind': 'Python worker (possible GPU tenant)'})
    if not process_count:
        raise Refusal('GPU tenant process inventory is unreadable')
    return tenants, kb_servers_allowed


def mac_health(*, python_rss_gb=DEFAULT_PYTHON_RSS_GB, allow_idle_kb_servers=False):
    if sys.platform != 'darwin':
        raise Refusal('this gate requires the Mac and memory_pressure')
    try:
        memory = subprocess.run(['/usr/bin/memory_pressure'], capture_output=True,
                                text=True, check=True, timeout=10)
        processes = subprocess.run(['/bin/ps', '-ww', '-axo', 'pid=,rss=,command='], capture_output=True,
                                   text=True, check=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        raise Refusal('cannot read memory_pressure or GPU tenant process inventory') from None
    if not processes.stdout.strip():
        raise Refusal('GPU tenant process inventory is empty')
    free_percent = parse_memory_pressure(memory.stdout)
    tenants, kb_servers_allowed = _gpu_tenant_inventory(
        processes.stdout, python_rss_gb=python_rss_gb,
        allow_idle_kb_servers=allow_idle_kb_servers)
    guard = f'loaded/loading oMLX; named model workers; unlisted Python RSS > {python_rss_gb:g} GiB'
    if allow_idle_kb_servers:
        guard += f'; KB workers allowed at RSS <= {python_rss_gb:g} GiB'
    return {'free_percent': free_percent, 'gpu_tenants': tenants, 'gpu_guard': guard,
            'allow_idle_kb_servers': allow_idle_kb_servers, 'kb_servers_allowed': kb_servers_allowed}


def require_quiet(health):
    free = health['free_percent']
    if not isinstance(free, (int, float)) or not 0 <= free <= 100:
        raise Refusal('memory free percentage is unknown')
    if free < 20:
        raise Refusal(f'memory_pressure free {free}% is below 20%; wait for a quiet window')
    if health['gpu_tenants']:
        holders = ', '.join(f"{t['kind']} pid {t['pid']}" for t in health['gpu_tenants'])
        raise Refusal(f'Mac GPU tenant present ({holders}); wait for its owner to release it')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--python-rss-gb', type=float, default=DEFAULT_PYTHON_RSS_GB,
                        help='generic Python tenant RSS threshold in GiB (default: 4)')
    args = parser.parse_args()
    try:
        health = mac_health(python_rss_gb=args.python_rss_gb)
        print(json.dumps(health, indent=2))
        require_quiet(health)
    except Refusal as error:
        print(f'REFUSED: {error}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
