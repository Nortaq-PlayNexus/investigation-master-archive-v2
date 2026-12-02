import json, pathlib
base=pathlib.Path(r"C:\Users\PlayNexus\investigations\lake-eildon-the-family")
terms=['28','fourteen','14 ','six ','seven','ten ','sarah','leeanne','adam','roland','whitaker','anouree','treena','moore','creese','lancaster','webb','kai lama','taylor bay','bolte bay','raid','august 1987','14 aug','rescued','removed','escaped','vprs','827','inquest','newhaven','operation forest','kibby','de man','adopt','birth','triplet','james peter','lyndon','dominique','stolen','school','rosanove','unseen','life behind the wire','rescuethefamily','robert rosanove','auntie','children','master race']
for name in ['data/phase17/S006_presskit_extracted.json','data/phase17/S011_transcript_extracted.json']:
    p=base/name
    data=json.loads(p.read_text(encoding='utf-8'))
    print('\n====',name)
    for item in data:
        text=item.get('text') or ''
        low=text.lower()
        hits=[t for t in terms if t in low]
        if hits:
            print('\n--- page',item.get('page'),'hits',hits[:8])
            print(text[:2500])
