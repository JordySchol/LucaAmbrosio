"""Rebuild the public bibliography and citation snapshot. No external dependencies."""
import json,urllib.request as u,urllib.parse as p,os,re,time,html,statistics,datetime
from pathlib import Path
from collections import Counter,defaultdict
from concurrent.futures import ThreadPoolExecutor
today=datetime.datetime.now(datetime.timezone.utc).date().isoformat()
def get(cache,url):
 key=os.getenv('OPENALEX_API_KEY')
 if key and url.startswith('https://api.openalex.org/'):url+='&api_key='+p.quote(key)
 for i in range(4):
  try:
   with u.urlopen(u.Request(url,headers={'Accept':'application/json'}),timeout=80) as f:return json.load(f)
  except Exception:time.sleep(3*(i+1))
 raise RuntimeError('Could not refresh '+cache)
def query(k,fil,fields,size=200):
 def page(i):return get(k if i==1 and size==200 else k+str(i),'https://api.openalex.org/works?filter='+p.quote(fil,safe=':,/|')+'&per_page='+str(size)+'&page='+str(i)+'&select='+fields)
 first=page(1);n=first['meta']['count']
 with ThreadPoolExecutor(3) as t:out=first['results']+[x for pg in t.map(page,range(2,(n+size-1)//size+1)) for x in pg['results']]
 if len(out)!=n:raise ValueError('Incomplete '+k)
 return out
oid='0000-0003-2424-1274'
groups=get('orc','https://pub.orcid.org/v3.0/'+oid+'/works')['group']
fields='id,doi,title,referenced_works,cited_by_count,authorships,locations,ids,publication_year'
luca=query('oa','author.orcid:'+oid,fields)
jordy=query('joa','author.orcid:0000-0001-5489-2591','id,doi,title,authorships,referenced_works,publication_date')
def doi(x):return (x.get('doi') or '').lower()
def norm(x):return re.sub(r'[^a-z0-9]','',x.lower())
def esc(s):return html.escape(str(s),quote=True)
def title(x):return x.get('title') or 'Untitled work'
papers=Path('publications.html').read_text()
pattern=r'<article class="paper".*?</article>'
articles=re.findall(pattern,papers)
def identity(a):return html.unescape(re.search('data-id="([^"]+)',a)[1]).lower()
def yr(a):return int(re.search('data-y="(....)',a)[1])
bydoi={doi(x):x for x in luca if doi(x)}
names={norm(html.unescape(re.search(r'<h2><a [^>]+>(.*?)</a>',a)[1])) for a in articles}
urls=set(map(identity,articles))
for group in groups:
 w=group['work-summary'][0];t=' '.join(w['title']['title']['value'].split())
 ids={v['external-id-type']:v['external-id-value'] for v in group['external-ids']['external-id'] if v.get('external-id-relationship')=='self'}
 d=ids.get('doi','').lower().removeprefix('https://doi.org/');pm=ids.get('pmid','')
 if not re.fullmatch(r'10\.\d{4,9}/\S+',d):d=''
 if not pm.isdigit():pm=''
 url='https://doi.org/'+d if d else 'https://pubmed.ncbi.nlm.nih.gov/'+pm+'/' if pm else 'https://orcid.org/'+oid+'#work-'+str(w['put-code'])
 if norm(t)=='injuriesoftheperipheralnervoussystemtraumatologicandorthopaediccareofthespine':continue
 if url in urls or norm(t) in names or (pm and '/'+pm+'/' in papers):continue
 y=((w.get('publication-date') or {}).get('year') or {}).get('value','')
 if not re.fullmatch(r'\d{4}',y):continue
 j=(w.get('journal-title') or {}).get('value','')
 cat=next((i for i,rx in enumerate(['regenerat|vesicle|stromal|nucleus pulposus|disc degeneration','fusion|discectomy|decompression|surg','imaging|robot|artificial intelligence','pain|patient|outcome']) if re.search(rx,t,re.I)),4)
 label=['Disc biology & regeneration','Spine surgery','Imaging, AI & technology','Pain & patient outcomes','Other research'][cat]
 authors=', '.join(esc(a['author'].get('display_name') or '') for a in bydoi.get(url,{}).get('authorships',[])).replace('Luca Ambrosio','<b>Luca Ambrosio</b>')
 attr='data-doi="'+esc(d)+'"' if d else 'data-pmid="'+pm+'"'
 badges=f'<div class="badges"><div class="altmetric-embed" data-badge-type="donut" {attr}></div><span class="__dimensions_badge_embed__" data-style="small_circle" {attr}></span></div>' if d or pm else ''
 link='DOI' if d else 'PubMed' if pm else 'ORCID'
 j=j.split(' : ')[0]
 pdf=next((l['pdf_url'] for l in bydoi.get(url,{}).get('locations',[]) if (l.get('pdf_url') or '').startswith('https://')), '')
 if w.get('type')=='book-chapter':label+=' / Book chapter'
 urlsafe=esc(url)
 articles.insert(0,f'<article class="paper" data-c="{cat}" data-y="{y}" data-id="{urlsafe}" data-pdf="{esc(pdf)}"><div class="year">{y}</div><div><small>{label}</small><h2><a href="{urlsafe}">{esc(t)}</a></h2><p>{authors}</p><p class="journal">{esc(j)}</p></div><div class="links"><a href="{urlsafe}">{link} ↗</a>{badges}</div></article>')
 urls.add(url);names.add(norm(t))
works={x['id']:x for x in luca if doi(x) in urls}
missing=sorted(x[16:] for x in urls if x.startswith('https://doi.org/') and x not in bydoi)
if missing:
 for x in query('extra','doi:'+'|'.join(missing),fields):
  if doi(x) in urls:works[x['id']]=x
# Reconcile non-DOI bibliography entries against the author's OpenAlex profile.
def article_title(a):
 return html.unescape(re.search(r'<h2><a [^>]+>(.*?)</a>',a)[1])
matched_ids=set()
unmatched=[]
for a in articles:
 url=identity(a)
 candidates=[w for w in works.values() if doi(w)==url]
 if not candidates:
  pm=re.search(r'pubmed\\.ncbi\\.nlm\\.nih\\.gov/(\\d+)',url)
  candidates=[w for w in luca if pm and str((w.get('ids') or {}).get('pmid','')).rstrip('/').split('/')[-1]==pm[1]]
 if not candidates:
  candidates=[w for w in luca if norm(title(w))==norm(article_title(a)) and abs((w.get('publication_year') or yr(a))-yr(a))<=1]
 if len(candidates)==1:
  w=candidates[0];works[w['id']]=w;matched_ids.add(w['id'])
 else:unmatched.append({'title':article_title(a),'url':url,'candidates':[w['id'] for w in candidates]})
profile_only=[{'title':title(w),'doi':doi(w),'id':w['id'],'year':w.get('publication_year'),'citations':w['cited_by_count']} for w in luca if w['id'] not in works]
Path('bibliography-audit.json').write_text(json.dumps({'date':today,'bibliography_count':len(articles),'matched_works':len(works),'unmatched':unmatched,'openalex_profile_only':profile_only,'openalex_profile_count':len(luca),'openalex_profile_citations':sum(w['cited_by_count'] for w in luca)},ensure_ascii=False,indent=2))
js={x['id']:x for x in jordy if any('schol' in (a['author'].get('display_name') or '').lower() for a in x['authorships'])}
if len(groups)<70 or len(works)<100 or len(js)<40:raise ValueError('Unexpected source coverage')
citing={}
for i in range(0,len(works),100):
 ids='|'.join(x.split('/')[-1] for x in list(works)[i:i+100])
 for x in query('links%d-'%i,'cites:'+ids,'id,doi,title,publication_date,authorships,referenced_works',100):
  citing[x['id']]=x
if len(citing)<1500:raise ValueError('Incomplete citing network')
def label(x):return [title(x),doi(x) or x['id']]
authors=Counter();countries=Counter();institutes=Counter();an={};events=[];geo=0
for x in citing.values():
 aa=x['authorships'];cc=set();ii=set();au=set()
 for a in aa:
  b=a['author'];key=b.get('id');name=b.get('display_name')
  if key and name and 'deleted' not in name.lower():an[key]=name;au.add(key)
  cc.update(a.get('countries') or [])
  ii.update(z['display_name'] for z in a['institutions'] if z.get('display_name'))
 authors.update(au);countries.update(cc);institutes.update(ii);geo+=bool(cc)
 date=x.get('publication_date')
 if date and date<=today:
  for wid in sorted(set(x['referenced_works'])&works.keys()):events.append([date,*label(x),*label(works[wid])])
events.sort(reverse=True)
if len(events)<50:raise ValueError('Missing links')
shared=set(works)&set(js)
def count(k):return works[k]['cited_by_count']
ranking=sorted(works,key=count,reverse=True)
nums=list(map(count,ranking))
refs=[[title(x),*label(js[j]),doi(x)] for k,x in works.items() if k not in shared for j in sorted(set(x['referenced_works'])&js.keys())]
years=Counter(map(yr,articles))
stamp=datetime.date.fromisoformat(today)
monday=(stamp-datetime.timedelta(days=stamp.weekday())).isoformat()
reverse=[]
for key,x in js.items():
 hits=sorted(set(x['referenced_works'])&works.keys(),key=count,reverse=True)
 if hits:reverse.append([x.get('publication_date') or '',*label(x),key in shared,[label(works[w]) for w in hits]])
reverse.sort(reverse=True)
weekly=Counter()
for row in events:
 day=datetime.date.fromisoformat(row[0])
 weekly[(day-datetime.timedelta(days=day.weekday())).isoformat()]+=1
weeks=[(stamp-datetime.timedelta(days=stamp.weekday()+7*i)).isoformat() for i in reversed(range(26))]
# Count identified references from papers that include Luca once per citing/cited pair.
from itertools import combinations
def is_luca(person):
 return (person.get('orcid') or '').endswith(oid) or (person.get('id') or '').endswith('/A5001169392') or norm(person.get('display_name') or '')=='lucaambrosio'
selfrefs=sum(len(set(w['referenced_works']) & works.keys()) for wid,w in citing.items()
 if wid in works or any(is_luca(a['author']) for a in w['authorships']))
journals=Counter()
for item in articles:
 match=re.search(r'<p class="journal">(.*?)</p>',item)
 if match and match[1] and 'book chapter' not in item.lower():
  journals[html.unescape(match[1])]+=1
co_names={};locations=Counter();collabs=defaultdict(set);campus=set();known=set()
seen_affiliations=set()
for wid,w in works.items():
 for a in w.get('authorships',[]):
  person=a['author'];name=person.get('display_name') or '';key=person.get('id')
  if not key or not name or is_luca(person) or 'deleted' in name.lower():continue
  if re.search(r'\b(group|consortium|forum|committee|investigators|collaborators|society|working party|network|study team)\b',name,re.I):continue
  co_names[key]=name
  collabs[key].add(wid)
  for iso in set(a.get("countries") or []):
   if (wid,key,iso) not in seen_affiliations:locations[iso]+=1
   seen_affiliations.add((wid,key,iso))
  orgs=[org.get('display_name') or '' for org in a.get('institutions',[])]
  orgs.extend(a.get('raw_affiliation_strings') or [])
  if any(orgs):known.add(key)
  if any(re.search('campusbiomedic|ucbm|policlinicobiomedic',norm(o)) for o in orgs):campus.add(key)
top_external=sorted(known-campus,key=lambda k:(-len(collabs[k]),co_names[k]))[:10]
co_graph=[[co_names[k],len(collabs[k])] for k in top_external]
edges=[[i,j,len(collabs[x]&collabs[y])] for (i,x),(j,y) in combinations(enumerate(top_external),2) if collabs[x]&collabs[y]]
profile=dict(geo=locations.most_common(),journals=journals.most_common(),nodes=co_graph,edges=edges,external=len(known-campus),unknown=len(set(collabs)-known),selfrefs=selfrefs)

out=dict(profile=profile,weekly=[[w,weekly[w]] for w in weeks],world=countries.most_common(),week=sum(r[0]>=monday for r in events),month=sum(r[0]>=today[:7]+'-01' for r in events),monday=monday,reverse=reverse,jordyWorks=len(js),impact=[[*label(works[k]),count(k)] for k in ranking],date=today,n=len(articles),years=sorted(years.items()),counts=nums,top=[[*label(works[k]),count(k)] for k in ranking[:5]],recent=events[:50],network=len(citing),geo=geo,authors=len(authors),regions=len(countries),people=[[an[k],v] for k,v in authors.most_common(6)],countries=countries.most_common(6),institutions=institutes.most_common(6),shared=[[*label(works[k]),count(k)] for k in ranking if k in shared],refs=refs,withJ=sum(len(set(works[k]['referenced_works'])&js.keys()) for k in shared))
print({k:v for k,v in out.items() if isinstance(v,(str,int))},len(refs),len(shared),sum(nums))
# Include full author names for search independently of the abbreviated byline.
author_index={doi(w):' | '.join(dict.fromkeys(
 a['author']['display_name'] for a in w.get('authorships',[])
 if (a.get('author') or {}).get('display_name'))) for w in works.values() if doi(w)}
def searchable(article):
 names=author_index.get(identity(article))
 if not names:return article
 field=' data-openalex="'+esc(names)+'"'
 if ' data-openalex="' in article:
  return re.sub(r' data-openalex="[^"]*"',lambda m:field,article,count=1)
 return article.replace('><div class="year">',field+'><div class="year">',1)
articles=[searchable(a) for a in articles]
articles.sort(key=yr,reverse=True)
papers=papers[:papers.index('<article class="paper"')]+'\n'.join(articles)+papers[papers.rindex('</article>')+10:]
papers=re.sub(r'(<select aria-label="Year">).*?</select>',lambda m:m[1]+'<option value="">All years</option>'+''.join(f'<option>{y}</option>' for y in sorted(years,reverse=True))+'</select>',papers)
papers=re.sub(r'(<small aria-live="polite" id="total">).*?</small>',lambda m:m[1]+str(len(articles))+' works</small>',papers)
papers=re.sub(r'2015 to \d{4}',f'2015 to {max(years)}',papers)
papers=re.sub(r'(?:Compiled from ORCID|ORCID, Europe PMC and OpenAlex).*? · Includes',f'ORCID, Europe PMC and OpenAlex · {today} · Includes',papers)
Path('publications.html').write_text(papers)
Path('research.js').write_text('const research='+json.dumps(out,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')+';\n')
