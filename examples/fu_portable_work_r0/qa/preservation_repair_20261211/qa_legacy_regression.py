#!/usr/bin/env python3
"""Independent Linux/Chromium source-pinned FU R0 QA. No network or private user data."""
from pathlib import Path
import hashlib, json, platform, re, sys, time
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
HTML = ROOT / 'examples' / 'fu_portable_work_r0' / 'index.html'
OUT = ROOT / 'FU_LEGACY_REGRESSION_R1.json'
EXPECTED_GIT = 'b7c41c132db55f2d045a63286fd6633ea13c2cbd'
raw = HTML.read_bytes()
git_blob = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\x00' + raw).hexdigest()
assert git_blob == EXPECTED_GIT, f'Unexpected source: {git_blob}'
checks = {}
failures = []
traffic = []

def check(label, result, detail=None):
    okay = bool(result)
    checks[label] = okay
    if not okay: failures.append({'check': label, 'detail': str(detail or '')[:300]})

def export(page, button='#export'):
    with page.expect_download(timeout=12000) as info:
        page.locator(button).click()
    return Path(info.value.path()).read_bytes()

def send_import(page, payload, name='portable.json'):
    page.locator('#feedback').evaluate('(e)=>e.textContent="IMPORT_PENDING"')
    page.locator('#import').set_input_files({'name':name,'mimeType':'application/json','buffer':payload})
    page.wait_for_function('document.querySelector("#feedback").textContent!=="IMPORT_PENDING"', timeout=5000)
    if page.locator('#replace-review').is_visible():
        page.locator('#replace-work').click()
    return page.locator('#feedback').inner_text()

with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True, executable_path='/usr/bin/chromium', args=['--no-sandbox','--disable-background-networking','--disable-extensions','--disable-component-update','--no-first-run'])
    try:
        a = browser.new_context(accept_downloads=True)
        pa = a.new_page()
        pa.on('request', lambda req: traffic.append({'context':'A','url':req.url}) if req.url.startswith(('http:','https:')) else None)
        pa.set_content(raw.decode('utf-8'), wait_until='load')
        check('A_file_loaded', pa.title().startswith('FU | Ficus Unbound'))
        check('A_no_login_required',pa.locator('input[type=password]').count()==0)
        name='  Research café 日本語  '
        goal='  preserve\n  original   spaces\n مرحبا 🧪  '
        context='\tNo human data, no API calls.  '
        source=' URL A\nURL B \t'
        next_deed='  Verify again.  '
        for key,value in {'name':name,'goal':goal,'context':context,'source':source,'next':next_deed}.items():
            pa.locator('#'+key).fill(value)
        pa.locator('#prepare').click()
        check('A_draft_visible', 'STATE: DRAFT' in pa.locator('#output').inner_text())
        check('A_no_receiver_ack', 'RECEIVER ACK: FALSE' in pa.locator('#output').inner_text())
        exported = export(pa)
        o = json.loads(exported)
        check('A_export_schema',o['schema']=='CoCivium.FU.PortableWork.R0')
        check('A_exact_authored_fields', all(o[k]==v for k,v in {'name':name,'goal':goal,'context':context,'source':source,'next_deed':next_deed}.items()))
        check('A_zero_execution_authority',o['authority']=='NONE' and o['consent'] is False and o['receiver_ack'] is False and o['execution']=='NOT_EXECUTED')
        check('A_local_workid',o['work_id'].startswith('fu-local-'))
        pa.locator('#forget').click()
        check('A_clear_view',pa.locator('#name').input_value()=='' and 'Your portable draft' in pa.locator('#output').inner_text())
        check('A_original_button_disabled_after_clear',pa.locator('#original').is_disabled())

        b = browser.new_context(accept_downloads=True)
        pb = b.new_page()
        pb.on('request', lambda req: traffic.append({'context':'B','url':req.url}) if req.url.startswith(('http:','https:')) else None)
        pb.set_content(raw.decode('utf-8'), wait_until='load')
        accepted = send_import(pb,exported)
        check('B_import_succeeded', 'draft imported locally' in accepted,accepted)
        check('B_workid_retained',o['work_id'] in pb.locator('#output').inner_text())
        check('B_exact_authored_fields',all(pb.locator('#'+ ('next' if k=='next_deed' else k)).input_value()==v for k,v in {'name':name,'goal':goal,'context':context,'source':source,'next_deed':next_deed}.items()))
        check('B_original_export_enabled',pb.locator('#original').is_enabled())
        check('B_original_import_bytes', export(pb,'#original') == exported)
        check('B_no_ack_after_import','RECEIVER ACK: FALSE' in pb.locator('#output').inner_text())

        forged_cases = {
            'receiver_ack': {**o,'receiver_ack':True},
            'consent': {**o,'consent':True},
            'authority': {**o,'authority':'EXECUTE'},
            'execution': {**o,'execution':'EXECUTED'},
            'extra_field': {**o,'unknown':'allowed?'},
            'prototype_property': {**o,'__proto__':{'isAdmin':True}},
            'wrong_schema': {**o,'schema':'FU.Alternative'},
            'invalid_workid': {**o,'work_id':'co-work-forged'},
            'bad_timestamp': {**o,'updated_utc':'1999-01-01T00:00:00.000Z'},
            'nested_field': {**o,'goal':{'do':'run'}},
            'blank_name': {**o,'name':'\u00a0\u00a0'},
            'lone_surrogate': {**o,'goal':'\ud800'},
        }
        original_projection = pb.locator('#output').inner_text()
        for key,mutant in forged_cases.items():
            payload = json.dumps(mutant,ensure_ascii=True).encode('utf-8')
            msg = send_import(pb,payload)
            check('B_reject_'+key,msg.startswith('Import rejected'),msg)
            check('B_not_clobbered_after_'+key,pb.locator('#output').inner_text()==original_projection)
        duplicate = exported.decode('utf-8').rstrip()[:-1] + ',"receiver_ack":true}' 
        check('B_reject_duplicate_property',send_import(pb,duplicate.encode()).startswith('Import rejected'))
        check('B_reject_invalid_json',send_import(pb,b'{this is bad JSON').startswith('Import rejected'))
        check('B_reject_oversize_input',send_import(pb,b' ' * 16010).startswith('Import rejected'))
        check('B_reject_invalid_utf8',send_import(pb,b'\xff\xfe').startswith('Import rejected'))

        markup='<img src=x onerror=alert(1)>'
        attack={**o,'name':markup}
        check('B_markup_imports_as_literal', 'draft imported locally' in send_import(pb,json.dumps(attack).encode()))
        check('B_markup_inert',markup in pb.locator('#output').inner_text() and pb.locator('#output img').count()==0)
        # Restore the original to test unchanged-byte export and edit flow.
        check('B_restore_original', 'draft imported locally' in send_import(pb,exported))
        check('B_unedited_original_export_byte_exact',export(pb)==exported)
        pb.locator('#goal').fill(goal+'\n  revised')
        revised=export(pb)
        rev=json.loads(revised)
        check('B_edited_export_preserves_workid',rev['work_id']==o['work_id'])
        check('B_edited_export_preserves_original_created_time',rev['created_utc']==o['created_utc'])
        check('B_edited_export_preserves_new_text',rev['goal']==goal+'\n  revised')
        check('B_original_unchanged_after_edit',export(pb,'#original')==exported)
        check('B_edited_export_no_authority_escalation',rev['authority']=='NONE' and rev['receiver_ack'] is False)
        check('B_no_remote_requests',len(traffic)==0,traffic)
        check('B_no_external_scripts',pb.locator('script[src]').count()==0)
        browser_version=browser.version
        a.close();b.close()
    finally:
        browser.close()

