import copy, json, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from brief import BriefError, check, load, blocks, markdown, html_doc, render, ROLES, SCHEMA
from jsonschema import Draft202012Validator

class BriefTests(unittest.TestCase):
    def setUp(self): self.b=json.loads((ROOT/'examples/session.json').read_text())
    def invalid(self,mutate):
        mutate(self.b)
        with self.assertRaises(BriefError):check(self.b)
    def test_schema(self):Draft202012Validator.check_schema(SCHEMA)
    def test_all_examples(self):
        for p in (ROOT/'examples').glob('*.json'): self.assertEqual(load(p)['schema_version'],'0.1')
    def test_unknown_evidence(self):self.invalid(lambda b:b['claims'][0].update(evidence=['missing']))
    def test_duplicate_evidence(self):self.invalid(lambda b:b['evidence'].append(copy.deepcopy(b['evidence'][0])))
    def test_duplicate_claim(self):self.invalid(lambda b:b['claims'].append(copy.deepcopy(b['claims'][0])))
    def test_missing_evidence(self):self.invalid(lambda b:b['claims'][0].update(evidence=[]))
    def test_uninspected_observation(self):self.invalid(lambda b:[e.update(access='reported') for e in b['evidence']])
    def test_documented_inaccessible(self):
        def f(b):b['claims'][0].update(assertion='documented',evidence=['E1']);b['evidence'][0]['access']='inaccessible'
        self.invalid(f)
    def test_critical_appendix(self):self.invalid(lambda b:b['claims'][3].update(placement='appendix'))
    def test_constraint_not_critical(self):self.invalid(lambda b:b['claims'][3].update(critical=False))
    def test_headline_absent(self):self.invalid(lambda b:b.update(headline='missing'))
    def test_headline_appendix(self):self.invalid(lambda b:b['claims'][0].update(placement='appendix'))
    def test_scope_required(self):self.invalid(lambda b:b['claims'][0].update(verification='none'))
    def test_production_scope(self):self.invalid(lambda b:b['claims'][0].update(delivery='operationally_verified'))
    def test_proposal_completed(self):self.invalid(lambda b:b['claims'][4].update(activity='implemented'))
    def test_multiple_actions(self):
        def f(b):a=copy.deepcopy(b['claims'][-1]);a['id']='next2';b['claims'].append(a)
        self.invalid(f)
    def test_baseline_reference(self):self.invalid(lambda b:b['baseline'].update(evidence=['x']))
    def test_baseline_uninspected(self):self.invalid(lambda b:b['evidence'][0].update(access='reported'))
    def test_external_disclosure(self):self.invalid(lambda b:b.update(audience='external'))
    def test_invalid_date(self):self.invalid(lambda b:b.update(as_of='2026-02-30'))
    def test_unknown_field(self):self.invalid(lambda b:b.update(progress_percentage=85))
    def test_control_character(self):self.invalid(lambda b:b.update(project='abc\u202exyz'))
    def test_duplicate_json_key(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'bad.json';p.write_text('{"project":1,"project":2}')
            with self.assertRaisesRegex(BriefError,'Duplicate JSON key'):load(p)
    def test_null_baseline_label(self):
        self.b['baseline']=None;self.assertIn('no verified baseline',str(blocks(check(self.b))))
    def test_all_modes_keep_critical(self):
        for mode in SCHEMA['properties']['mode']['enum']:
            self.b['mode']=mode; t=' '.join(t for _,t in blocks(check(self.b)))
            self.assertIn(self.b['claims'][3]['text'],t);self.assertIn(self.b['claims'][2]['qualifiers'][0],t)
    def test_headline_qualifier_retained(self):
        self.b['claims'][0]['qualifiers']=['Fixture scope only'];self.assertIn('Fixture scope only',str(blocks(check(self.b))))
    def test_html_injection(self):
        self.b['claims'][1]['text']='<script>alert(1)</script> & <img src="https://example.invalid/a">';t=html_doc(blocks(check(self.b)),'en');self.assertNotIn('<script>',t);self.assertNotIn('<img ',t);self.assertIn('&lt;script&gt;',t)
    def test_md_injection(self):
        self.b['claims'][1]['text']='[evil](https://example.invalid) <script>';t=markdown(blocks(check(self.b)));self.assertIn(r'\[evil\]',t);self.assertNotIn('<script>',t)
    def test_appendix_separation(self):
        self.b['claims'][1]['placement']='appendix'
        with tempfile.TemporaryDirectory() as d:
            render(self.b,d,'md');self.assertTrue((Path(d)/'appendix.md').exists());self.assertNotIn('40 of 40',(Path(d)/'brief.md').read_text());self.assertIn('40 of 40',(Path(d)/'appendix.md').read_text())
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            render(self.b,d,'md')
            with self.assertRaisesRegex(BriefError,'already exist'):render(self.b,d,'md')
    def test_sparse(self):
        self.b['claims']=[self.b['claims'][0]];self.b['baseline']=None
        with tempfile.TemporaryDirectory() as d:render(self.b,d,'pdf');self.assertTrue((Path(d)/'brief.pdf').exists())
    def test_overflow_fails_without_partial_files(self):
        for i in range(25):
            x=copy.deepcopy(self.b['claims'][1]);x.update(id=f'x{i}',text='Long factual observation. '*45);self.b['claims'].append(x)
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(BriefError,'overflow'):render(self.b,d,'all')
            self.assertEqual(list(Path(d).iterdir()),[])
    def test_pdf_all_examples_both_papers(self):
        import fitz
        for p in (ROOT/'examples').glob('*.json'):
            for paper in ('letter','a4'):
                with self.subTest(example=p.stem,paper=paper), tempfile.TemporaryDirectory() as d:
                    render(load(p),d,'all',paper)
                    with fitz.open(Path(d)/'brief.pdf') as pdf:self.assertEqual(len(pdf),1);self.assertGreater(len(pdf[0].get_text()),100)
                    self.assertTrue((Path(d)/'brief.png').exists())
    def test_pdf_escaped_literal(self):
        self.b['claims'][1]['text']='Literal <b> & <script> are plain text.'
        with tempfile.TemporaryDirectory() as d:render(self.b,d,'pdf')
    def test_glyph_fail(self):
        self.b['claims'][1]['text']='Unsupported rare glyph: \U0001FAE0'
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(BriefError):render(self.b,d,'pdf')

if __name__=='__main__':unittest.main()
