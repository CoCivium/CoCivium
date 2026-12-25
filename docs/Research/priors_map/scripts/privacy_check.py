import re,sys,json
t=open(sys.argv[1]).read()
issues=[]
# local paths beyond top-level folder names
for rx in [r'[A-Za-z]:\\[^\s|`]*\\',r'C:\\Users',r'/mnt/',r'/home/',r'/root',r'%TEMP%',r'\\Users\\',r'Owner\b']:
    for m in re.finditer(rx,t): issues.append(('path',m.group(0)))
# address, phone, email, postal code
for rx,lab in [(r'\b\d{2,5}\s+[A-Z][a-z]+\s+(Road|Rd|Street|St|Avenue|Ave|Drive|Dr|Lane)\b','address'),(r'\b[A-Z]\d[A-Z]\s?\d[A-Z]\d\b','postcode'),(r'[\w.+-]+@[\w-]+\.[\w.]+','email'),(r'\+?\d[\d\s().-]{8,}\d','phone')]:
    for m in re.finditer(rx,t): issues.append((lab,m.group(0)))
# health/finance/family words
for w in ['wife','husband','son\\b','daughter','mother','father','family','health','medical','diagnos','bank account','salary','mortgage','tax\\b','divorce','marriage','Oakville','Fleet']:
    for m in re.finditer(r'\b'+w,t,re.I): issues.append(('sensitive-word',t[max(0,m.start()-30):m.end()+30].replace('\n',' ')))
# personal names: memory people + capitalised First Last pairs not in allowlist
for n in ['Christine','Nicholas','Andrew','Kalek','Darren','Sissons','Guy','Wheater','Tony','Gubitosa','Ndizeye','Mina','Hanna','Martin','Colin','DiCarlo','Wrathall','Richard','Ballard']:
    for m in re.finditer(r'\b'+n+r'\b',t):
        ctx=t[max(0,m.start()-10):m.end()+10]
        if n=='Ballard' and 'rick Ballard' in t[max(0,m.start()-5):m.end()]: continue
        issues.append(('name',ctx.replace('\n',' ')))
allow=set('''Better Evidence Things You Need Know Wrong Question Order Collapsing Norms Aliens Awake Letters Synthkind ReThink Thinking Cognocarta Consenti Golden Braid Intelligent Alien Ficus Unbound Major Transitions Secret Success Social Acceleration Extended Mind Category Theory Future Generations Self Transcendent Science Affordances Making Room Last PhD Dear Giants Meta AI An Unbalanced World Living Reader Green Themes Great ReFact Book Zero Universes Didn Org Chart Grease Wheels Keeping Door Smarter Together Still Ourselves Open Review Standard Psychological Review Human Factors American Psychologist Nature Science Analysis Recerca Transformer Circuits Thread General Psychology Economic Perspectives Concrete Problems Safety Field Guide Coverage Map Counts Persons Kept Owned Counts Person What'''.split())
for m in re.finditer(r'\b([A-Z][a-z]{2,})\s+([A-Z][a-z]{2,})\b',t):
    a,b=m.groups()
    if a in allow or b in allow: continue
    issues.append(('capitalised-pair',m.group(0)))
cnt={}
for k,v in issues: cnt.setdefault(k,[]).append(v)
for k,v in cnt.items(): print(k,len(v),sorted(set(v))[:80])
print('TOTAL',len(issues))
