from collections import defaultdict
from datetime import date, timedelta
import random

def generate(n=1000, seed=42):
    r=random.Random(seed); orders=[]; settlements=[]; truth=[]
    for i in range(n):
        oid=f'ORD-{i+1:06}'; gross=r.randint(500,15000)*100; channel=r.choice(['Amazon','Flipkart','Shopify','Direct']); rate={'Amazon':1500,'Flipkart':1200,'Shopify':300,'Direct':200}[channel]; fee=gross*rate//10000; refund=gross//2 if r.random()<.08 else 0; expected=gross-fee-refund
        orders.append(dict(order_id=oid,channel=channel,gross=gross,fee=fee,refund=refund,expected=expected,due_date='2026-11-30'))
        fault=r.choices(['none','missing','excess_fee','duplicate_refund'],[90,4,4,2])[0]
        if fault=='duplicate_refund' and not refund: fault='none'
        if fault!='none': truth.append((oid,fault))
        if fault=='missing': continue
        extra= gross//50 if fault=='excess_fee' else 0; duplicate=refund if fault=='duplicate_refund' else 0
        settlements.append(dict(order_id=oid,settlement_id=f'SET-{i+1:06}',fee=fee+extra,refund=refund+duplicate,received=expected-extra-duplicate))
    return orders,settlements,truth

def reconcile(orders,settlements,as_of='2026-12-09'):
    grouped=defaultdict(list)
    for s in settlements: grouped[s['order_id']].append(s)
    cases=[]
    for o in orders:
        rows=grouped[o['order_id']]; actual=sum(s['received'] for s in rows); gap=o['expected']-actual
        if not rows: kind='missing' if o['due_date']<as_of else 'pending'
        elif len(rows)>1: kind='multiple_settlements_review'
        elif rows[0]['fee']>o['fee']: kind='excess_fee'
        elif rows[0]['refund']>o['refund']: kind='duplicate_refund'
        elif gap: kind='amount_mismatch'
        else: continue
        cases.append(dict(order_id=o['order_id'],channel=o['channel'],kind=kind,expected=o['expected'],received=actual,gap=gap,evidence=[s['settlement_id'] for s in rows]))
    return cases
