import os,csv,hashlib
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
imgdir=os.path.join(base,r"sources\extracted_text\S017_page_images")
req_groups={
 'G01':['G01_P1_p01.jpg'],
 'G08-12':[f'G{i:02d}_P1_p{i:02d}.jpg' for i in range(8,13)],
 'G17-21':[f'G{i:02d}_P1_p{i:02d}.jpg' for i in range(17,22)],
 'G26':['G26_P2_p01.jpg'],
 'G32-37':[f'G{i:02d}_P2_p{(i-25):02d}.jpg' for i in range(32,38)],
 'G44-51':['G44_P2_p19.jpg','G45_P2_p20.jpg','G46_P2_p21.jpg','G47_P2_p22.jpg','G48_P2_p23.jpg','G49_P2_p24.jpg','G50_P2_p25.jpg','G51_P3_p01.jpg'],
 'G53':['G53_P3_p03.jpg'],
}
# page verification register
rows=[]
for grp,files in req_groups.items():
    for fn in files:
        fp=os.path.join(imgdir,fn)
        exists=os.path.exists(fp)
        rows.append({
            'group':grp,'filename':fn,'relative_path':'sources/extracted_text/S017_page_images/'+fn,
            'status':'NOT_ACCESSIBLE' if not exists else 'NOT_VISUALLY_INSPECTED_IN_SESSION',
            'inspection_basis':'file exists; thumbnail/contact sheet derivative created; no human/vision-capable inspection performed',
            'ocr_transcription_available':'Yes (project text aids; alignment unverified)','requires_human_examination':'YES',
            'notes':'Cannot verify dates/names/spellings/handwriting/signatures/initials/strike-throughs/stamps/seals/page numbering/annexures/certification/document boundaries/duplicates/image-vs-OCR discrepancies without visual review.'
        })
out=os.path.join(base,r"reports\phase13\agents\agent_01\S017_PAGE_VERIFICATION_REGISTER.csv")
with open(out,'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# ocr vs image differences - placeholder explicit
diff=[{'group':g,'filename':fn,'difference_type':'NOT_ASSESSED','ocr_text_ref':'PROV_9BF05092_Complete_Archive_Text.txt / RAW_OCR.txt (unverified alignment)','image_observation':'NOT_VISUALLY_INSPECTED','status':'BLOCKED','notes':'Visual comparison not performed.'} for g,fs in req_groups.items() for fn in fs]
out=os.path.join(base,r"reports\phase13\agents\agent_01\S017_OCR_VS_IMAGE_DIFFERENCES.csv")
with open(out,'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(diff[0].keys())); w.writeheader(); w.writerows(diff)
# annotation index
ann=[{'group':g,'filename':fn,'annotation_type':'NONE_CREATED','location':'n/a','description':'No image annotation performed; visual inspection unavailable','status':'BLOCKED'} for g,fs in req_groups.items() for fn in fs]
out=os.path.join(base,r"reports\phase13\agents\agent_01\S017_IMAGE_ANNOTATION_INDEX.csv")
with open(out,'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(ann[0].keys())); w.writeheader(); w.writerows(ann)
print('pages',len(rows))
