"""Integration adapter. Legacy finance engines are preserved byte for byte."""
import copy
import json
import math
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'legacy' / 'corporate'))
sys.path.insert(0, str(ROOT / 'legacy' / 'investment'))
import model as corporate
import project2 as investment

DEFAULTS = {'price': corporate.M['price'], 'wacc': corporate.BASE['wacc'],
            'requested_sleeve': .05, 'loss_budget': .01, 'issuer_cap': .08,
            'aapl_vol_assumption': .35, 'max_source_gap_days': 31}


def analyze(**overrides):
    if set(overrides) - set(DEFAULTS):
        raise ValueError('Unknown input.')
    cfg = {**DEFAULTS, **overrides}
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v)
           for v in cfg.values()):
        raise ValueError('Inputs must be finite numbers.')
    if not (1 <= cfg['price'] <= 1000 and .04 <= cfg['wacc'] <= .25
            and 0 <= cfg['requested_sleeve'] <= .08 and 0 <= cfg['loss_budget'] <= .05
            and 0 <= cfg['issuer_cap'] <= .08 and .05 <= cfg['aapl_vol_assumption'] <= 1
            and 0 <= cfg['max_source_gap_days'] <= 366):
        raise ValueError('Input outside supported research range.')
    cases = {}
    for name in ('low', 'base', 'high'):
        a = corporate.assumptions(name)
        if name == 'base':
            a['wacc'] = cfg['wacc']
        rows = corporate.project(a)
        cases[name] = {'value': corporate.value(rows, a)['per_share'],
                       'wacc': a['wacc'], 'year5_fcff_usd_m': rows[-1]['fcff']}
    core = investment.run()
    chosen = core['constrained']
    if chosen is None:
        raise ValueError('Inherited core has no feasible allocation.')
    floor = min(c['value'] for c in cases.values())
    threshold = min(.8 * cases['base']['value'], floor)
    drawdown = max(0, 1 - floor / cfg['price'])
    convergence = (cases['base']['value'] / cfg['price']) ** .2 - 1
    corporate_gate = cfg['price'] <= threshold + 1e-12
    proposed = min(cfg['requested_sleeve'], cfg['issuer_cap'],
                   cfg['loss_budget'] / drawdown if drawdown > 0 else cfg['issuer_cap'])
    # This is a sizing screen, not a claim that fair-value convergence is a forecast.
    candidates = []
    for step in range(17):
        sleeve = step * .005
        if sleeve > proposed + 1e-12:
            continue
        w = [(1 - sleeve) * v for v in chosen['weights']]
        # Cauchy-Schwarz upper bound, valid for any correlation in [-1,1].
        risk_bound = (1 - sleeve) * chosen['volatility'] + sleeve * cfg['aapl_vol_assumption']
        net_proxy = (1 - sleeve) * chosen['gross_return'] + sleeve * convergence - core['config']['cost_bps']/10000
        rules = {'corporate entry gate': corporate_gate or sleeve == 0,
                 'issuer cap': sleeve <= cfg['issuer_cap'] + 1e-12,
                 'BIL reserve': w[0] >= core['config']['reserve'] - 1e-12,
                 'volatility upper bound': risk_bound <= core['config']['risk_limit'] + 1e-12,
                 'net return proxy': net_proxy >= core['config']['target'] - 1e-12,
                 'AAPL modeled loss budget': sleeve * drawdown <= cfg['loss_budget'] + 1e-12,
                 'turnover': (sum(abs(a-b) for a,b in zip(w, investment.CURRENT)) + sleeve)/2
                             <= core['config']['turnover_limit'] + 1e-12}
        candidates.append({'aapl_weight': sleeve, 'core_weights': w, 'rules': rules,
                           'net_return_proxy': net_proxy, 'volatility_upper_bound': risk_bound,
                           'modeled_aapl_loss': sleeve * drawdown})
    passing = [r for r in candidates if all(r['rules'].values())]
    research = max(passing, key=lambda r:r['aapl_weight']) if passing else None
    gap = abs((date.fromisoformat(core['last_return']) - date.fromisoformat(corporate.DATA['cutoff'])).days)
    integrity = {'date_compatibility': gap <= cfg['max_source_gap_days'],
                 'market_price_matches_corporate_anchor': abs(cfg['price'] - corporate.M['price']) < 1e-9,
                 'source_gap_days': gap,
                 'source_gap_tolerance_days': cfg['max_source_gap_days']}
    return {'build_date': '2026-12-08', 'mode': 'Historical research replay; no live prices',
            'inputs': cfg, 'corporate_as_of': corporate.DATA['cutoff'],
            'portfolio_last_return': core['last_return'], 'corporate_cases': cases,
            'entry_review_price': threshold, 'downside_fraction': drawdown,
            'valuation_convergence_proxy': convergence,
            'corporate_entry_gate': corporate_gate,
            'core': core, 'candidates': candidates, 'research_allocation': research,
            'integrity': integrity, 'live_aapl_weight': 0.0,
            'action': 'DEFER new AAPL allocation; 0% live capital; paper research only',
            'system_recommendation': 'REVISE before decision use',
            'blockers': ['Inherited corporate and portfolio evidence dates differ.',
                         'Northbridge mandate approvals and price-download receipts remain incomplete.',
                         'Validated Purdue manual review retains the incomplete-mandate live-adoption blocker.',
                         'Human AI-off prediction, pre-run GitHub lock, and recordings are outstanding.']}


if __name__ == '__main__':
    result = analyze()
    (ROOT/'evidence'/'visible-output.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k:result[k] for k in ('corporate_cases','entry_review_price','research_allocation',
                                          'action','system_recommendation')}, indent=2))
