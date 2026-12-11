import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class McpDojoProfileTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads(
            (ROOT / 'examples/mcp-dojo-profiles.json').read_text(encoding='utf-8'))

    def test_two_no_auth_profiles_use_the_documented_protocol(self):
        profiles = {item['id']: item for item in self.config['profiles']}
        self.assertEqual(set(profiles), {'oln-public', 'oln-local'})
        for profile in profiles.values():
            self.assertEqual(profile['auth'], {'type': 'none'})
            self.assertEqual(profile['protocolVersion'], '2025-06-18')
            self.assertFalse(any('secret' in key.lower() or 'token' in key.lower()
                                 for key in profile))

    def test_remote_default_matches_the_node_configuration(self):
        node = json.loads((ROOT / 'config/node.json').read_text(encoding='utf-8'))
        if 'mcp_endpoint' not in node:
            self.skipTest('this exported node has no configured MCP endpoint')
        remote = next(item for item in self.config['profiles']
                      if item['id'] == 'oln-public')
        url = remote['transport']['url']
        self.assertIn(node['mcp_endpoint'], url)
        self.assertIn('${OLN_MCP_URL:-', url)

    def test_local_profile_points_at_the_restricted_server(self):
        local = next(item for item in self.config['profiles']
                     if item['id'] == 'oln-local')
        self.assertEqual(local['transport']['kind'], 'stdio')
        self.assertIn('${OLN_ROOT}/scripts/oln_mcp.py', local['transport']['args'])
        self.assertEqual(local['transport']['cwd'], '${OLN_ROOT}')

    def test_interop_reports_do_not_carry_a_local_home_path(self):
        for name in ('reports/mcp-dojo-interop-2026-12-09.json',
                     'reports/mcp-dojo-profile-validation-2026-12-09.json'):
            path = ROOT / name
            if not path.exists():
                continue
            text = path.read_text(encoding='utf-8')
            self.assertNotIn('/Users/', text, name)
            self.assertNotIn('/home/', text, name)

    def test_no_profile_widens_the_security_boundary(self):
        text = json.dumps(self.config).lower()
        for forbidden in ('authorization', 'bearer', 'oauth', 'client_secret', 'api_key',
                          'allowselfsigned', 'http://localhost:8787/mcp'):
            self.assertNotIn(forbidden, text)


if __name__ == '__main__':
    unittest.main()
