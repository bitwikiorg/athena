"""Generate a new Athena workspace; never merge into an existing profile."""
import argparse
import json
import os
from pathlib import Path
import shutil

HERE = Path(__file__).resolve().parent
CORE = 'AGENTS.md IDENTITY.md SOUL.md STATE.md TODO.md WARNING.md USER.md MEMORY.md LEARNINGS.md EXTENDING.md'.split()
CARDS = 'INDEX continuity delegation failure-recovery handoff memory-consent reasoning sources'.split()
STRUCT = ['schema/SCHEMA.lua', 'BINDING.schema.json', 'tools/schema_dump.lua', 'tools/schema_validate.py']
BOOT = ['BOOTSTRAP.md', 'BOOTSTRAP-EXTENDED.md']
HOSTS = ('generic', 'agent-zero', 'hermes', 'openclaw')
REQUIRED = ['AGENTS.md', 'IDENTITY.md', 'SOUL.md', 'USER.md', 'WARNING.md', 'STATE.md', 'TODO.md']


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8') as stream:
        stream.write(text)


def binding(host, ws, assimilate, capabilities):
    nodes = {name: {'class': 'state', 'required': True} for name in REQUIRED}
    for name in ('MEMORY.md', 'LEARNINGS.md', 'EXTENDING.md', 'schema/SCHEMA.lua',
                 'BINDING.schema.json', 'tools/schema_validate.py', 'tools/schema_dump.lua'):
        nodes[name] = {'class': 'state', 'required': False}
    nodes['IDENTITY.md']['protected'] = True
    nodes['SOUL.md']['protected'] = True
    nodes['USER.md']['protected'] = True
    nodes['WARNING.md']['protected'] = True
    stage1 = 'INIT.md' if assimilate else 'BOOTSTRAP.md'
    nodes[stage1] = {'class': 'state', 'required': False, 'self_deleting': True}
    if not assimilate:
        nodes['BOOTSTRAP-EXTENDED.md'] = {'class': 'state', 'required': False, 'self_deleting': True}
    return {
        'athena_binding': {'version': '1.0.0', 'graph': 'schema/SCHEMA.lua', 'tier': 'standard',
                           'instance_scope': str(ws), 'host': host},
        'nodes': nodes,
        'bootstrap': {'stage1': stage1, 'stage2': None if assimilate else 'BOOTSTRAP-EXTENDED.md',
                      'delete_when': 'stage_complete', 'completed_marker': 'INIT-COMPLETE.md' if assimilate else 'BOOTSTRAP-COMPLETE.md',
                      'stage2_completed_marker': None if assimilate else 'BOOTSTRAP-EXTENDED-COMPLETE.md'},
        'optional_capabilities': capabilities,
        'invariants': ['one_current_owner_per_claim', 'attempted_action_is_not_completed_action',
                       'memory_writes_require_operator_consent', 'protected_files_require_consent',
                       'bootstrap_files_delete_themselves_when_complete'],
    }


def generate(host, target, assimilate=False):
    target = target.expanduser().absolute()
    if os.path.lexists(target):
        raise FileExistsError(f'destination already exists: {target}')
    target = target.parent.resolve(strict=True) / target.name
    if target.is_relative_to(HERE):
        raise ValueError('keep private instances outside the template repository')
    if host not in HOSTS:
        raise ValueError('unknown host')
    ws = target / 'workspace' if host == 'hermes' else target
    target.mkdir(mode=0o700)
    try:
        for name in CORE + STRUCT:
            write(ws / name, (HERE / 'core' / name).read_text(encoding='utf-8'))
        for card in CARDS:
            name = f'library/{card}.md'
            write(ws / name, (HERE / 'core' / name).read_text(encoding='utf-8'))
        if assimilate:
            write(ws / 'INIT.md', (HERE / 'core/INIT.md').read_text(encoding='utf-8'))
        else:
            for name in BOOT:
                write(ws / name, (HERE / 'core' / name).read_text(encoding='utf-8'))
        boot = f'I am Athena. My continuity workspace is {ws}. Read AGENTS.md there and run its first-boot rule, then STATE.md, TODO.md and WARNING.md. Do not substitute another instance.\n'
        if host == 'hermes':
            write(target / 'SOUL.md', boot)
        elif host == 'agent-zero':
            write(ws / '.a0proj/project.json', json.dumps(dict(title='Athena', description='Portable Athena profile', instructions=boot, include_agents_md=True), indent=2) + '\n')
        write(ws / 'BINDING.json', json.dumps(binding(host, ws, assimilate, []), indent=2) + '\n')
    except BaseException:
        shutil.rmtree(target)  # only the new private directory created by this run
        raise
    return ws


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('host', choices=HOSTS)
    p.add_argument('destination', type=Path, help='new path outside this repository')
    p.add_argument('--assimilate', action='store_true', help='stage INIT.md in a new workspace for manual assimilation of an existing agent')
    args = p.parse_args()
    try:
        print(generate(args.host, args.destination, args.assimilate))
    except (OSError, ValueError, RuntimeError) as exc:
        p.exit(1, f'Athena: {exc}\n')
