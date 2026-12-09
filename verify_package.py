"""Checks local artifacts honestly; missing external/human evidence is not waived."""
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def verify():
    checks=[]
    def add(name,passed,detail):
        checks.append({'name':name,'passed':bool(passed),'detail':detail})
    manifest=json.loads((ROOT/'evidence/reuse-hashes.json').read_text())
    mismatches=[]
    for item in manifest:
        p=ROOT/item['file']
        if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=item['sha256']:
            mismatches.append(item['file'])
    add('Preserved legacy file hashes',not mismatches,mismatches or 'All preserved bytes match the reuse ledger.')
    raw_manifest=json.loads((ROOT/'legacy/corporate/data/source_manifest.json').read_text())
    raw_errors=[]
    for item in raw_manifest:
        p=ROOT/'legacy/corporate/data/raw'/item['file']
        if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=item['sha256']:
            raw_errors.append(item['file'])
    add('Original corporate raw-source hashes',not raw_errors,raw_errors or 'All original snapshot hashes match.')
    required=['README.md','requirements.txt','.env.example','app.py','engine.py','ai_review.py',
              'docs/decision-memo.md','docs/validation-and-ai-use.md','docs/launch-post.md',
              'docs/submission-manifest.md','docs/submission-manifest.csv','evidence/visible-output.json']
    missing=[p for p in required if not (ROOT/p).is_file()]
    add('Required local source and written files',not missing,missing or 'Present.')
    adoption=ROOT/'evidence/analyst-decision-adoption.json'
    add('Analyst adopted decisions',adoption.exists(),'Direct review/adoption recorded; AI validation is separate.')
    import ai_review
    try:
        record=json.loads((ROOT/'evidence/manual-ai-review.json').read_text())
        review=ai_review.review_evidence(record)
        add('AI guard',True,'Saved response passes schema, source quotation and prompt hash checks.')
        route_complete=record.get('route')=='Purdue GenAI Studio API' or record.get('fallback_evidence_validated') is True
        add('Required AI route and independent validation',route_complete and review['analyst_validated'],
            'Purdue request or documented admissible failure/manual evidence AND analyst validation required.')
    except (OSError,ValueError,KeyError) as exc:
        add('AI guard',False,str(exc))
        add('Required AI route and independent validation',False,'No accepted complete evidence.')
    locked=ROOT/'evidence/locked-result.json'
    if locked.exists():
        result=json.loads(locked.read_text())
        locked_ok=bool(result.get('pre_run_github_commit') and result.get('remote_verified_utc')
                       and result.get('human_comparison_completed') is True)
    else:
        locked_ok=False
    add('Human AI-off pre-run GitHub lock and comparison',locked_ok,'See docs/locked-changed-input-record.md; no retroactive claim.')
    for number in (1,2,3):
        transcript=ROOT/f'docs/transcript-video-{number}.txt'
        add(f'Actual Video {number} transcript',transcript.exists() and transcript.stat().st_size>100,
            'Presence check only; verify against actual audio and YouTube captions.')
    publication_path=ROOT/'evidence/publication-check.json'
    publication=json.loads(publication_path.read_text()) if publication_path.exists() else {}
    add('GitHub and YouTube publication/access checks',publication.get('access_verified') is True,
        'Actual final links, durations, timestamps, face/captions and logged-out access need human review.')
    add('Brightspace receipt',bool(publication.get('brightspace_receipt')),'No submission has been claimed.')
    result={'build_date':'2026-12-08','submission_complete':all(c['passed'] for c in checks),'checks':checks}
    (ROOT/'evidence/package-status.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    for check in checks:
        print(('PASS' if check['passed'] else 'PENDING')+' '+check['name'])
    print('This checker cannot certify human authorship, video content or course acceptance.')
    return result


if __name__=='__main__':
    raise SystemExit(0 if verify()['submission_complete'] else 1)
