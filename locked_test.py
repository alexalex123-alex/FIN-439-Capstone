"""Student-operated experiment: never substitutes AI text for a human prediction."""
import hashlib
import json
import subprocess
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
import engine

ROOT = Path(__file__).resolve().parent
PREDICTION = ROOT/'docs'/'locked-prediction.json'
RESULT = ROOT/'evidence'/'locked-result.json'


def git(*args):
    return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()


def prepare():
    if PREDICTION.exists():
        raise SystemExit('Prediction already exists. Preserve it; do not overwrite a locked record.')
    print('Close AI tools and write this prediction yourself. No changed result is computed here.')
    author = input('Your name: ').strip()
    new = float(input('Choose a NEW requested AAPL weight, decimal 0 to .08, other than .05: '))
    if not 0 <= new <= .08 or new == .05:
        raise SystemExit('Choose a different supported weight.')
    direction = input('Your expected direction through corporate gate, sizing and final decision: ').strip()
    reasoning = input('Your causal reasoning, conditions and uncertainty: ').strip()
    attestation = input('Type HUMAN AI-OFF to attest you authored the prediction without AI: ')
    if not author or not direction or not reasoning or attestation != 'HUMAN AI-OFF':
        raise SystemExit('Incomplete human record; nothing saved.')
    record = {'author':author, 'authorship':'Human AI-off attestation; not independently verified',
              'prepared_utc':datetime.now(timezone.utc).isoformat(),
              'input':'requested_sleeve','old':.05,'new':new,'units':'fraction of total portfolio',
              'expected_direction':direction,'reasoning':reasoning,
              'engine_sha256':hashlib.sha256((ROOT/'engine.py').read_bytes()).hexdigest()}
    PREDICTION.write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
    print('Saved prediction only. Commit and push ALL source/data and this record to GitHub BEFORE run.')


def run(commit, repository):
    if RESULT.exists():
        raise SystemExit('A locked result already exists. Do not overwrite it.')
    if len(commit)!=40 or any(c not in '0123456789abcdef' for c in commit):
        raise SystemExit('Provide the full 40-character pre-run Git commit.')
    if repository.count('/')!=1 or any(c not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-._/' for c in repository):
        raise SystemExit('Repository must be owner/name.')
    if git('status','--porcelain','--untracked-files=normal'):
        raise SystemExit('Working tree must be clean before the experiment.')
    if git('rev-parse','HEAD') != commit:
        raise SystemExit('Check out the exact locked commit before running.')
    relative = 'docs/locked-prediction.json'
    local = PREDICTION.read_bytes()
    url = f'https://raw.githubusercontent.com/{repository}/{commit}/{relative}'
    # Public read-back proves the prediction is accessible remotely before calculation.
    with urllib.request.urlopen(url,timeout=20) as response:
        remote = response.read()
    if local != remote:
        raise SystemExit('GitHub prediction bytes differ; no run performed.')
    record = json.loads(local)
    if record['engine_sha256'] != hashlib.sha256((ROOT/'engine.py').read_bytes()).hexdigest():
        raise SystemExit('Engine changed after prediction; no run performed.')
    verified = datetime.now(timezone.utc).isoformat()
    before = engine.analyze()
    after = engine.analyze(requested_sleeve=record['new'])
    result = {'pre_run_github_commit':commit,'prediction_url':url,'remote_verified_utc':verified,
              'run_utc':datetime.now(timezone.utc).isoformat(),'prediction':record,
              'before':before,'after':after,
              'human_review_required':'Add actual direction, expected-v-actual, decision effect and diagnosis to docs/locked-changed-input-record.md.'}
    RESULT.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('Executed once and saved evidence/locked-result.json. Complete the human comparison and push results.')


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    subs = parser.add_subparsers(dest='command',required=True)
    subs.add_parser('prepare')
    runner = subs.add_parser('run')
    runner.add_argument('--commit',required=True)
    runner.add_argument('--repository',required=True)
    args = parser.parse_args()
    if args.command == 'prepare':
        prepare()
    else:
        run(args.commit,args.repository)
