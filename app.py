from fastapi import FastAPI
from engine import generate,reconcile
app=FastAPI(title='LedgerLens')
orders,settlements,truth=generate()
cases=reconcile(orders,settlements)
@app.get('/summary')
def summary():
    return {'currency':'INR','unit':'paise','orders':len(orders),'expected':sum(o['expected'] for o in orders),'received':sum(s['received'] for s in settlements),'net_gap':sum(c['gap'] for c in cases),'cases':len(cases)}
@app.get('/cases')
def list_cases(): return cases
@app.get('/cases/{order_id}')
def investigate(order_id:str):
    from fastapi import HTTPException
    o=next((o for o in orders if o['order_id']==order_id),None)
    if not o: raise HTTPException(404,'Order not found')
    return {'order':o,'settlements':[s for s in settlements if s['order_id']==order_id],'findings':[c for c in cases if c['order_id']==order_id]}
