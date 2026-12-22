"""Pre-push hook: block outgoing commits that would publish private data."""
import ipaddress
from pathlib import Path
import re
import subprocess
import sys

WORDS = Path.home() / '.local/share/agents-private-words'
RULES = {
    'private key': r'-----BEGIN [A-Z ]*PRIVATE KEY',
    'access token': r'\b(?:gh[opsu]_\w{20}|github_pat_\w{20}|glpat-[\w-]{16}|sk-[\w-]{20}|tvly-[\w-]{10}'
                    r'|ctx7sk-[\w-]{10}|tskey-[\w-]{10}|xox[abprs]-[\w-]{10}|AKIA[A-Z0-9]{16}|AIza[\w-]{30})',
    'tailnet address': r'[\w-]+\.ts\.net\b',
    'project path': r'/srv/(?:projects|worktrees)/\w',
}
FILES = re.compile(r'\.(?:db|sqlite3?|jsonl|log)(?:-wal|-shm|-journal)?$|(?:^|/)\.env(?:\.|$)', re.I)
IPV4 = re.compile(r'(?<![\w.])\d{1,3}(?:\.\d{1,3}){3}(?![\w.])')


def git(*args):
    return subprocess.run(['git', *args], check=True, capture_output=True).stdout.decode('utf-8', 'replace')


def outgoing(remote, local, remote_sha):
    known = subprocess.run(['git', 'cat-file', '-e', f'{remote_sha}^{{commit}}'], capture_output=True).returncode == 0
    return git('rev-list', local, *(['^' + remote_sha] if known else ['--not', f'--remotes={remote}'])).split()


def added_lines(commit):
    """Yield (location, text) for the message, file names and every added line."""
    for line in git('show', '-s', '--format=%B', commit).splitlines():
        yield 'commit message', line
    name, columns = '?', 1
    diff = git('show', '--format=', '--cc', '-U0', '--no-color', '--no-ext-diff', '--no-textconv', '--no-renames', '--diff-filter=d', commit)
    in_hunk = False
    for line in diff.splitlines():
        if line.startswith('diff --'):
            in_hunk = False
            name = line.split(' b/')[-1] if ' b/' in line else line.split(' ', 2)[2]
            yield name, name
        elif line.startswith('@@'):
            in_hunk, columns = True, len(line) - len(line.lstrip('@')) - 1
        elif in_hunk and '+' in line[:columns] and '-' not in line[:columns]:
            yield name, line[columns:]
        elif line.startswith('Binary files'):
            print(f'note: {commit[:7]} {name}: binary file not checked', file=sys.stderr)


def problems(text, rules, is_name=False):
    found = [label for label, rule in rules.items() if rule.search(text)]
    if is_name and FILES.search(text):
        found.append('database, log or environment file')
    for match in IPV4.findall(text):
        try:
            if ipaddress.ip_address(match).is_global:
                found.append('public IP address')
        except ValueError:
            pass
    return found


def main():
    if not WORDS.is_file():
        sys.exit(f'Push blocked: {WORDS} is missing. Add private words, one per line.')
    rules = {label: re.compile(rule) for label, rule in RULES.items()}
    words = [w.strip() for w in WORDS.read_text().splitlines() if w.strip() and not w.startswith('#')]
    if words:
        rules['private word'] = re.compile(r'(?<!\w)(?:' + '|'.join(map(re.escape, words)) + r')(?!\w)', re.I)
    hits = set()
    for ref in sys.stdin:
        _, local, _, remote_sha = ref.split()
        if set(local) == {'0'}:
            continue
        for commit in outgoing(sys.argv[1], local, remote_sha):
            for where, text in added_lines(commit):
                hits.update((commit[:7], where, label) for label in problems(text, rules, where == text))
    # Name the place and the rule, never the matched text.
    for commit, where, label in sorted(hits):
        print(f'{commit} {where}: {label}', file=sys.stderr)
    if hits:
        sys.exit('Push blocked: outgoing commits contain private data.')


if __name__ == '__main__':
    main()
