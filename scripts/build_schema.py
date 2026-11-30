"""Rebuild the versioned interchange schema (standard library only)."""
import json
from pathlib import Path

def st(n=1200): return {'type':'string','minLength':1,'maxLength':n,'pattern':r'\S'}
def en(*v): return {'enum':list(v)}
def ar(items, maxn=50, minn=0): return {'type':'array','items':items,'minItems':minn,'maxItems':maxn}
def obj(props, optional=()): return {'type':'object','properties':props,'required':[k for k in props if k not in optional],'additionalProperties':False}
ident={'type':'string','pattern':'^[A-Za-z][A-Za-z0-9_-]{0,31}$'}
refs=dict(ar(ident),uniqueItems=True)
claim=obj({'id':ident,'text':st(),'role':en('change','finding','implication','constraint','decision','alternative','action'),'assertion':en('observed','documented','inferred','proposed','unknown'),'activity':en('proposed','planned','in_progress','implemented','reviewed','tested','validated','unknown','not_applicable'),'verification':en('none','synthetic_fixture','historical','controlled_experiment','production','not_applicable','unknown'),'delivery':en('not_deployed','deployed','operationally_verified','not_applicable','unknown'),'evidence':refs,'qualifiers':ar(st(500),5),'critical':{'type':'boolean'},'placement':en('main','appendix')})
schema={'$schema':'https://json-schema.org/draft/2020-12/schema','title':'Executive brief 0.1',**obj({'schema_version':{'const':'0.1'},'project':st(180),'period':st(120),'as_of':{'type':'string','format':'date'},'language':en('en','es'),'mode':en('daily','session','weekly','research','engineering','experiment','decision','meeting','portfolio','risk','release','learning'),'audience':en('personal','ceo','engineering','data_science','project_management','external'),'disclosure':en('private','internal','external_approved'),'synthetic':{'type':'boolean'},'baseline':{'anyOf':[{'type':'null'},obj({'text':st(500),'evidence':dict(refs,minItems=1)})]},'headline':ident,'claims':ar(claim,60,1),'evidence':ar(obj({'id':ident,'locator':st(400),'kind':en('document','conversation','code','test_output','query_output','tracker','other'),'access':en('inspected','reported','inaccessible')}),60),'assumptions':ar(st(500),5)})}
(Path(__file__).resolve().parents[1]/'assets/brief.schema.json').write_text(json.dumps(schema,indent=2)+'\n')
