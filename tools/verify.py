"""Run the published Python assertions locally (CPython, not the website UI).

The small adapter supports the JavaScript wrappers in the pinned curriculum;
unsupported wrappers fail explicitly rather than silently skipping a test.
"""
import ast
import contextlib
import io
import json
import pathlib
import re
import sys
import tempfile
import textwrap
import unittest
import importlib
from unittest.mock import patch

from build_reference import ROOT

sys.path.insert(0, str(ROOT / 'tools/vendor'))
from ast_helpers import Node


def unescape_js(value):
    escapes = {'n': '\n', 'r': '\r', 't': '\t', '\\': '\\', '`': '`', "'": "'", '"': '"', '$': '$'}
    return re.sub(r'\\([nrt\\`\'"$])', lambda m: escapes[m[1]], value)


def python_result(code, namespace):
    code = textwrap.dedent(code)
    # Python 3.14 changed ABC error wording; accept both exact messages.
    # The published test still requires Player() to raise TypeError.
    code = code.replace(
        'assert str(e) == "Can\'t instantiate abstract class Player with abstract method level_up"',
        'assert str(e) in ("Can\'t instantiate abstract class Player with abstract method level_up", "Can\'t instantiate abstract class Player without an implementation for abstract method \'level_up\'")',
    )
    tree = ast.parse(code)
    if tree.body and isinstance(tree.body[-1], ast.Expr):
        last = ast.Expression(tree.body.pop().value)
        exec(compile(tree, '<public-test>', 'exec'), namespace)
        return eval(compile(last, '<public-test>', 'eval'), namespace)
    exec(compile(tree, '<public-test>', 'exec'), namespace)


def run_hint(js, code, namespace):
    if 'pyodide.FS.writeFile' in js:
        module_name = 'budget' if '/budget.py' in js else 'shape_calculator'
        match = re.search(r"writeFile\('/home/pyodide/test_module.py',\s*`((?:\\.|[^`])*)`", js, re.S)
        if not match:
            raise ValueError('Unsupported embedded unittest')
        test = unescape_js(match[1])
        with tempfile.TemporaryDirectory() as folder:
            pathlib.Path(folder, module_name + '.py').write_text(code, encoding='utf-8')
            sys.path.insert(0, folder)
            sys.modules.pop(module_name, None)
            importlib.invalidate_caches()
            try:
                ns = {'__name__': 'reference_tests'}
                exec(test, ns)
                suite = unittest.defaultTestLoader.loadTestsFromTestCase(ns['UnitTests'])
                output = io.StringIO()
                result = unittest.TextTestRunner(stream=output).run(suite)
                assert result.wasSuccessful(), output.getvalue()
            finally:
                sys.path.remove(folder)
                sys.modules.pop(module_name, None)
        return
    if 'const regex =' in js:
        pattern = re.search(r'const regex = /(.*?)/m;', js)[1]
        assert re.search(pattern, code, re.M), 'Employee string concatenation does not match the requested expression'
        return
    matches = list(re.finditer(r"runPython\(\s*(`(?:\\.|[^`])*`|'(?:\\.|[^'])*'|\"(?:\\.|[^\"])*\")", js, re.S))
    if not matches:
        raise ValueError('Unsupported test wrapper')
    previous_end = 0
    for match in matches:
        prefix = js[previous_end:match.start()]
        test = unescape_js(match[1][1:-1])
        if '${' in match[1] and '\\${' not in match[1]:
            raise ValueError('Unsupported template interpolation')
        value = python_result(test, namespace)
        if 'assert.isFalse' in prefix:
            assert value is False, f'Expected False, got {value!r}'
        elif re.search(r'assert\(\s*!', prefix):
            assert not value, f'Expected false value, got {value!r}'
        elif re.search(r'assert\s*\(', prefix):
            assert value, f'Expected true value, got {value!r}'
        previous_end = match.end()


def verify_activity(record):
    source = (ROOT / record['source']).read_text(encoding='utf-8')
    code = (ROOT / record['reference']).read_text(encoding='utf-8')
    hints = source.split('# --hints--')[1].split('# --seed--')[0]
    tests = re.findall(r'^```js\n(.*?)^```', hints, re.M | re.S)
    setup_match = re.search(r'^# --before-each--\n(.*?)(?=^# --)', source, re.M | re.S)
    setups = re.findall(r'^```js\n(.*?)^```', setup_match[1], re.M | re.S) if setup_match else []
    failures = []
    runtime_error = None
    try:
        compile(code, record['reference'], 'exec')
    except Exception as exc:
        return {'id': record['id'], 'block': record['block'], 'step': record['step'], 'tests': len(tests), 'passed': 0, 'failures': [{'hint': 0, 'error': repr(exc)}], 'runtime_error': repr(exc)}
    for index, test in enumerate(tests, 1):
        output = io.StringIO()
        ns = {'__name__': '__main__', '_code': code, '_Node': Node}
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output), patch('builtins.input', return_value='9780132350884,13'):
            try:
                exec(compile(code, record['reference'], 'exec'), ns)
            except Exception as exc:
                runtime_error = repr(exc)
            try:
                for setup in setups:
                    run_hint(setup, code, ns)
                run_hint(test, code, ns)
            except Exception as exc:
                failures.append({'hint': index, 'error': repr(exc)})
    return {'id': record['id'], 'block': record['block'], 'step': record['step'], 'tests': len(tests), 'passed': len(tests) - len(failures), 'failures': failures, 'runtime_error': runtime_error}


def main():
    manifest = json.loads((ROOT / 'manifest.json').read_text(encoding='utf-8'))
    records = [r for r in manifest['activities'] if r['kind'] in ('workshop', 'lab')]
    if len(sys.argv) > 1:
        records = [r for r in records if sys.argv[1] in r['block']]
    results = []
    for i, record in enumerate(records, 1):
        result = verify_activity(record)
        results.append(result)
        if result['failures']:
            print(json.dumps(result), flush=True)
        if i % 100 == 0:
            print(f'Checked {i}/{len(records)} activities', flush=True)
    totals = {'activities': len(results), 'tests': sum(r['tests'] for r in results), 'passed': sum(r['passed'] for r in results), 'failed': sum(len(r['failures']) for r in results)}
    report = {'python': sys.version, 'revision': manifest['revision'], 'totals': totals, 'results': results}
    report_path = ROOT / ('validation.json' if len(sys.argv) == 1 else 'validation-partial.json')
    report_path.write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(totals))
    return bool(totals['failed'])


if __name__ == '__main__':
    sys.exit(main())
