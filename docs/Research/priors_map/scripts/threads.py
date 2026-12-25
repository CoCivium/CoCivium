import re,os,glob,json,sys
H='/home/claude'
TH={
'T01 CoTheoryAll and H-ladder falsifiability':r'cotheoryall|\bH-?[0-4]\b|falsif|proven wrong|nonclaim',
'T02 CoPriMath relational mathematics':r'coprimath|glyphrail|comiddle|relational math|rarely.{0,20}equal',
'T03 CoPlanck, inference field, resolution':r'coplanck|cores\+|inference ?field|resolution issue',
'T04 CoTime, pulse field, temporal mismatch':r'cotime|pulsefield|alien clock|temporal mismatch|glukey',
'T05 Golden Braid and CoTrinity':r'golden ?braid|cotrinity|three strands',
'T06 CME (Co-Mediated Existence)':r'\bCME\b|co-mediated|communal mindshare',
'T07 CoScendence and termination shock':r'coscend|termination shock|supernormal',
'T08 CoLaws and AI CoSanity Laws':r'colaw|cosanity|cosane|law of confluence',
'T09 IA, FU and relational intelligence':r'intelligent alien|\bIAs?\b|\bFU\b|ficus|relational intelligence|synthkind',
'T10 Consent, stewardship, no crowns, CoContract0':r'consent|no crowns?|costeward|cocontract|cognocarta',
'T11 CoEvo and fitness':r'coevo|cofitness|evolv',
'T12 Substrate and surface':r'substrate|cosurface|superframe|cobloom',
'T13 CoTurtles and Rels (loops, inversion)':r'coturtle|turtles|inversion|\brels\b',
'T14 CoGoodBad, CoDenial, Keeping Door, mercy':r'cogoodbad|codenial|keeping door|mercy rule|goodbad',
'T15 CoLex and CoTerm forging':r'colex|coterm|wordforge|plain twin',
'T16 Civ1-Civ3 transitions and collapsing norms':r'\bciv ?[123]\b|civ1|civ2|civ3|collaps\w* norm|all norms die',
'T17 Collective intelligence, GroupBuild, CoTeaming':r'collective intelligence|groupbuild|coteaming|coaura|entment|c factor',
'T18 Myth, mascots, CoCivia, CoMythOps':r'comythops|mascot|cocivia|\bmyth',
'T19 Verse, CoPoesophy, CoGame, art in science':r'coverse|copoesophy|cogame|art phase|art in science|poem',
'T20 Evidence, receipts, open review, claims register':r'receipt|claim.challenge|evidence register|open review|coquality',
'T21 CoPsych, motivation, CoHP, wellbeing metrics':r'copsych|motivation metric|cooomph|covista|\bcohp\b',
'T22 Supersentience failure modes, quarantine, safety':r'supersentien|soft.quarantine|failure mode|capability is not authority',
'T23 Education, CoAcademy, CoAthene, kids':r'coacadem|coathene|curricul|kids? 9|learner',
'T24 Economics, CoPay, pay-forward, work and freedom':r'copay|pay.?forward|unemploy|costonk|unit economics',
'T25 Anthropomorphism and metaphor critique':r'anthropomorph|bad analog|metaphor',
'T26 Extended and federated minds, CoOrb, local-global':r'extended mind|federat|coorb|local.global|extended cognition',
}
def corpus(paths):
    t=''
    for p in paths:
        try: t+=open(p,errors='ignore').read()+'\n'
        except: pass
    return t
R=H+'/priors_map/repos/'
BOOKS={
'CTA':glob.glob(H+'/books/repos/CoTheoryAll/manuscript/*.md'),
'OCN':glob.glob(R+'CollapsingNorms/manuscript/*.md'),
'AA':glob.glob(R+'AliensAwake/manuscript/*.md'),
'SL1':glob.glob(R+'SynthLetters/manuscript/*.md'),
'SL2':glob.glob(H+'/books/repos/SynthLetters2/manuscript/*.md'),
'RTT':glob.glob(H+'/books/repos/ReThinkThinking/manuscript/*.md'),
'TWQ':glob.glob(R+'TheWrongQuestion/manuscript/*.md'),
'CC':glob.glob(R+'CognocartaConsenti/manuscript/*.md'),
'GS':glob.glob(R+'Godspawn/manuscript/*.md')+glob.glob(R+'Godspawn/successors/PART_*.md'),
'TYN':[p for p in glob.glob(R+'CoPip/**/*.md',recursive=True) if '/translations/' not in p and '/review/' not in p],
}
D=H+'/cocivium/cocivium/'
PRI={
'staged priors+coterms':glob.glob('/mnt/user-data/uploads/CoPatches/priors/*')+glob.glob('/mnt/user-data/uploads/CoPatches/coterms/*'),
'CoSeeds w36':glob.glob('/mnt/user-data/outputs/w36/*.md'),
'repo docs/':[p for p in glob.glob(D+'docs/**/*',recursive=True) if os.path.isfile(p) and p.endswith(('.md','.json','.txt','.csv','.html')) and '/coterms/' not in p],
'repo ai/,plans/,fu/':[p for p in glob.glob(D+'ai/**/*',recursive=True)+glob.glob(D+'plans/**/*',recursive=True)+glob.glob(D+'fu/**/*',recursive=True) if os.path.isfile(p) and p.endswith(('.md','.txt'))],
'RickPublic':glob.glob(R+'RickPublic/**/*.md',recursive=True),
'IntelligentAliens':glob.glob(R+'IntelligentAliens/**/*.md',recursive=True),
'GluKeyCivH0':glob.glob(R+'GluKeyCivH0/*.md'),
'CoAcademy+CoAura+EntMent+InSeed':[p for r in ['CoAcademy','CoAura','EntMent','InSeed'] for p in glob.glob(R+r+'/**/*.md',recursive=True)],
}
out={'books':{},'priors':{},'sizes':{}}
for k,ps in list(BOOKS.items())+list(PRI.items()):
    t=corpus(ps); out['sizes'][k]=[len(ps),len(t)]
    tgt=out['books'] if k in BOOKS else out['priors']
    tgt[k]={th:len(re.findall(rx,t,re.I)) for th,rx in TH.items()}
json.dump(out,open(H+'/priors_map/work/threads.json','w'),indent=1)
print(out['sizes'])
print('thread'.ljust(52),' '.join(k[:5].rjust(5) for k in BOOKS),'|',' '.join(k[:6].rjust(6) for k in PRI))
for th in TH:
    print(th[:52].ljust(52),' '.join(str(out['books'][k][th]).rjust(5) for k in BOOKS),'|',' '.join(str(out['priors'][k][th]).rjust(6) for k in PRI))
