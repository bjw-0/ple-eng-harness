from docx import Document

DOC_PATH = '/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx'

doc = Document(DOC_PATH)

# Find the paragraph that exactly equals 'Rachel Marlbeck' and replace with 'To: Rachel Marlbeck'
for p in doc.paragraphs:
    if p.text.strip() == 'Rachel Marlbeck':
        # clear runs and set new text with label
        p.clear()
        p.add_run('To: Rachel Marlbeck')
        break
# Also ensure 'Subject' line has correct content (optional)
# Save back

doc.save(DOC_PATH)
print('Header fixed')
