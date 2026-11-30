import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('athena', ROOT / 'athena.py')
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)

VALIDATOR = ROOT / 'core/tools/schema_validate.py'


def load_validator():
    s = importlib.util.spec_from_file_location('athena_validate', VALIDATOR)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.base = Path(self.enterContext(tempfile.TemporaryDirectory()))

    def test_offline_layouts(self):
        with patch('socket.socket.connect', side_effect=AssertionError), patch('subprocess.Popen', side_effect=AssertionError):
            for host in a.HOSTS:
                target = self.base / host
                ws = a.generate(host, target)
                for name in a.CORE + a.STRUCT:
                    self.assertEqual((ws / name).read_bytes(), (a.HERE / 'core' / name).read_bytes(), name)
                for card in a.CARDS:
                    rel = f'library/{card}.md'
                    self.assertEqual((ws / rel).read_bytes(), (a.HERE / 'core' / rel).read_bytes(), rel)
                for name in a.BOOT:
                    self.assertTrue((ws / name).is_file(), name)
                self.assertFalse((ws / 'INIT.md').exists())
                contract = json.loads((ws / 'BINDING.json').read_text())
                self.assertEqual(contract['bootstrap']['stage1'], 'BOOTSTRAP.md')
                self.assertEqual(contract['athena_binding']['host'], host)
                if host == 'hermes':
                    self.assertIn(str(ws), (target / 'SOUL.md').read_text())
                if host == 'agent-zero':
                    self.assertTrue(json.loads((ws / '.a0proj/project.json').read_text())['include_agents_md'])

    def test_assimilate_layout(self):
        with patch('socket.socket.connect', side_effect=AssertionError), patch('subprocess.Popen', side_effect=AssertionError):
            ws = a.generate('generic', self.base / 'legacy', assimilate=True)
        self.assertTrue((ws / 'INIT.md').is_file())
        self.assertFalse((ws / 'BOOTSTRAP.md').exists())
        self.assertFalse((ws / 'BOOTSTRAP-EXTENDED.md').exists())
        contract = json.loads((ws / 'BINDING.json').read_text())
        self.assertEqual(contract['bootstrap']['stage1'], 'INIT.md')

    def test_no_overwrite_or_inheritance(self):
        one = a.generate('generic', self.base / 'one')
        (one / 'TODO.md').write_text('private test item')
        with self.assertRaises(FileExistsError):
            a.generate('generic', one)
        two = a.generate('generic', self.base / 'two')
        self.assertEqual((one / 'TODO.md').read_text(), 'private test item')
        self.assertNotIn('private test item', (two / 'TODO.md').read_text())

    def test_external_tools_are_not_installed_or_enabled(self):
        with patch('socket.socket.connect', side_effect=AssertionError), patch('subprocess.Popen', side_effect=AssertionError):
            for host in a.HOSTS:
                dest = self.base / host
                ws = a.generate(host, dest)
                contract = json.loads((ws / 'BINDING.json').read_text())
                self.assertEqual(contract['optional_capabilities'], [])
                for name in ('.athena-mcp', 'mcp-servers.example.json', '.a0proj/mcp_servers.json', 'config.yaml'):
                    self.assertFalse((dest / name).exists(), name)
                self.assertFalse((ws / 'mcp-servers.example.json').exists())

    def test_validator_detects_missing_required_and_stale_bootstrap(self):
        ws = a.generate('generic', self.base / 'checked')
        v = load_validator()
        self.assertEqual(v.check(ws), [])
        (ws / 'STATE.md').unlink()
        self.assertIn('missing required node: STATE.md', v.check(ws))
        (ws / 'STATE.md').write_text('# Current state\n')
        (ws / 'BOOTSTRAP-COMPLETE.md').write_text('done\n')
        problems = v.check(ws)
        self.assertEqual(problems, ['BOOTSTRAP.md remains after BOOTSTRAP-COMPLETE.md'])
        (ws / 'BOOTSTRAP.md').unlink()
        # Stage 2 keeps its file until its own marker exists, so this is still clean.
        self.assertEqual(v.check(ws), [])
        (ws / 'BOOTSTRAP-EXTENDED-COMPLETE.md').write_text('done\n')
        self.assertEqual(v.check(ws), ['BOOTSTRAP-EXTENDED.md remains after BOOTSTRAP-EXTENDED-COMPLETE.md'])

    def test_validator_rejects_empty_contract_and_unsafe_path(self):
        ws = a.generate('generic', self.base / 'bad-contract')
        p = ws / 'BINDING.json'
        contract = json.loads(p.read_text())
        p.write_text('{}')
        self.assertTrue(load_validator().check(ws))
        contract['nodes']['../escape'] = {'class': 'state', 'required': True}
        p.write_text(json.dumps(contract))
        self.assertIn('unsafe node path: ../escape', load_validator().check(ws))

    def test_assimilation_markers_and_new_destination(self):
        old = self.base / 'old'
        old.mkdir()
        (old / 'TODO.md').write_text('existing private queue')
        with self.assertRaises(FileExistsError):
            a.generate('generic', old, assimilate=True)
        ws = a.generate('generic', self.base / 'stage', assimilate=True)
        v = load_validator()
        self.assertEqual(v.check(ws), [])
        (ws / 'INIT-COMPLETE.md').write_text('done')
        self.assertEqual(v.check(ws), ['INIT.md remains after INIT-COMPLETE.md'])
        (ws / 'INIT.md').unlink()
        self.assertEqual(v.check(ws), [])
        self.assertEqual((old / 'TODO.md').read_text(), 'existing private queue')

    def test_missing_bootstrap_without_marker(self):
        ws = a.generate('generic', self.base / 'missing-bootstrap')
        (ws / 'BOOTSTRAP.md').unlink()
        self.assertIn('BOOTSTRAP.md and its completion marker are missing', load_validator().check(ws))

    def test_validator_cli_exit_codes(self):
        ws = a.generate('generic', self.base / 'cli')
        ok = subprocess.run([sys.executable, '-IB', str(VALIDATOR), str(ws)], capture_output=True)
        self.assertEqual(ok.returncode, 0, ok.stdout)
        (ws / 'WARNING.md').unlink()
        bad = subprocess.run([sys.executable, '-IB', str(VALIDATOR), str(ws)], capture_output=True)
        self.assertEqual(bad.returncode, 1)
        missing = subprocess.run([sys.executable, '-IB', str(VALIDATOR), str(self.base)], capture_output=True)
        self.assertEqual(missing.returncode, 2)

    @unittest.skipUnless(Path('/usr/bin/lua5.4').exists() or Path('/usr/bin/lua').exists(), 'no lua')
    def test_schema_dump_is_valid_json(self):
        lua = '/usr/bin/lua5.4' if Path('/usr/bin/lua5.4').exists() else '/usr/bin/lua'
        out = subprocess.check_output([lua, str(ROOT / 'core/tools/schema_dump.lua'), str(ROOT / 'core/schema/SCHEMA.lua')])
        doc = json.loads(out)
        self.assertEqual(doc['schema']['model'], 'state_routed_mesh_graph')
        self.assertIn('BOOTSTRAP.md', doc['nodes'])
        self.assertEqual(doc['nodes']['BOOTSTRAP.md']['self_deleting'], True)


if __name__ == '__main__':
    unittest.main(verbosity=2)
