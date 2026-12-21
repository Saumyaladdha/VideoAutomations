"""Subject profiles: what is special to one subject, read by the shared steps.

Each subject has a folder subjects/<slug>/ :
  profile.json   settings the code reads (voice persona, answer formats, length by marks, screen options, patterns)
  guide.md       the subject's prompt for the agents: nuances by question pattern and by chapter
  playbook.md    the research behind it (how the teachers' model answers are written)
  checks.py      optional: def check(L, err, warn) with rules only this subject has (an account must tally, …)
  blocks.js/.css optional: board blocks only this subject has (journal and account for Accountancy, …)

The defaults below apply to every subject; a profile.json overrides them key by key (see pipeline/rules/subjects.md)."""
import importlib.util, json, os, re
from common import SUBJECTS, load

ALIASES = {'mathematics': 'maths', 'math': 'maths', 'accounts': 'accountancy', 'business studies': 'business-studies', 'bst': 'business-studies',
           'political science': 'political-science', 'polity': 'political-science', 'eco': 'economics'}

# ---- answer formats: the layout of the exam copy. A lesson names one in "format".
#   given      required | optional | never : must the copy open with a Given / To find block?
#   marks_on   the board items that may carry marks in this format
#   needs      board items the copy must contain at least once (any one of a tuple written "a|b")
FORMATS = {
    'numerical':        {'given': 'required', 'marks_on': ['write', 'point', 'draw', 'fig'], 'needs': []},
    'derivation':       {'given': 'optional', 'marks_on': ['write', 'point', 'draw', 'fig'], 'needs': []},
    'mcq':              {'given': 'optional', 'marks_on': ['write', 'point', 'draw', 'fig'], 'needs': []},
    'assertion-reason': {'given': 'never', 'marks_on': ['write', 'point', 'draw', 'fig'], 'needs': []},
    'points':           {'given': 'never', 'marks_on': ['point', 'write', 'draw', 'fig'], 'needs': ['point']},
    'case':             {'given': 'optional', 'marks_on': ['point', 'write', 'table', 'reveal', 'draw', 'fig'], 'needs': []},
    'table':            {'given': 'optional', 'marks_on': ['table', 'reveal', 'write', 'point', 'journal', 'account', 'draw', 'fig'], 'needs': ['table|journal|account']},
    'diagram':          {'given': 'never', 'marks_on': ['point', 'write', 'fig', 'draw'], 'needs': ['fig|draw']},
    'reaction':         {'given': 'optional', 'marks_on': ['write', 'point', 'draw', 'fig'], 'needs': []},
}
# ---- length by marks: (least seconds, most seconds, least asks, most asks) of the main path
LENGTH = {'1': [40, 100, 2, 3], '2': [80, 165, 2, 4], '3': [165, 255, 3, 5], '4': [200, 320, 4, 6], '5': [290, 440, 5, 8], '6': [330, 500, 5, 8], '8': [400, 600, 6, 9]}   # asks: pipeline/rules/visual-first.md
# ---- the 16 question patterns found in the 19,468 past-year questions (data/pyq-bank), in 6 groups, and the format each usually takes
PATTERNS = {
    'direct-fact': ('Recall', 'mcq'), 'definition-or-statement': ('Recall', 'points'), 'standard-derivation-or-proof': ('Recall', 'derivation'), 'standard-diagram': ('Recall', 'diagram'),
    'formula-numerical': ('Routine working', 'numerical'), 'procedure-or-format': ('Routine working', 'table'),
    'conceptual-reasoning': ('Reasoning', 'points'), 'compare-or-differentiate': ('Reasoning', 'table'), 'misconception-check': ('Reasoning', 'assertion-reason'),
    'multi-step-numerical': ('Application', 'numerical'), 'situation-application': ('Application', 'case'), 'what-if-prediction': ('Application', 'points'), 'identify-from-case': ('Application', 'case'),
    'graph-or-data-interpretation': ('Interpretation', 'case'), 'source-analysis': ('Interpretation', 'case'),
    'opinion-or-evaluation': ('Evaluation', 'points'),
}
DEFAULT = {
    'teacher': {'role': 'teacher', 'terms': 'English subject terms said the way Indian teachers say them', 'scene': 'pointing at a board'},
    'screen': {'auto_fractions': True},
    'formats': FORMATS, 'length': LENGTH, 'asks': {'avoid': []}, 'never_on_screen': [],
}

def slug(subject):
    s = re.sub(r'\s+', ' ', str(subject or 'physics').strip().lower()); s = ALIASES.get(s, s)
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def folder(subject): return os.path.join(SUBJECTS, slug(subject))

def profile(subject):
    """The subject's settings: the defaults, overridden by subjects/<slug>/profile.json."""
    p = load(os.path.join(folder(subject), 'profile.json'), {}) or {}
    out = json.loads(json.dumps(DEFAULT)); out['slug'] = slug(subject); out['name'] = p.get('name') or str(subject)
    for k, v in p.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            for k2, v2 in v.items():
                if isinstance(v2, dict) and isinstance(out[k].get(k2), dict): out[k][k2] = {**out[k][k2], **v2}
                else: out[k][k2] = v2
        else: out[k] = v
    return out

def checks(subject):
    """The subject's own check(L, err, warn), or None."""
    f = os.path.join(folder(subject), 'checks.py')
    if not os.path.exists(f): return None
    spec = importlib.util.spec_from_file_location('subject_checks_' + slug(subject).replace('-', '_'), f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return getattr(m, 'check', None)

def block_files(subject):
    """(js text, css text) of the subject's own board blocks; empty strings when it has none."""
    rd = lambda n: open(os.path.join(folder(subject), n), encoding='utf8').read() if os.path.exists(os.path.join(folder(subject), n)) else ''
    return rd('blocks.js'), rd('blocks.css')

def block_types(subject):
    """Names of the board blocks the subject adds (read from `BOARDX.name =` in its blocks.js)."""
    return sorted(set(re.findall(r'^BOARDX\.(\w+)\s*=', block_files(subject)[0], re.M)))
