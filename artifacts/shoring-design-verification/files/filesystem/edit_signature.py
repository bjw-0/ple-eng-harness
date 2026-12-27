from docx import Document
import sys

DOC_PATH = '/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx'

doc = Document(DOC_PATH)

# Replace placeholders
for p in doc.paragraphs:
    txt = p.text.strip()
    if txt == 'Name':
        p.text = 'A. Vance'
    elif txt == 'Title':
        p.text = 'Project Engineer'
    elif txt == 'Date':
        p.text = '07/20/2026'

# Save
doc.save(DOC_PATH)
print('Signature edited')
