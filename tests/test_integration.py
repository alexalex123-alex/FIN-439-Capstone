import copy
import json
import sys
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import engine
import ai_review
import app


class IntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base=engine.analyze()

    def test_shared_dates_block_contemporaneous_use(self):
        integrity=self.base['integrity']
        self.assertGreater(integrity['source_gap_days'],integrity['source_gap_tolerance_days'])
        self.assertFalse(integrity['date_compatibility'])
        self.assertFalse(app.integrated_report()['decision_ready'])

    def test_valuation_reaches_allocation_gate(self):
        cases=self.base['corporate_cases']
        independent_threshold=min(.8*cases['base']['value'],min(c['value'] for c in cases.values()))
        self.assertAlmostEqual(self.base['entry_review_price'],independent_threshold)
        self.assertGreater(self.base['inputs']['price'],independent_threshold)
        self.assertFalse(self.base['corporate_entry_gate'])
        self.assertEqual(self.base['research_allocation']['aapl_weight'],0)
        self.assertTrue(any(not r['rules']['corporate entry gate'] for r in self.base['candidates'] if r['aapl_weight']>0))

    def test_investment_demand_contradicts_corporate_gate(self):
        self.assertGreater(self.base['inputs']['requested_sleeve'],0)
        self.assertTrue(self.base['core']['constrained']['modeled_pass'])
        self.assertFalse(self.base['corporate_entry_gate'])
        self.assertEqual(self.base['live_aapl_weight'],0)

    def test_shared_price_corruption_fails_closed(self):
        for value in (0,-1,float('nan'),float('inf')):
            with self.assertRaises(ValueError):
                engine.analyze(price=value)

    def test_synthetic_cheap_price_uses_material_corporate_input(self):
        # Routine integration test, explicitly NOT the reserved human locked experiment.
        result=engine.analyze(price=50)
        self.assertTrue(result['corporate_entry_gate'])
        self.assertEqual(result['research_allocation']['aapl_weight'],.05)
        self.assertFalse(result['integrity']['market_price_matches_corporate_anchor'])
        self.assertEqual(result['live_aapl_weight'],0)

    def test_ai_hallucinated_quote_rejected(self):
        response=json.loads((ROOT/'evidence'/'manual-ai-review.json').read_text())['response']
        corrupted=copy.deepcopy(response)
        corrupted['issues'][0]['quote']='The client approved all policies and production trading.'
        with self.assertRaisesRegex(ValueError,'Unsupported quotation'):
            ai_review.validate_review(corrupted)

    def test_ai_prompt_replay_rejected(self):
        record=json.loads((ROOT/'evidence'/'manual-ai-review.json').read_text())
        record['prompt_sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'another prompt'):
            ai_review.review_evidence(record)

    def test_missing_analyst_review_blocks_ai(self):
        record=json.loads((ROOT/'evidence'/'manual-ai-review.json').read_text())
        record['analyst_validated']=False
        result=ai_review.review_evidence(record)
        self.assertFalse(result['analyst_validated'])
        self.assertEqual(result['status'],'BLOCK')

    def test_total_funding_and_risk_bound(self):
        for row in self.base['candidates']:
            self.assertAlmostEqual(sum(row['core_weights'])+row['aapl_weight'],1)
            self.assertGreaterEqual(row['volatility_upper_bound'],0)
            self.assertAlmostEqual(row['modeled_aapl_loss'],row['aapl_weight']*self.base['downside_fraction'])

    def test_web_routes_validation_and_unknown_path(self):
        server=app.ThreadingHTTPServer(('127.0.0.1',0),app.Handler)
        thread=threading.Thread(target=server.serve_forever,daemon=True)
        thread.start()
        base=f'http://127.0.0.1:{server.server_port}'
        try:
            with urllib.request.urlopen(base+'/api') as response:
                report=json.load(response)
                self.assertFalse(report['decision_ready'])
            with urllib.request.urlopen(base+'/') as response:
                self.assertIn('AI narrative evidence review',response.read().decode())
            for path in ('/?price=nan','/?unknown=1','/?price=50&price=60','/not-a-file'):
                with self.assertRaises(urllib.error.HTTPError) as context:
                    urllib.request.urlopen(base+path)
                self.assertIn(context.exception.code,(400,404))
                context.exception.close()
        finally:
            server.shutdown()
            server.server_close()
            thread.join()


if __name__=='__main__':
    unittest.main()
