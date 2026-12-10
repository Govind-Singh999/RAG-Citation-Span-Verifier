import unittest
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from main import analyze


class UtilityTests(unittest.TestCase):
    def test_case_01(self):
        self.assertEqual(analyze({'documents': {'d': 'Alpha beta'}, 'citations': [{'id': 'a', 'source': 'd', 'start': 0, 'end': 5, 'quote': 'Alpha'}, {'id': 'b', 'source': 'd', 'start': 6, 'end': 10, 'quote': 'Beta'}]}), {'valid': 1, 'invalid': 1, 'findings': [{'id': 'b', 'reason': 'quote_mismatch'}]})
    def test_case_02(self):
        self.assertEqual(analyze({'documents': {}, 'citations': []}), {'valid': 0, 'invalid': 0, 'findings': []})
    def test_case_03(self):
        self.assertEqual(analyze({'documents': {'d': 'é😀'}, 'citations': [{'id': 'a', 'source': 'd', 'start': 1, 'end': 2, 'quote': '😀'}]}), {'valid': 1, 'invalid': 0, 'findings': []})
    def test_case_04(self):
        self.assertEqual(analyze({'documents': {}, 'citations': [{'id': 'a', 'source': 'd', 'start': 0, 'end': 1, 'quote': 'x'}]}), {'valid': 0, 'invalid': 1, 'findings': [{'id': 'a', 'reason': 'missing_source'}]})
    def test_case_05(self):
        self.assertEqual(analyze({'documents': {'d': 'a'}, 'citations': [{'id': 'a', 'source': 'd', 'start': 0, 'end': 2, 'quote': 'a'}]}), {'valid': 0, 'invalid': 1, 'findings': [{'id': 'a', 'reason': 'out_of_bounds'}]})
    def test_case_06(self):
        with self.assertRaises(ValueError):
            analyze({'documents': {'d': 'a'}, 'citations': [{'id': 'a', 'source': 'd', 'start': 1, 'end': 1, 'quote': 'a'}]})
    def test_case_07(self):
        with self.assertRaises(ValueError):
            analyze({})
    def test_cli_demo(self):
        root = Path(__file__).resolve().parents[1]
        p = subprocess.run([sys.executable, '-B', str(root/'main.py'), str(root/'examples/input.json')], capture_output=True, text=True, timeout=10)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(json.loads(p.stdout), json.loads((root/'examples/output.json').read_text(encoding='utf-8')))

    def test_cli_bad_json(self):
        with TemporaryDirectory() as tmp:
            f = Path(tmp)/'bad.json'; f.write_text('{')
            p = subprocess.run([sys.executable, '-B', str(Path(__file__).resolve().parents[1]/'main.py'), str(f)], capture_output=True, text=True, timeout=10)
            self.assertEqual(p.returncode, 2)

if __name__ == '__main__':
    unittest.main()
