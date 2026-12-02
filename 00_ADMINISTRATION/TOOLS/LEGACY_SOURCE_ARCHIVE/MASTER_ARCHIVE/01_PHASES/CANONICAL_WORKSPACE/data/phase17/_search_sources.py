import pathlib
base=pathlib.Path(r"C:\Users\PlayNexus\investigations\lake-eildon-the-family")
paths=[
 'sources/S001_bbc_2019.md','sources/S003_abc_2004.md','sources/S008_wikipedia.md',
 'sources/S011_transcript_deMan_Shenton_2025-10-20.md','sources/S005_transcript_deMan_Shenton_2025-10-20.md',
 'reports/children_and_identity_investigation.md','reports/adoption_and_child_protection_history.md',
 'sources/S018_culteducation_crawford_2004.md','sources/S019_culteducation_painful_justice_2009.md','sources/S013_heraldsun_culteducation_2009.md'
]
terms=['28','14','six','seven','ten','Sarah','Leeanne','Adam','Roland','Whitaker','Anouree','Treena','Moore','Creese','Lancaster','Webb','Kai Lama','Taylor Bay','Bolte Bay','raid','August 1987','14 Aug','rescued','removed','escaped','VPRS','827','inquest','Newhaven','Operation Forest','Kibby','de Man','adopt','birth','triplet','James Peter','Lyndon','Dominique','Unseen','0-14-017434-6','Royal Women','1968','Rosanove','rescuethefamily','Life Behind the Wire','auntie','children','master race','Dominique']
for rel in paths:
    p=base/rel
    if not p.exists(): 
        print('\nMISSING',rel); continue
    text=p.read_text(encoding='utf-8',errors='ignore')
    low=text.lower()
    found=[t for t in terms if t.lower() in low]
    if found:
        print('\n====',rel)
        for i,line in enumerate(text.splitlines(),1):
            if any(t.lower() in line.lower() for t in found):
                print(f'{i}: {line[:500]}')
