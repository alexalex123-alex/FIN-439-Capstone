"""Local-only Python web application. Standard library; no install step."""
import html
import json
import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse, urlencode
import engine
import ai_review


def integrated_report(**inputs):
    result = engine.analyze(**inputs)
    try:
        result['ai_review'] = ai_review.review_evidence()
    except (ValueError, KeyError, OSError, json.JSONDecodeError) as exc:
        result['ai_review'] = {'status':'BLOCK', 'reason':str(exc)}
    result['decision_ready'] = (result['ai_review']['status'] != 'BLOCK'
                                and result['integrity']['date_compatibility']
                                and not result['blockers'])
    return result


def render(result):
    esc = lambda x:html.escape(str(x))
    pct = lambda x:f'{x:.2%}'
    cfg = result['inputs']
    rows = ''.join(f'<tr><td>{esc(k)}</td><td>${v["value"]:,.2f}</td><td>{pct(v["wacc"])}</td><td>${v["year5_fcff_usd_m"]:,.0f}m</td></tr>'
                   for k,v in result['corporate_cases'].items())
    core = result['core']['constrained']
    portfolio = ''.join(f'<tr><td>{ticker}</td><td>{pct(weight)}</td></tr>'
                        for ticker,weight in zip(engine.investment.TICKERS,core['weights']))
    concerns = result['ai_review'].get('response',{}).get('issues',[])
    issues = ''.join(f'<li><b>{esc(i["severity"])}</b>: {esc(i["inference"])}<blockquote>{esc(i["quote"])}</blockquote></li>' for i in concerns)
    fields = [('price','AAPL scenario price (USD/share)',1,1000,.01),
              ('wacc','Base WACC (decimal)',.04,.25,'any'),
              ('requested_sleeve','Requested AAPL weight (decimal)',0,.08,.005),
              ('loss_budget','AAPL downside loss budget (decimal)',0,.05,.001)]
    controls = ''.join(f'<label>{label}<input name="{name}" type="number" min="{lo}" max="{hi}" step="{step}" value="{cfg[name]}" required></label>' for name,label,lo,hi,step in fields)
    research = result['research_allocation']
    research_text = f'{pct(research["aapl_weight"])} AAPL; volatility upper bound {pct(research["volatility_upper_bound"])}' if research else 'No feasible research allocation'
    return f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Integrated Finance | Committee Review</title><style>
