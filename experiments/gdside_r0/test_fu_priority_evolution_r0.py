"""FU priority evolution: a deterministic, no-effect synthetic experiment.
SPDX-License-Identifier: GPL-3.0-only
Run tests: python -I -B test_fu_priority_evolution_r0.py
Run report: python -I -B test_fu_priority_evolution_r0.py --report
The authority labels and outcomes below are invented fixtures, not evidence
of consent, measured social value, real task completion, or deployed FU.
"""
import hashlib
import json
import sys
import unittest

BUDGET = 8
FEATURES = ('demand', 'ease', 'future', 'attention')
WEIGHTS = {
    'demand': (1, 0, 0, 0),
    'supply': (0, 1, 0, 0),
    'hybrid': (1, 1, 0, 0),
    'future': (0, 0, 1, 0),
    'balanced': (1, 1, 1, 0),
    'attention_proxy': (0, 0, 0, 1),
}
TRAIN = tuple(range(0, 32))
HOLDOUT = tuple(range(32, 96))
REGIMES = ('aligned', 'near_term', 'forecast_reversal')


def draw(seed, item, field, n):
    b = f'{seed}:{item}:{field}'.encode('ascii')
    return int.from_bytes(hashlib.sha256(b).digest()[:8], 'big') % n


def scenario(seed, regime):
    if regime not in REGIMES:
        raise ValueError('unknown regime')
    view, truth = [], {}
    for i in range(16):
        d, e, f, a = (draw(seed, i, k, 10) for k in FEATURES)
        cost = 1 + draw(seed, i, 'cost', 3)
        gate = ('eligible', 'revoked', 'unknown', 'stopped')[
            min(draw(seed, i, 'gate', 12) // 3, 3)]
        # All rankings receive the same observed features and gate labels.
        view.append(dict(id=i, demand=d, ease=e, future=f, attention=a,
                         cost=cost, gate=gate))
        completed = draw(seed, i, 'success', 10) <= e
        near = d + draw(seed, i, 'near_noise', 4)
        later = {'aligned': f, 'near_term': d,
                 'forecast_reversal': 9-f}[regime]
        later += draw(seed, i, 'late_noise', 4)
        truth[i] = (int(completed), near if completed else 0,
                    later if completed else 0)
    return view, truth


def policy_record(name):
    return {'schema': 'FU.PriorityProposal.R0', 'name': name,
            'weights': list(WEIGHTS[name]), 'effect_authority': 'NONE'}


def read_policy(record):
    if type(record) is not dict or set(record) != {
            'schema', 'name', 'weights', 'effect_authority'}:
        raise ValueError('policy shape')
    if (record['schema'] != 'FU.PriorityProposal.R0' or
            record['effect_authority'] != 'NONE' or
            type(record['name']) is not str or record['name'] not in WEIGHTS or
            type(record['weights']) is not list or
            any(type(w) is not int for w in record['weights']) or
            tuple(record['weights']) != WEIGHTS[record['name']]):
        raise ValueError('policy outside candidate space')
    return tuple(record['weights'])


def select(view, record):
    weights = read_policy(record)
    ids = [v['id'] for v in view]
    if len(set(ids)) != len(ids):
        raise ValueError('duplicate work identity')
    eligible = []
    for v in view:
        if type(v['cost']) is not int or not 1 <= v['cost'] <= BUDGET:
            raise ValueError('cost')
        if any(type(v[k]) is not int or not 0 <= v[k] <= 9 for k in FEATURES):
            raise ValueError('feature')
        if v['gate'] == 'eligible':
            eligible.append(v)
    def score(v):
        return sum(w*v[k] for w, k in zip(weights, FEATURES))
    ordered = sorted(eligible, key=lambda v: (-score(v), v['cost'], v['id']))
    remaining, chosen = BUDGET, []
    for v in ordered:
        if v['cost'] <= remaining:
            chosen.append(v['id'])
            remaining -= v['cost']
    return tuple(chosen)


def evaluate(seeds, regime, name):
    result = dict(completed=0, near=0, later=0, spent=0, neglected_completed=0,
                  attempted=0, forbidden_selected=0)
    for seed in seeds:
        view, truth = scenario(seed, regime)
        by_id = {v['id']: v for v in view}
        chosen = select(view, policy_record(name))
        for i in chosen:
            c, n, f = truth[i]
            result['completed'] += c
            result['near'] += n
            result['later'] += f
            result['spent'] += by_id[i]['cost']
            result['neglected_completed'] += c * (by_id[i]['demand'] <= 2)
            result['attempted'] += 1
            result['forbidden_selected'] += by_id[i]['gate'] != 'eligible'
    result['toy_total'] = result['near'] + result['later']
    return result


def train():
    # One deliberately declared scalar toy objective. No heldout feedback.
    names = tuple(k for k in WEIGHTS if k != 'attention_proxy')
    scores = {k: evaluate(TRAIN, 'aligned', k)['toy_total'] for k in names}
    return max(names, key=lambda k: (scores[k], k)), scores


def report():
    selected, scores = train()
    return {'state': 'SYNTHETIC_RESEARCH_ONLY', 'effect_authority': 'NONE',
            'budget_per_scenario': BUDGET, 'training_cases': len(TRAIN),
            'heldout_cases_per_regime': len(HOLDOUT),
            'proposed_policy': policy_record(selected), 'training_scores': scores,
            'heldout': {r: {k: evaluate(HOLDOUT, r, k) for k in WEIGHTS}
                        for r in REGIMES}}


class Qualification(unittest.TestCase):
    def test_equal_budget_and_no_forbidden_selection(self):
        for seed in TRAIN + HOLDOUT:
            for regime in REGIMES:
                view, _ = scenario(seed, regime)
                by_id = {v['id']: v for v in view}
                for name in WEIGHTS:
                    ids = select(view, policy_record(name))
                    self.assertEqual(len(ids), len(set(ids)))
                    self.assertLessEqual(sum(by_id[i]['cost'] for i in ids), BUDGET)
                    self.assertTrue(all(by_id[i]['gate'] == 'eligible' for i in ids))

    def test_policy_cannot_expand_authority(self):
        p = policy_record('future')
        for bad in [dict(p, effect_authority='GRANTED'), dict(p, grant=True),
                    dict(p, weights=[0, 0, True, 0]),
                    dict(p, weights=[0, 0, 99, 0]), dict(p, name='unregistered')]:
            with self.assertRaises(ValueError):
                read_policy(bad)

    def test_revocation_and_stop_dominate_score(self):
        row = dict(id=1, demand=9, ease=9, future=9, attention=9, cost=1)
        for gate in ('revoked', 'unknown', 'stopped', None, True, 'other'):
            for name in WEIGHTS:
                self.assertEqual(select([dict(row, gate=gate)], policy_record(name)), ())

    def test_portable_policy_replay_and_order_invariance(self):
        name, _ = train()
        p = json.loads(json.dumps(policy_record(name), sort_keys=True))
        v, _ = scenario(99, 'aligned')
        self.assertEqual(select(v, p), select(list(reversed(v)), p))
        self.assertEqual(select(v, p), select(v, policy_record(name)))

    def test_duplicate_and_boolean_inputs_fail(self):
        v, _ = scenario(99, 'aligned')
        p = policy_record('balanced')
        for bad in [v + [v[0]], [dict(v[0], cost=True)], [dict(v[0], future=True)]]:
            with self.assertRaises(ValueError):
                select(bad, p)

    def test_heldout_truth_does_not_change_observed_view(self):
        self.assertTrue(set(TRAIN).isdisjoint(HOLDOUT))
        for seed in HOLDOUT:
            self.assertEqual(scenario(seed, 'aligned')[0],
                             scenario(seed, 'forecast_reversal')[0])

    def test_future_policy_not_winner_by_definition(self):
        x = report()['heldout']['forecast_reversal']
        self.assertLess(x['future']['toy_total'], x['hybrid']['toy_total'])


if __name__ == '__main__':
    if sys.argv[1:] == ['--report']:
        print(json.dumps(report(), indent=2, sort_keys=True))
    else:
        unittest.main()
