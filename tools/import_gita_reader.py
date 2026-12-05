"""Import only public-domain Sanskrit; leave the audio-linked practice data intact."""
import argparse, json, re, unicodedata, urllib.request
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'stotras/bhagavad-gita/data'
URL='https://raw.githubusercontent.com/gita/gita/main/data/verse.json'
COUNTS=[47,72,43,42,29,47,30,28,34,42,55,20,34,27,20,24,28,78]
DIGITS=str.maketrans('0123456789','०१२३४५६७८९')
def normalize(s):
    s=unicodedata.normalize('NFC',s)
    return re.sub(r'[\s\-।॥]+','',s)
def clean(text,c,v):
    text=unicodedata.normalize('NFC',text.strip())
    text=re.sub(r'[।॥]+\s*[0-9०-९]+\s*[.\-]\s*[0-9०-९]+\s*[।॥]+\s*$','',text)
    text=re.sub(r'[।॥]+\s*[0-9०-९]+\s*[।॥]+\s*$','',text)
    text=text.rstrip(' ।॥\n')
    text=re.sub(r'\s+',' ',text)
    text=re.sub(r'^(श्री\s*भगवान्?\s*उवाच|अर्जुन\s*उवाच|सञ्जय\s*उवाच|संजय\s*उवाच|धृतराष्ट्र\s*उवाच)\s*[।]*\s*',r'\1\n',text)
    text=re.sub(r'\s*।\s*',' ।\n',text)
    if not re.search('[\u0900-\u097f]',text) or re.search('[A-Za-z0-9]',text):
        raise ValueError(f'Unexpected source text at {c}.{v}: {text}')
    return text+' ॥ '+str(v).translate(DIGITS)+' ॥'
def build(raw,old):
    source={}
    for x in raw:
        key=(int(x['chapter_number']),int(x['verse_number']))
        if key in source: raise ValueError(f'Duplicate source verse: {key}')
        source[key]=x['text']
    expected={(c,v) for c,n in enumerate(COUNTS,1) for v in range(1,n+1+(c==13))}
    if set(source)!=expected: raise ValueError(f'Source structure changed: missing {sorted(expected-set(source))[:10]}, extra {sorted(set(source)-expected)[:10]}')
    if 'प्रकृतिं' not in source[13,1] or 'इदं शरीरं' not in source[13,2]: raise ValueError('Unexpected chapter 13 numbering')
    titles=json.loads((DATA.parent/'stotra.json').read_text(encoding='utf-8'))['chapter_titles']
    ordinals=['प्रथमो','द्वितीयो','तृतीयो','चतुर्थो','पञ्चमो','षष्ठो','सप्तमो','अष्टमो','नवमो','दशमो','एकादशो','द्वादशो','त्रयोदशो','चतुर्दशो','पञ्चदशो','षोडशो','सप्तदशो','अष्टादशो']
    records=list(old)
    for c,n in enumerate(COUNTS,1):
        if c==1: continue
        for v in range(1,n+1):
            text=clean(source[c,v+(c==13)],c,v)
            records.append({'id':f'bg_{c:02}_{v:03}','title':f'{c}.{v}','full':text,'readingOnly':True})
        title=titles[str(c)].removesuffix('ः')
        full=f'ॐ तत्सदिति श्रीमद्भगवद्गीतासूपनिषत्सु ब्रह्मविद्यायां योगशास्त्रे श्रीकृष्णार्जुनसंवादे\n{title}ो नाम {ordinals[c-1]}ऽध्यायः ॥ {str(c).translate(DIGITS)} ॥'
        # title ends in योग; append o as a vowel sign, not an independent vowel.
        records.append({'id':f'bg_{c:02}_colophon','title':'अध्यायसमाप्तिः','full':full,'readingOnly':True})
    return records

def main():
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,help='Use a previously downloaded verse.json instead of the network');a=p.parse_args()
    if a.source: raw=json.loads(a.source.read_text(encoding='utf-8-sig'))
    else:
        with urllib.request.urlopen(URL,timeout=40) as r: raw=json.load(r)
    old=json.loads((DATA/'verses.json').read_text(encoding='utf-8-sig'))
    result=build(raw,old)
    counted=Counter(int(x['id'].split('_')[1]) for x in result if re.fullmatch(r'\d+\.\d+',x['title']))
    assert [counted[c] for c in range(1,19)]==COUNTS
    target=DATA/'reader-verses.json'; temp=target.with_suffix('.tmp');temp.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');temp.replace(target)
    print('Imported 700 numbered verses, 18 chapters. Reading edition only; textual review pending.')
if __name__=='__main__': main()
