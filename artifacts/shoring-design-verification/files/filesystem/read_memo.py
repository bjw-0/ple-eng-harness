from docx import Document

doc = Document('/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx')
for i, p in enumerate(doc.paragraphs):
    print(i, p.text)
