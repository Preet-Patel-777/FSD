import PyPDF2

for unit in [1, 2, 3]:
    filename = f'U{unit}.FSD_Sem2.pdf'
    reader = PyPDF2.PdfReader(filename)
    text = ''
    for page in reader.pages:
        text += page.extract_text() + '\n\n'
    
    outfile = f'U{unit}_text.txt'
    with open(outfile, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f'{filename}: {len(reader.pages)} pages, {len(text)} chars extracted to {outfile}')
