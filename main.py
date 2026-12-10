"""Verify quoted citations against exact Unicode character offsets in fictional source documents and report missing sources or mismatches."""
import argparse
import json
from pathlib import Path
from collections import Counter, defaultdict, deque
from decimal import Decimal
from datetime import datetime, timezone
import re


def require(ok, message):
    if not ok:
        raise ValueError(message)


def obj(value, keys):
    require(isinstance(value, dict) and set(value) == set(keys.split()), 'invalid fields')
    return value


def arr(value, limit=10000):
    require(isinstance(value, list) and len(value) <= limit, 'invalid list')
    return value


def integer(value, low=0, high=10**12):
    require(type(value) is int and low <= value <= high, 'invalid integer')
    return value


def label(value):
    require(isinstance(value, str) and 0 < len(value) <= 128 and bool(value.strip()), 'invalid label')
    return value


def stamp(value):
    require(isinstance(value, str) and len(value) <= 64, 'invalid timestamp')
    d = datetime.fromisoformat(value.replace('Z', '+00:00'))
    require(d.tzinfo is not None and d.utcoffset() is not None, 'timezone required')
    return d.astimezone(timezone.utc)

def analyze(p):
    obj(p,'documents citations'); docs=p['documents']; require(isinstance(docs,dict) and len(docs)<=1000,'invalid documents')
    for k,v in docs.items(): label(k); require(isinstance(v,str) and len(v)<=1000000,'invalid document')
    seen=set(); findings=[]; valid=0
    for c in arr(p['citations']):
        obj(c,'id source start end quote'); i,s=label(c['id']),label(c['source']); require(i not in seen,'duplicate citation'); seen.add(i)
        a,b=integer(c['start']),integer(c['end']); q=c['quote']; require(isinstance(q,str) and bool(q) and a<b,'invalid span')
        reason=None
        if s not in docs: reason='missing_source'
        elif b>len(docs[s]): reason='out_of_bounds'
        elif docs[s][a:b]!=q: reason='quote_mismatch'
        if reason: findings.append({'id':i,'reason':reason})
        else: valid+=1
    return {'valid':valid,'invalid':len(findings),'findings':findings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        require(args.input.is_file(), 'regular file required')
        with args.input.open('rb') as f:
            data = f.read(2_000_001)
        require(len(data) <= 2_000_000, 'input too large')
        print(json.dumps(analyze(json.loads(data)), indent=2, allow_nan=False))
    except (ValueError, TypeError, OSError, OverflowError, RecursionError):
        parser.exit(2, 'Invalid input\n')


if __name__ == '__main__':
    main()
