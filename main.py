#!/usr/bin/env python3
"""Solana Staking Rewards Tracker."""
import requests, json, sys

RPC = 'https://api.mainnet-beta.solana.com'

def get_stake_accounts(wallet):
    payload = {"jsonrpc":"2.0","id":1,"method":"getStakeActivation","params":[wallet]}
    r = requests.post(RPC, json=payload, timeout=10)
    return r.json().get('result', {})

def get_vote_accounts():
    payload = {"jsonrpc":"2.0","id":1,"method":"getVoteAccounts"}
    r = requests.post(RPC, json=payload, timeout=10)
    data = r.json().get('result', {})
    active = data.get('current', [])
    print(f"Active validators: {len(active)}")
    for v in active[:5]:
        print(f"  {v.get('votePubkey','?')[:20]}... | Stake: {int(v.get('activatedStake',0))/1e9:.0f} SOL")
    return data

if __name__ == '__main__':
    get_vote_accounts()
