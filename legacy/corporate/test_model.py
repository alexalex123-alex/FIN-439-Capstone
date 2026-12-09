"""Financial tests; human locked test is intentionally separate and pending."""
import copy, hashlib, json, unittest
import model as m
class FinancialTests(unittest.TestCase):
    def test_course_known_answer(self):
        path=[]; cf=100
        for g in [.08,.06,.05,.04,.03]: cf*=1+g; path.append(cf)
        r=m.dcf_path(path,.10,.03,50,300,50)
        actual=path+[r[k] for k in ['pv_explicit','terminal_value','pv_terminal','ev','equity','per_share','terminal_share']]
        expected=[108,114.48,120.204,125.0122,128.7625,448.4408,1894.6486,1176.4277,1624.8685,1374.8685,27.4974,.7240]
        for a,e in zip(actual,expected): self.assertAlmostEqual(a,e,delta=.0001)
        self.assertAlmostEqual(m.dcf_path(path,.11,.03,50,300,50)['per_share'],23.41,delta=.01)
    def test_changed_input_direction(self):
        # AI-assisted technical expectation written in source before test execution.
        # Fixed operations: raising WACC by 100bp lowers value and changes no statement.
        a=m.assumptions(); rows=m.project(a); old=m.value(rows,a)
        b=dict(a,wacc=a['wacc']+.01); new=m.value(rows,b)
        self.assertLess(new['per_share'],old['per_share']); self.assertEqual(rows,m.project(b))
    def test_articulation_all_cases_and_stresses(self):
        for case in ['low','base','high']:
            a=m.assumptions(case)
            for r in m.project(a): m.check_row(r,a)
        self.assertEqual(len(m.whatifs()),4)
    def test_highest_risk_tax_definition(self):
        n=m.base_reconciliation(); self.assertEqual(n['delta_operating_nwc'],2070)
        h=m.H; old_delta=m.wc(h['2025'])-h['2025']['tax_payable']-(m.wc(h['2024'])-h['2024']['tax_payable'])
        self.assertEqual(old_delta,15655)
        self.assertEqual(old_delta-n['delta_operating_nwc'],13585)
        # This detects the old tax-balance contamination without asserting it is operating reinvestment.
    def test_base_against_independent_filing(self):
        self.assertEqual(m.H['2025']['ebit'],133050)
        self.assertEqual(m.H['2025']['capex'],12715)
        self.assertEqual(m.H['2025']['cash'],35934)
        self.assertEqual(m.M['basic_shares'],14776.353)
        self.assertEqual(m.H['2024']['opening_cash']-29965,772)
        # Independent manually read filing values; source-check notes identify printed pages.
    def test_source_availability(self):
        ledger=json.loads((m.ROOT/'data/fact_ledger.json').read_text())
        self.assertTrue(all(r['filed']<=m.DATA['cutoff'] for r in ledger))
        for x in json.loads((m.ROOT/'data/source_manifest.json').read_text()):
            self.assertEqual(hashlib.sha256((m.ROOT/'data/raw'/x['file']).read_bytes()).hexdigest(),x['sha256'])
    def test_cash_mutation_fails_loudly(self):
        a=m.assumptions(); r=m.project(a)[0]; r['cash']+=1000
        with self.assertRaises(ValueError): m.check_row(r,a)
    def test_fcfe_contamination_fails(self):
        a=m.assumptions(); r=m.project(a)[0]; r['fcff']-=10000
        with self.assertRaises(ValueError): m.check_row(r,a)
    def test_boundaries(self):
        for k,g,s in [(.03,.03,50),(.02,.03,50),(.1,.03,0),(.1,float('nan'),50)]:
            with self.assertRaises(ValueError): m.dcf_path([100]*5,k,g,50,300,s)
        with self.assertRaises(ValueError): m.dcf_path([100]*5,.1,.03,50,300,50,-1)
        # Negative explicit cash flows retain their economic sign.
        self.assertLess(m.dcf_path([-100,100,100,100,100],.1,.03,50,300,50)['ev'],m.dcf_path([0,100,100,100,100],.1,.03,50,300,50)['ev'])
    def test_wacc_growth_monotonicity(self):
        a=m.assumptions(); rows=m.project(a)
        values=[m.value(rows,dict(a,wacc=k))['per_share'] for k in [.075,.085,.095,.105,.115]]
        self.assertTrue(all(x>y for x,y in zip(values,values[1:])))
        values=[m.value(rows,dict(a,terminal_growth=g))['per_share'] for g in [.015,.02,.025,.03,.035]]
        self.assertTrue(all(x<y for x,y in zip(values,values[1:])))
    def test_bridge(self):
        a=m.assumptions(); r=m.value(m.project(a),a)
        self.assertEqual(r['nonoperating_assets'],107420)
        self.assertEqual(r['debt'],98657)
        self.assertAlmostEqual(r['equity']-r['ev'],8763)
        self.assertAlmostEqual(r['equity']/r['shares'],r['per_share'])
    def test_peer_definitions(self):
        for p in m.comps():
            self.assertAlmostEqual(p['ev']-p['market_cap'],p['debt']-p['cash_and_securities'])
            self.assertAlmostEqual(p['pe']*p['ni'],p['market_cap'])
            self.assertAlmostEqual(p['ev_ebit']*p['ebit'],p['ev'])
        self.assertEqual({p['ticker'] for p in m.comps()},{'MSFT','GOOGL'})
    def test_reverse_solution(self):
        a=m.assumptions(); self.assertAlmostEqual(m.reverse_dcf(m.project(a),a)['per_share'],m.M['price'])
    def test_stress_and_entry_decision(self):
        cases=m.scenarios(); stresses=m.whatifs()
        self.assertLess(stresses[-1]['valuation']['per_share'],cases['low']['valuation']['per_share'])
        self.assertEqual(m.committee_action(cases,stresses,m.M['price']),'Watch / defer; no position')
        self.assertTrue(m.committee_action(cases,stresses,60).startswith('Initiate'))
if __name__=='__main__': unittest.main(verbosity=2)
