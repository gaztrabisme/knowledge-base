"""Keep durable graph artifacts out of disposable linked Git worktrees."""
from pathlib import Path
import os
import subprocess


def guard_output(path, *, disposable_worktree=None):
    """Resolve symlinks and inspect the output's repo as well as this package's.

    Git's first worktree entry is the main checkout, regardless of branch name.
    An override must name the exact linked root, never an ancestor or boolean.
    Failure to inspect our own repository fails closed.
    """
    output = Path(path).expanduser().resolve()
    roots = set()
    package_repo = Path(__file__).resolve().parents[2]
    ancestor = output if output.is_dir() else output.parent
    while not ancestor.exists():
        ancestor = ancestor.parent
    for index, directory in enumerate(dict.fromkeys([package_repo, ancestor])):
        result = subprocess.run(['git', '-C', str(directory), 'worktree', 'list', '--porcelain', '-z'],
                                capture_output=True, check=False)
        if result.returncode:
            if index == 0:
                raise ValueError('cannot inspect Git worktrees; graph output refused')
            continue  # External output directory need not itself be a repository.
        entries = [Path(os.fsdecode(v[9:])).resolve()
                   for v in result.stdout.split(b'\0') if v.startswith(b'worktree ')]
        if not entries:
            raise ValueError('empty Git worktree inventory; graph output refused')
        roots.update(entries[1:])
    containing = [root for root in roots if output.is_relative_to(root)]
    named = Path(disposable_worktree).expanduser().resolve() if disposable_worktree is not None else None
    if named is not None and (not containing or any(root != named for root in containing)):
        raise ValueError('--disposable-worktree must name the exact linked worktree containing the output')
    if containing and named is None:
        raise ValueError(f'graph output is inside linked worktree {containing[0]}; '
                         'use the main checkout, or explicitly name --disposable-worktree ROOT')
    return output
