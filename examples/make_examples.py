"""Create three fictional demonstrations; no private user data."""
import json
from pathlib import Path
D=Path(__file__).resolve().parent

def c(i,text,role,assertion='observed',activity='not_applicable',verification='not_applicable',delivery='not_applicable',evidence=(),qualifiers=(),critical=False,placement='main'):
    return dict(id=i,text=text,role=role,assertion=assertion,activity=activity,verification=verification,delivery=delivery,evidence=list(evidence),qualifiers=list(qualifiers),critical=critical,placement=placement)
def e(i,locator,kind='document',access='inspected'):return dict(id=i,locator=locator,kind=kind,access=access)
def brief(project,mode,claims,evidence,language='en',audience='personal',baseline=None):
    return dict(schema_version='0.1',project=project,period='29 Nov 2026' if language=='en' else '29 nov 2026',as_of='2026-11-29',language=language,mode=mode,audience=audience,disclosure='internal',synthetic=True,baseline=baseline,headline=claims[0]['id'],claims=claims,evidence=evidence,assumptions=[])
examples={
'session':brief('Early advertising signal research','session',[
 c('c1','Join logic is ready for a historical sample; data validation is still blocked.','change',activity='tested',verification='synthetic_fixture',delivery='not_deployed',evidence=['E1','E2','E3']),
 c('c2','SQL join implemented; all 40 of 40 fictional fixture rows reconciled.','finding',activity='tested',verification='synthetic_fixture',evidence=['E1','E2']),
 c('c3','The join enables a test of whether faster click signals predict profitability.','implication','inferred',evidence=['E1'],qualifiers=['No predictive association has been measured.'],critical=True),
 c('c4','Historical query not executed: query permission missing.','constraint',evidence=['E3'],critical=True),
 c('c5','Confirm read-only query access, then execute a historical sample.','action','proposed',activity='planned'),
 ],[e('E1','Synthetic session log, section 1'),e('E2','Synthetic session log, section 2','test_output'),e('E3','Synthetic session log, section 3','conversation')],baseline={'text':'No joined sample available at session start.','evidence':['E1']}),
'research':brief('Validación de un modelo de demanda','experiment',[
 c('c1','El diseño experimental está listo; aún no hay evidencia de mejora.','finding',activity='reviewed',verification='none',evidence=['E1']),
 c('c2','Se documentó la hipótesis de reducción del error y la estrategia de comparación temporal.','change',activity='reviewed',evidence=['E1']),
 c('c3','El diseño permite separar la evaluación de la fase de entrenamiento.','implication','inferred',evidence=['E1']),
 c('c4','No se ejecutó el experimento; no existen métricas observadas ni intervalos de confianza.','constraint',assertion='documented',evidence=['E2'],critical=True),
 c('c5','Confirmar el conjunto temporal de evaluación y ejecutar el benchmark.','action','proposed',activity='planned'),
 ],[e('E1','Registro sintético de investigación, sección 1'),e('E2','Registro sintético de investigación, sección 2')],language='es',audience='data_science'),
'decision':brief('Release readiness — analytics service','decision',[
 c('c1','Recommend deferring release until the security review is complete.','decision','proposed',evidence=['E1','E2']),
 c('c2','All 12 scripted unit tests passed; no staging or production verification.','finding',activity='tested',verification='synthetic_fixture',delivery='not_deployed',evidence=['E1']),
 c('c3','Security review is incomplete; release approval is not established.','constraint',evidence=['E2'],critical=True),
 c('c4','Alternative: limit use to a local demonstration with synthetic data.','alternative','proposed'),
 c('c5','Request a security review and document the release criteria.','action','proposed',activity='planned'),
 ],[e('E1','Synthetic release log, section 1','test_output'),e('E2','Synthetic release log, section 2','tracker')],audience='engineering')}
for name,b in examples.items(): (D/(name+'.json')).write_text(json.dumps(b,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
