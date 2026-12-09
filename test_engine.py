from engine import generate,reconcile

def test_detection():
    o,s,t=generate(); c=reconcile(o,s)
    assert {(x['order_id'],x['kind']) for x in c}==set(t)
    assert sum(x['gap'] for x in c)==sum(x['expected'] for x in o)-sum(x['received'] for x in s)

def test_pending():
    o,s,t=generate(100); c=reconcile(o,[],as_of='2026-11-01'); assert all(x['kind']=='pending' for x in c)
