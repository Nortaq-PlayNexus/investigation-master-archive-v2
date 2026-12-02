import fitz, os
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
pdfs=[r"sources\originals\PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00001.pdf",r"sources\originals\PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00002.pdf",r"sources\originals\PROV_9BF05092-FB6C-11EC-82E6-BB1C24F89678_part00003.pdf"]
for p in pdfs:
    fp=os.path.join(base,p)
    try:
        doc=fitz.open(fp)
        texts=[(i+1,len(page.get_text('text').strip())) for i,page in enumerate(doc)]
        nonzero=sum(1 for _,n in texts if n>0)
        print(os.path.basename(p), 'pages', len(doc), 'pages_with_embedded_text', nonzero, 'sample', texts[:3])
    except Exception as e:
        print('err',p,e)