:root{{font-family:Segoe UI,Arial,sans-serif;color:#e6edf5;background:#0b1422}}body{{max-width:1100px;margin:auto;padding:32px 24px}}h1{{font-size:36px}}h2{{font-size:21px;color:#75d9d0}}p,li{{line-height:1.6}}.tag{{color:#ffca7a}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}}section,form{{background:#152338;border:1px solid #32445c;border-radius:12px;padding:22px;margin:18px 0}}table{{width:100%;border-collapse:collapse}}th,td{{padding:10px;text-align:left;border-bottom:1px solid #32445c}}label{{display:block;margin:12px 0}}input{{display:block;width:90%;padding:9px;margin-top:5px}}button,a.button{{background:#75d9d0;color:#0b1422;padding:12px 20px;border:0;border-radius:6px;font-weight:bold}}a{{color:#75d9d0}}blockquote{{color:#aebed3;border-left:2px solid #75d9d0;padding-left:15px}}summary{{cursor:pointer}}pre{{white-space:pre-wrap;overflow-wrap:anywhere}}.notice{{border-color:#e6b568}}</style>
<p>I used OpenAI Codex for integration, tests and drafts, and Purdue Studio's gemma4:26b-a4b for narrative evidence review. The analysis and decision are mine. Alex adopted the decisions December 8 and accepted the AI-review disposition December 9, 2026.</p><p>Education, not investment advice.</p>
<p class="tag">HISTORICAL RESEARCH REPLAY · BUILT DECEMBER 8, 2026</p><h1>One committee. Two connected engines.</h1>
<section class="notice"><h2>{esc(result['system_recommendation'])}</h2><p>{esc(result['action'])}</p><p>Decision ready: <b>{result['decision_ready']}</b> · AI evidence gate: <b>{esc(result['ai_review']['status'])}</b></p></section>
<div class="grid"><form method="get"><h2>Explore a research scenario</h2>{controls}<button>Recalculate</button> <a href="/">Reset</a><p>Changes are hypothetical. WACC changes only the base case; downside/upside remain independent cases. No locked experiment runs here.</p></form>
<section><h2>What passes between components</h2><p>Corporate entry threshold <b>${result['entry_review_price']:.2f}/share</b> and downside <b>{pct(result['downside_fraction'])}</b> flow into the investment sizing screen.</p><p>Corporate entry gate: <b>{result['corporate_entry_gate']}</b></p><p>Research screen: <b>{esc(research_text)}</b></p><p>Live AAPL allocation: <b>0.00%</b></p><p>A five-year valuation-convergence proxy excludes dividends and is not an expected-return forecast. AAPL volatility is an explicit 35% assumption; the risk bound assumes maximum positive correlation.</p></section></div>
<div class="grid"><section><h2>AAPL corporate cases</h2><table><tr><th>Case</th><th>USD/share</th><th>WACC</th><th>FY2030 FCFF</th></tr>{rows}</table><p>Corporate evidence boundary: {esc(result['corporate_as_of'])}. Valuation horizon: FY2026–FY2030.</p></section>
<section><h2>Inherited constrained core</h2><table><tr><th>Asset</th><th>Core weight</th></tr>{portfolio}</table><p>Net proxy {pct(core['net_return'])}; annual estimated volatility {pct(core['volatility'])}. Last portfolio return: {esc(result['portfolio_last_return'])}.</p></section></div>
<section class="notice"><h2>Cross-component integrity</h2><p>Evidence dates differ by {result['integrity']['source_gap_days']} days; allowed research tolerance {cfg['max_source_gap_days']} days. Date compatibility: <b>{result['integrity']['date_compatibility']}</b>.</p><p>The mismatch blocks use as one contemporaneous decision. The analyst must refresh both components to a documented common boundary.</p></section>
<section><h2>AI narrative evidence review</h2><p>{esc(result['ai_review'].get('route','Unavailable'))}. Model: {esc(result['ai_review'].get('model','Unavailable'))}. Analyst validated: {result['ai_review'].get('analyst_validated',False)}. Guard checks exact source quotes and schema; it cannot certify interpretation.</p><ul>{issues}</ul><p>Alex accepted the documented disposition December 9. Isolation wording applies to the inherited files, not this working adapter. Unsupported incompatibility/growth claims were rejected; incomplete mandate evidence still blocks live use. Actual API failure and manual correction chain are preserved in docs/purdue-manual-validation.md. No further key entry is needed for this saved review.</p></section>
<section><h2>Required before decision use</h2><ul>{''.join('<li>'+esc(x)+'</li>' for x in result['blockers'])}</ul></section>
<details><summary>Inspect full calculation output</summary><pre>{esc(json.dumps(result,indent=2))}</pre></details><p><a href="/api?{esc(urlencode(cfg))}">Download scenario JSON</a> · <a href="/health">Health check</a></p></html>'''


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlparse(self.path)
        if path.path == '/health':
            body, content_type, status = b'{"status":"ok"}', 'application/json', 200
        elif path.path in ('/', '/api'):
            try:
                query = parse_qs(path.query, keep_blank_values=True)
                if any(len(v)!=1 for v in query.values()):
                    raise ValueError('Duplicate input.')
                report = integrated_report(**{k:float(v[0]) for k,v in query.items()})
                content_type = 'application/json' if path.path=='/api' else 'text/html'
                body = (json.dumps(report,indent=2) if path.path=='/api' else render(report)).encode()
                status = 200
            except (ValueError, TypeError) as exc:
                body, content_type, status = ('Invalid input: '+str(exc)).encode(), 'text/plain', 400
        else:
            body, content_type, status = b'Not found', 'text/plain', 404
        self.send_response(status)
        self.send_header('Content-Type',content_type+'; charset=utf-8')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--port',type=int,default=8503)
    args = parser.parse_args()
    server = ThreadingHTTPServer(('127.0.0.1',args.port),Handler)
    print(f'Open http://127.0.0.1:{args.port} · Ctrl+C stops the app.', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
