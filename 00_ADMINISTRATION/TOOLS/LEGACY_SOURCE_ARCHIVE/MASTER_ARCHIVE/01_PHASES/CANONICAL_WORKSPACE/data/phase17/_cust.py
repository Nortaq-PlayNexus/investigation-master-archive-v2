import csv, os
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
p17=os.path.join(base,"reports","phase17")
with open(os.path.join(p17,'ARCHIVAL_CUSTODIAN_REGISTER.csv'),'w',encoding='utf-8',newline='') as f:
    w=csv.writer(f)
    w.writerow(["Custodian ID","Custodian","Jurisdiction","Relevant record domains","Known/possible references","Access pathway (lawful)","Status/notes"])
    w.writerows([
["CUST-01","Victoria Police (FOI, Historical Records, Records Management, Legal Services)","VIC","1987 raid warrants/operational files, statements, evidence registers, Operation Forest, 1989 de Man report, Kibby material","Reported 14 Aug 1987 raid; Operation Forest; S011 testimony","FOI/historical access (draft only); identify file numbers/series","No primary records located"],
["CUST-02","Public Record Office Victoria (PROV)","VIC","Transferred police/child welfare/court/education records; VPRS series","VPRS 24 Inquest Deposition files item 71 827A credited in S006 (relevance unconfirmed)","Catalogue search, access determination, reading room","Not verified in-session"],
["CUST-03","Department of Families, Fairness and Housing & predecessors","VIC","Child removal, placement, guardianship, welfare assessments, referrals","1987 intervention (reported)","Restricted (privacy/child welfare); archival transfers possible","Not accessed"],
["CUST-04","Births, Deaths and Marriages Victoria","VIC","Birth registrations, corrections, name changes","Identity/birth registration allegations (reported)","Lawful entitlement-based applications only","Not accessed"],
["CUST-05","NZ DIA / Births, Deaths and Marriages NZ","NZ","Birth registrations, amendments; alleged triplet registrations","Sarah Dominique, James Peter, Lyndon Edward (prior lead)","Restricted; eligibility pathways","Not accessed/verified"],
["CUST-06","Archives NZ / NZ Police / NZ courts","NZ","Declarations/affidavits, correspondence, investigation/prosecution records","Alleged NZ false registration matter","Subject to access restrictions","Not accessed"],
["CUST-07","County Court of Victoria / Supreme Court of Victoria","VIC","Criminal/civil/guardianship-related files; [1995] 1 VR 129 context","1993-95 proceedings leads","Court records access rules; registry inquiries (draft)","Not accessed"],
["CUST-08","Victorian Parliament / Hansard","VIC","Transcripts, submissions, evidence","S011 20 Oct 2025 transcript (local PDF inspected)","Public access","Local copy inspected"],
["CUST-09","National Archives of Australia; NLA/Trove; State Library Victoria; SLNSW","AUS","Government records, publications, newspapers, book holdings","Moore book ISBN 0140174346 (SLNSW lead)","Catalogues/lawful access","Bibliographic leads only"],
["CUST-10","Royal Women’s Hospital archives / relevant health archives","VIC","Hospital records (if any)","1968–1974 academic lead unverified (N-002)","Identify custodian/series; privacy/health law","Not identified"],
["CUST-11","Dept of Education Victoria / school & diocesan archives / PROV","VIC","School registration, inspections, enrolment/attendance metadata","Kai Lama ‘registered as school’ claim (S006)","Catalogue/metadata; restricted personal records","Not accessed"],
["CUST-12","ABC/SBS/CBS/Nine/Seven/Ten; documentary production archives","AUS/Intl","Broadcast footage, transcripts, production records","The Family (2016), 48 Hours, 60 Minutes etc.","Rights-holder/archive requests (draft)","Not accessed"],
["CUST-13","NZ/UK/US courts and archives","Intl","Migration, property, extradition, liaison records","Extradition/overseas property leads (prior)","Jurisdiction-specific lawful requests","Not accessed"],
])
print('ok')
