import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import ai_review


class ApiEvidenceTests(unittest.TestCase):
    def test_http_400_body_is_saved_and_key_redacted(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            (root/'evidence').mkdir()
            key='synthetic-credential-value'
            error=ai_review.urllib.error.HTTPError(ai_review.ENDPOINT,400,'Bad Request',{},
                  io.BytesIO(('Model unavailable; echoed credential '+key).encode()))
            request=ai_review.urllib.request.Request(ai_review.ENDPOINT)
            with patch.object(ai_review,'ROOT',root), \
                 patch.object(ai_review.urllib.request,'urlopen',side_effect=error):
                with self.assertRaisesRegex(RuntimeError,'Model unavailable') as caught:
                    ai_review.request_json(request,key,'mock-model')
            self.assertNotIn(key,str(caught.exception))
            records=list((root/'evidence').glob('purdue-http-error-*.json'))
            self.assertEqual(len(records),1)
            text=records[0].read_text()
            self.assertNotIn(key,text)
            record=json.loads(text)
            self.assertEqual(record['http_status'],400)
            self.assertIn('[REDACTED]',record['response_body_redacted'])

    def response(self, quote):
        content={'summary':'Review required.', 'issues':[{
            'source_id':'corporate','quote':quote,
            'inference':'The dated evidence needs scope review.','severity':'block'}]}
        return {'model':'mock-model','choices':[{'message':{'content':json.dumps(content)}}]}

    def exercise(self, replies, should_fail=False):
        # Synthetic transport only: no actual credential or network call is used.
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            (root/'evidence').mkdir()
            source=[{'id':'corporate','text':'A genuine source quote.'}]
            streams=[io.StringIO(json.dumps(r)) for r in replies]
            with patch.object(ai_review,'ROOT',root), patch.object(ai_review,'sources',return_value=source), \
                 patch.dict('os.environ',{'GENAI_API_KEY':'synthetic-test-only'}), \
                 patch.object(ai_review.urllib.request,'urlopen',side_effect=streams) as transport, \
                 contextlib.redirect_stdout(io.StringIO()):
                if should_fail:
                    with self.assertRaisesRegex(ValueError,'Evidence saved'):
                        ai_review.call_purdue()
                    result=None
                else:
                    result=ai_review.call_purdue()
            records=[json.loads(p.read_text()) for p in sorted((root/'evidence').glob('purdue-review-*.json'))]
            self.assertEqual(len(records),len(replies))
            self.assertEqual(transport.call_count,len(replies))
            for record in records:
                self.assertNotIn('synthetic-test-only',json.dumps(record))
                self.assertIn('raw_api_response',record)
                self.assertFalse(record['analyst_validated'])
            return result,records

    def test_valid_response_is_saved_without_secret(self):
        result,records=self.exercise([self.response('genuine source quote')])
        self.assertEqual(result['validation_status'],'passed')
        self.assertEqual(records[0]['raw_api_response'],self.response('genuine source quote'))

    def test_rejected_original_and_corrected_response_are_both_preserved(self):
        result,records=self.exercise([self.response('invented approval'),self.response('genuine source quote')])
        self.assertEqual(records[0]['validation_status'],'rejected')
        self.assertIn('Unsupported quotation',records[0]['validation_error'])
        self.assertEqual(records[1]['validation_status'],'passed')
        self.assertEqual(result['attempt'],2)
        self.assertEqual(len(records[1]['messages']),3)

    def test_two_invalid_responses_stop_without_acceptance(self):
        result,records=self.exercise([self.response('invented one'),self.response('invented two')],True)
        self.assertIsNone(result)
        self.assertTrue(all(r['validation_status']=='rejected' for r in records))


if __name__=='__main__':
    unittest.main()
