"""Pure CoSurface R0 proof ceilings over supplied evidence.  No machine I/O."""
from datetime import datetime, timezone

EVIDENCE = {
    'SCREEN_VISIBLE', 'OS_PROCESS_OBSERVED', 'HTTP_ENDPOINT_READBACK',
    'MODEL_SELF_REPORT', 'SOURCE_HASHED', 'RECEIVER_AUTHORED_EXACT_READPROOF',
    'INTEGRATION_ACCEPTED', 'HUMAN_USE_ACCEPTED',
}


def time_value(x):
    if not isinstance(x, str):
        return None
    try:
        v = datetime.fromisoformat(x.replace('Z', '+00:00'))
        return v.astimezone(timezone.utc) if v.tzinfo else None
    except (TypeError, ValueError, OverflowError):
        return None


def assess(item):
    """Return a truth ceiling, not an authorization to act or a live probe."""
    evidence = set(item.get('evidence', []))
    if not evidence <= EVIDENCE:
        raise ValueError('Unknown evidence class')
    result = {
        'scope': item.get('scope'),
        'state': 'UNKNOWN',
        'freshness': 'UNKNOWN',
        'quality': 'UNKNOWN',
        'public_body_allowed': item.get('privacy') == 'PUBLIC_SAFE',
        'human_accepted': False,
        'live_front_accepted': False,
        'nonclaims': ['SUPPLIED_EVIDENCE_NE_INDEPENDENT_OBSERVATION'],
    }
    if 'SCREEN_VISIBLE' in evidence:
        result['state'] = 'SCREEN_OBSERVED_ONLY'
    if 'OS_PROCESS_OBSERVED' in evidence:
        result['state'] = 'PROCESS_OBSERVED_ONLY'
    if 'HTTP_ENDPOINT_READBACK' in evidence:
        result['state'] = 'HTTP_READBACK_ONLY'
    if 'SOURCE_HASHED' in evidence:
        result['state'] = 'SOURCE_HASHED_ONLY'
    if ('RECEIVER_AUTHORED_EXACT_READPROOF' in evidence and
            item.get('receiver_id') and item.get('source_sha256') and
            item.get('ack_source_sha256') == item['source_sha256']):
        result['state'] = 'PICKED_UP_BY_NAMED_RECEIVER'
        if ('INTEGRATION_ACCEPTED' in evidence and
                item.get('accepted_front_id') == item.get('target_front_id') and
                item.get('accepted_front_id') and item.get('integrated_receipt_id')):
            result['state'] = 'LIVE_FRONT_ACCEPTED'
            result['live_front_accepted'] = True
            if 'HUMAN_USE_ACCEPTED' in evidence and item.get('human_use_receipt_id'):
                result['state'] = 'HUMAN_USE_ACCEPTED'
                result['human_accepted'] = True
    t = time_value(item.get('observed_at_utc'))
    now = time_value(item.get('evaluated_at_utc'))
    ttl = item.get('ttl_seconds')
    if t and now and isinstance(ttl, (int, float)) and not isinstance(ttl, bool) and ttl > 0:
        age = (now - t).total_seconds()
        result['freshness'] = ('FRESH' if 0 <= age <= ttl else
                               'STALE_OR_CLOCK_SKEW')
    if item.get('model_response_truncated') is True:
        result['quality'] = 'HOLD_TRUNCATED'
    elif item.get('output_quality_receipt'):
        result['quality'] = 'SCOPED_QUALITY_ASSESSED'
    if item.get('privacy') != 'PUBLIC_SAFE':
        result['nonclaims'].append('SCREENSHOT_CONTENT_NE_PUBLICATION_AUTHORITY')
    if 'MODEL_SELF_REPORT' in evidence and 'HTTP_ENDPOINT_READBACK' not in evidence:
        result['nonclaims'].append('MODEL_SELF_REPORT_NE_CAPABILITY_PROOF')
    if not result['live_front_accepted']:
        result['nonclaims'].append('VIEW_OR_RECEIVER_NE_LIVE_FRONT_ADOPTION')
    return result
