from docx import Document

DOC_PATH = '/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx'
doc = Document(DOC_PATH)
target = 'Kesterline 31‑SH‑B Rev.2 Supplement KE‑L‑2026‑0713'
for p in doc.paragraphs:
    if target in p.text:
        # Append PDF filename info
        # Clear existing runs and rebuild text with the added part
        new_text = p.text + f' (PDF: Kesterline_31-SH-B_Rev2_Supplement_KE-L-2026-0713.pdf)'
        p.clear()
        p.add_run(new_text)
        break

doc.save(DOC_PATH)
print('PDF reference added')
