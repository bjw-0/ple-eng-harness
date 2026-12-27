import fitz, re, sys, os

def extract_text(pdf_path):
    if not os.path.exists(pdf_path):
        print(f"Missing file: {pdf_path}")
        return ''
    doc = fitz.open(pdf_path)
    text = ''
    for page in doc:
        text += page.get_text()
    return text

def check_checklist():
    chk_path = '/filesystem/Commissioning/PXA-2024-0002_Halbray_Commissioning_Checklist.pdf'
    txt = extract_text(chk_path)
    # Check Inverter CEL check status
    inv_match = re.search(r'Inverter CEL check.*', txt, re.IGNORECASE)
    if inv_match:
        line = inv_match.group(0)
        if re.search(r'complete|yes|approved', line, re.IGNORECASE):
            print('ERROR: Inverter CEL check appears complete in checklist')
        else:
            print('PASS: Inverter CEL check not marked complete')
    else:
        print('WARN: Inverter CEL check not found in checklist')
    # Witness test
    wit_match = re.search(r'Witness test.*', txt, re.IGNORECASE)
    if wit_match:
        line = wit_match.group(0)
        if re.search(r'complete|yes|approved', line, re.IGNORECASE):
            print('ERROR: Witness test appears complete in checklist')
        else:
            print('PASS: Witness test not marked complete')
    else:
        print('WARN: Witness test not found in checklist')
    # SCADA/EMS acceptance for POI recloser settings
    # Find the POI recloser line
    poire_match = re.search(r'POI recloser.*', txt, re.IGNORECASE)
    if poire_match:
        line = poire_match.group(0)
        if re.search(r'SCADA/EMS Engineering', line, re.IGNORECASE):
            print('ERROR: SCADA/EMS Engineering acceptance found for POI recloser')
        else:
            print('PASS: No SCADA/EMS acceptance recorded for POI recloser')
    else:
        print('WARN: POI recloser line not found')
    # Check for final AHJ inspection date
    if re.search(r'Booked for 07/24/2025', txt):
        print('PASS: Final AHJ inspection booked for 07/24/2025')
    else:
        print('WARN: Final AHJ inspection date not found or different')

def check_permit():
    permit_path = '/filesystem/Correspondence/2025-05-12_Kelloway_Township_Electrical_Permit_EP-25-0418.pdf'
    txt = extract_text(permit_path)
    # Look for issued date or status
    if re.search(r'issued', txt, re.IGNORECASE):
        print('PASS: Permit PDF indicates it is issued')
    else:
        print('WARN: Permit PDF does not contain "issued" keyword')
    # Look for any final inspection sign‑off (e.g., "Inspection Completed")
    if re.search(r'inspection', txt, re.IGNORECASE):
        print('INFO: Permit PDF contains inspection related text')
    else:
        print('INFO: Permit PDF does not mention inspection details')

def main():
    print('--- Checking Commissioning Checklist ---')
    check_checklist()
    print('\n--- Checking Permit Document ---')
    check_permit()

if __name__ == '__main__':
    main()
