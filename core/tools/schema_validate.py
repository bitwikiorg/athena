#!/usr/bin/env python3
"""Check selected binding structure and filesystem invariants, read-only.

Exit 0 on success, 1 on inconsistency, 2 when BINDING.json is missing.
This is not a full JSON Schema, Lua graph, or factual state validator.
"""
import json
import sys
from pathlib import Path

REQUIRED = {'AGENTS.md', 'IDENTITY.md', 'SOUL.md', 'USER.md', 'WARNING.md', 'STATE.md', 'TODO.md'}
PROTECTED = {'IDENTITY.md', 'SOUL.md', 'USER.md', 'WARNING.md'}


def check(workspace: Path) -> list:
    workspace = workspace.resolve()
    contract = workspace / 'BINDING.json'
    if not contract.is_file():
        raise FileNotFoundError(contract)
    try:
        binding = json.loads(contract.read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        return [f'invalid instance contract: {exc}']
    if not isinstance(binding, dict) or any(not isinstance(binding.get(k), dict) for k in ('athena_binding', 'nodes', 'bootstrap')) or not isinstance(binding.get('invariants'), list) or not binding['invariants']:
        return ['invalid instance contract: missing or invalid sections']
    problems = []
    meta, nodes, boot = (binding[k] for k in ('athena_binding', 'nodes', 'bootstrap'))
    if meta.get('graph') != 'schema/SCHEMA.lua' or meta.get('host') not in ('generic', 'agent-zero', 'hermes', 'openclaw') or meta.get('instance_scope') != str(workspace) or meta.get('tier') not in ('minimal', 'standard', 'full') or not isinstance(meta.get('version'), str):
        problems.append('invalid instance metadata or workspace scope')
    for path in sorted(REQUIRED):
        if not isinstance(nodes.get(path), dict) or nodes[path].get('required') is not True:
            problems.append(f'missing required declaration: {path}')
    for path in sorted(PROTECTED):
        if not isinstance(nodes.get(path), dict) or nodes[path].get('protected') is not True:
            problems.append(f'missing protection declaration: {path}')
    for path, node in nodes.items():
        rel = Path(path)
        target = workspace / rel
        if not path or rel.is_absolute() or '..' in rel.parts or not target.resolve().is_relative_to(workspace):
            problems.append(f'unsafe node path: {path}')
            continue
        if not isinstance(node, dict) or node.get('class') not in ('state', 'history', 'library'):
            problems.append(f'invalid node declaration: {path}')
        elif node.get('required') and not target.is_file():
            problems.append(f'missing required node: {path}')
    stage1 = boot.get('stage1')
    expected = ('BOOTSTRAP-EXTENDED.md', 'BOOTSTRAP-COMPLETE.md', 'BOOTSTRAP-EXTENDED-COMPLETE.md') if stage1 == 'BOOTSTRAP.md' else (None, 'INIT-COMPLETE.md', None)
    if stage1 not in ('BOOTSTRAP.md', 'INIT.md') or tuple(boot.get(k) for k in ('stage2', 'completed_marker', 'stage2_completed_marker')) != expected or boot.get('delete_when') != 'stage_complete':
        return problems + ['invalid bootstrap contract']
    for stage, key in (('stage1', 'completed_marker'), ('stage2', 'stage2_completed_marker')):
        name, marker = boot[stage], boot[key]
        if name and marker and (workspace / marker).is_file() and (workspace / name).exists():
            problems.append(f'{name} remains after {marker}')
        if name and not (workspace / marker).is_file() and not (workspace / name).is_file():
            problems.append(f'{name} and its completion marker are missing')
    if boot['stage2'] and (workspace / boot['stage2_completed_marker']).is_file() and not (workspace / boot['completed_marker']).is_file():
        problems.append('stage 2 completed before stage 1')
    return problems


if __name__ == '__main__':
    target = Path(sys.argv[1] if len(sys.argv) > 1 else Path.cwd()).resolve()
    try:
        found = check(target)
    except FileNotFoundError as exc:
        print(f'no instance contract: {exc}')
        sys.exit(2)
    for item in found:
        print(item)
    print(f'{len(found)} problem(s) in {target}')
    sys.exit(1 if found else 0)
