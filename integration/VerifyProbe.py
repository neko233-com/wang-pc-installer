#!/usr/bin/env python3
"""Independent JSON and exact fingerprint verification from actual CLI output."""
import json,sys
lines=sys.stdin.read().splitlines()
assert len(lines)==3,lines
plan=json.loads(lines[0]);blocked=json.loads(lines[2]);assert lines[1]=='unsupported_verifier f0a04d0e905164ab0196d9d71e9609f0568db0be9a1291bccfda701220f82e0f'
assert plan['ok'] is True and plan['dryRun'] is True and plan['executionSupported'] is False and plan['receiptRevision']=='0' and plan['nextRevision']=='1'
assert plan['planSha256']=='2a9c82425c65e0bd0f578c0dbb918ea7007d06dc81f914e328b7b9063d4e67bf'
assert [a['action'] for a in plan['actions']]==['WriteNew','WriteNew'] and [a['rollbackAction'] for a in plan['actions']]==['RemoveNewIfExact','RemoveNewIfExact']
assert blocked['ok'] is False and blocked['executionSupported'] is False and blocked['conflictCount']==1 and blocked['nextRevision']=='0' and blocked['actions'][0]['action']=='Conflict'
print('installer pure JSON/provenance/ownership PASS')