receipt={
 'schema':'CoCivium.CoFU.CrossEnvironmentChromiumQA.R1',
 'current_source_git_blob_sha1':git_blob,
 'source_bytes':len(raw),
 'source':'CoCivium/CoCivium@candidate/fu-ficus-unbound-portable-handoff-r0-20261210:examples/fu_portable_work_r0/index.html',
 'execution_environment':'OpenAI separate Linux container, not X2 or a user-controlled second physical device',
 'browser':f'Chromium {browser_version}',
 'platform':platform.platform(),
 'mode':'IN_MEMORY_EXACT_SOURCE_TWO_FRESH_BROWSER_CONTEXTS_NO_NETWORK_REQUEST_OBSERVED__FILE_NAVIGATION_BLOCKED_BY_ADMIN_POLICY',
 'checks':checks,
 'passed':sum(checks.values()),'total':len(checks),
 'result':'PASS_SCOPED_SEPARATE_ENVIRONMENT_BROWSER_QA' if all(checks.values()) else 'HOLD_FAILURE',
 'failures':failures,
 'nonclaims':['FILE_URL_BLOCKED_BY_ADMIN_POLICY__HTML_LOADED_VIA_SET_CONTENT','SEPARATE_ENVIRONMENT_NE_VERIFIED_INDEPENDENT_PHYSICAL_FAILURE_DOMAIN','HEADLESS_NE_HUMAN_UX_ACCEPTANCE','BROWSER_IMPORT_NE_RECEIVER_WORKID_PICKUP','LOCAL_CLEAR_NE_GLOBAL_ERASURE','SOURCE_READPROOF_NE_MERGED_PUBLIC_RELEASE','NETWORK_REQUEST_OBSERVATION_NE_FULL_PACKET_CAPTURE']
}
OUT.write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:receipt[k] for k in ['result','passed','total','failures','current_source_git_blob_sha1','execution_environment','browser']},ensure_ascii=False))
if failures: sys.exit(2)
