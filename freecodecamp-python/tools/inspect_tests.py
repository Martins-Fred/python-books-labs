import collections
import re
from build_reference import SOURCE

counts = collections.Counter()
for path in SOURCE.glob('*/*.md'):
    text = path.read_text(encoding='utf-8')
    hints = text.split('# --hints--')[-1].split('# --seed--')[0] if '# --hints--' in text else ''
    for test in re.findall(r'```js\n(.*?)```', hints, re.S):
        counts[re.sub(r'`(?:\\.|[^`])*`', 'PY', test).strip()] += 1
for wrapper, count in counts.most_common():
    print(count, wrapper)
