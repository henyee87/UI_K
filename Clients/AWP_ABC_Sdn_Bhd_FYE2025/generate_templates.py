#!/usr/bin/env python3
"""
Generate T1–T16 .docx audit letter templates for ABC Sdn. Bhd., FYE 31 May 2025.
All files are written into T_Templates/ under the engagement folder.
"""

import os
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

# ── Client details ──────────────────────────────────────────────────────────
CLIENT       = "ABC Sdn. Bhd."
REG_NO       = "[To be confirmed]"
CLIENT_ADDR  = "No.1, Jalan Eko Botani 2/12,\nTaman Eko Botani,\nJohor"
FYE          = "31 May 2025"
FYE_SHORT    = "FYE 2025"
DIRECTOR     = "Tan Leng Zai"
HOLDING_CO   = "ABC Holding Co, Ltd"
RELATED_CO   = "ABC Related Co Sdn. Bhd."
BANK         = "RHB Bank"
SECRETARY    = "Themis Corporate Secretary PLT"
AUDITOR      = "[Firm Name]"
AUDITOR_ADDR = "[Firm Address]"
TAX_AGENT    = "YYC Management Services Sdn Bhd"
REPORT_DATE  = "[Date]"
CURRENT_DATE = "[Date]"

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "T_Templates")
os.makedirs(OUTPUT_DIR, exist_ok=True)


# ── Helpers ─────────────────────────────────────────────────────────────────

def new_doc():
    doc = Document()
    style = doc.styles["Normal"]
    font = style.font
    font.name = "Calibri"
    font.size = Pt(11)
    style.paragraph_format.space_after = Pt(4)
    style.paragraph_format.space_before = Pt(0)
    return doc


def add_letterhead(doc, firm_name=AUDITOR, firm_addr=AUDITOR_ADDR):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(firm_name)
    run.bold = True
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor(0, 51, 102)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = p2.add_run(firm_addr)
    run2.font.size = Pt(9)
    run2.font.color.rgb = RGBColor(100, 100, 100)
    # line
    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run3 = p3.add_run("_" * 80)
    run3.font.color.rgb = RGBColor(0, 51, 102)
    run3.font.size = Pt(8)
    doc.add_paragraph()


def add_client_letterhead(doc):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(CLIENT)
    run.bold = True
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor(0, 51, 102)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = p2.add_run(f"(Registration No. {REG_NO})")
    run2.font.size = Pt(9)
    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run3 = p3.add_run(CLIENT_ADDR.replace("\n", ", "))
    run3.font.size = Pt(9)
    run3.font.color.rgb = RGBColor(100, 100, 100)
    doc.add_paragraph()


def add_ref_date(doc, ref, date=CURRENT_DATE):
    doc.add_paragraph(f"Our Ref: {ref}")
    doc.add_paragraph(f"Date: {date}")
    doc.add_paragraph()


def add_addressee(doc, name, title, company, address):
    doc.add_paragraph(name)
    doc.add_paragraph(title)
    doc.add_paragraph(company)
    for line in address.split("\n"):
        doc.add_paragraph(line)
    doc.add_paragraph()


def add_subject(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.underline = True
    doc.add_paragraph()


def add_para(doc, text, bold=False, indent=False):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.left_indent = Cm(1.27)
    run = p.add_run(text)
    run.bold = bold
    return p


def add_signature_block(doc, name, title, company=None):
    doc.add_paragraph()
    doc.add_paragraph("Yours faithfully,")
    doc.add_paragraph()
    doc.add_paragraph()
    doc.add_paragraph("____________________________")
    p = doc.add_paragraph()
    run = p.add_run(name)
    run.bold = True
    doc.add_paragraph(title)
    if company:
        doc.add_paragraph(company)


def add_table(doc, headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.bold = True
                run.font.size = Pt(10)
    # Rows
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            table.rows[r_idx + 1].cells[c_idx].text = str(val)
    doc.add_paragraph()
    return table


def save(doc, filename):
    path = os.path.join(OUTPUT_DIR, filename)
    doc.save(path)
    print(f"  Created: {filename}")


# ── T1: Engagement Letter (ISA 210) ────────────────────────────────────────

def gen_t1():
    doc = new_doc()
    add_letterhead(doc)
    add_ref_date(doc, f"EL/{CLIENT}/{FYE_SHORT}")
    add_addressee(doc, "The Board of Directors", "", CLIENT,
                  "No.1, Jalan Eko Botani 2/12,\nTaman Eko Botani,\nJohor")
    add_subject(doc, f"ENGAGEMENT LETTER — AUDIT OF FINANCIAL STATEMENTS FOR THE FINANCIAL YEAR ENDED {FYE.upper()}")

    add_para(doc, "Dear Sirs,")
    add_para(doc, f"We are pleased to confirm our acceptance and our understanding of the terms of our engagement to audit the financial statements of {CLIENT} (Registration No. {REG_NO}) for the financial year ended {FYE}.")

    add_para(doc, "1. OBJECTIVE AND SCOPE OF THE AUDIT", bold=True)
    add_para(doc, f"We will conduct our audit in accordance with International Standards on Auditing (ISAs) as adopted in Malaysia. The objective of our audit is to obtain reasonable assurance about whether the financial statements as a whole are free from material misstatement, whether due to fraud or error, and to issue an auditor's report that includes our opinion.", indent=True)
    add_para(doc, "An audit involves performing procedures to obtain audit evidence about the amounts and disclosures in the financial statements. The procedures selected depend on the auditor's judgment, including the assessment of the risks of material misstatement of the financial statements, whether due to fraud or error.", indent=True)
    add_para(doc, "An audit also includes evaluating the appropriateness of accounting policies used and the reasonableness of accounting estimates made by the directors, as well as evaluating the overall presentation of the financial statements.", indent=True)

    add_para(doc, "2. RESPONSIBILITIES OF THE AUDITOR", bold=True)
    add_para(doc, "Because of the inherent limitations of an audit, together with the inherent limitations of internal control, there is an unavoidable risk that some material misstatements may not be detected, even though the audit is properly planned and performed in accordance with ISAs.", indent=True)
    add_para(doc, "In making our risk assessments, we consider internal control relevant to the entity's preparation of the financial statements in order to design audit procedures that are appropriate in the circumstances, but not for the purpose of expressing an opinion on the effectiveness of the entity's internal control.", indent=True)

    add_para(doc, "3. RESPONSIBILITIES OF MANAGEMENT AND DIRECTORS", bold=True)
    add_para(doc, "Our audit will be conducted on the basis that the directors and management acknowledge and understand that they have responsibility:", indent=True)
    add_para(doc, "(a) For the preparation of financial statements that give a true and fair view in accordance with Malaysian Private Entities Reporting Standard (MPERS) and the Companies Act 2016;", indent=True)
    add_para(doc, "(b) For such internal control as the directors determine is necessary to enable the preparation of financial statements that are free from material misstatement, whether due to fraud or error;", indent=True)
    add_para(doc, "(c) To provide us with access to all information of which the directors and management are aware that is relevant to the preparation of the financial statements;", indent=True)
    add_para(doc, "(d) To provide us with additional information that we may request from the directors and management for the purpose of the audit; and", indent=True)
    add_para(doc, "(e) To provide us with unrestricted access to persons within the entity from whom we determine it necessary to obtain audit evidence.", indent=True)

    add_para(doc, "4. REPORTING", bold=True)
    add_para(doc, f"We shall report to the members of {CLIENT} on the financial statements in accordance with Section 266 of the Companies Act 2016.", indent=True)
    add_para(doc, "We shall also report to the directors any material weaknesses in internal controls and other significant findings that come to our attention during the course of our audit.", indent=True)

    add_para(doc, "5. FEES", bold=True)
    add_para(doc, "Our professional fees will be based on the time spent on the engagement by our professional staff, plus out-of-pocket expenses. The fee arrangement will be communicated to you separately.", indent=True)

    add_para(doc, "6. OTHER MATTERS", bold=True)
    add_para(doc, f"This letter will be effective for future years unless it is terminated, amended or superseded. Please sign and return the attached copy of this letter to indicate your acknowledgement of, and agreement with, the arrangements for our audit of the financial statements of {CLIENT}.", indent=True)

    add_para(doc, "We look forward to full cooperation from your staff during our audit.")
    add_signature_block(doc, "[Partner Name]", "Audit Partner", AUDITOR)

    doc.add_paragraph()
    doc.add_paragraph()
    p = doc.add_paragraph()
    run = p.add_run("ACKNOWLEDGEMENT")
    run.bold = True
    run.underline = True
    doc.add_paragraph()
    add_para(doc, f"We, the Board of Directors of {CLIENT}, acknowledge and agree to the terms of the engagement as set out in this letter.")
    doc.add_paragraph()
    doc.add_paragraph("____________________________")
    add_para(doc, DIRECTOR, bold=True)
    doc.add_paragraph("Director")
    doc.add_paragraph(f"Date: {CURRENT_DATE}")

    save(doc, "T1_Engagement_Letter.docx")


# ── T2: Management Representation Letter (ISA 580) ─────────────────────────

def gen_t2():
    doc = new_doc()
    add_client_letterhead(doc)
    add_ref_date(doc, f"MRL/{CLIENT}/{FYE_SHORT}")
    add_addressee(doc, "[Partner Name]", "Audit Partner", AUDITOR, AUDITOR_ADDR)
    add_subject(doc, f"MANAGEMENT REPRESENTATION LETTER — AUDIT OF FINANCIAL STATEMENTS FOR THE FINANCIAL YEAR ENDED {FYE.upper()}")

    add_para(doc, "Dear Sirs,")
    add_para(doc, f"This representation letter is provided in connection with your audit of the financial statements of {CLIENT} for the financial year ended {FYE}, for the purpose of expressing an opinion as to whether the financial statements give a true and fair view in accordance with the Malaysian Private Entities Reporting Standard (MPERS) and the Companies Act 2016.")

    add_para(doc, "We confirm, to the best of our knowledge and belief, having made such inquiries as we considered necessary for the purpose of appropriately informing ourselves, the following representations:")

    add_para(doc, "FINANCIAL STATEMENTS", bold=True)
    items_fs = [
        "We have fulfilled our responsibilities, as set out in the terms of the audit engagement, for the preparation of the financial statements in accordance with MPERS and the Companies Act 2016; in particular the financial statements give a true and fair view in accordance therewith.",
        "Significant assumptions used by us in making accounting estimates, including those measured at fair value, are reasonable.",
        "Related party relationships and transactions have been appropriately accounted for and disclosed in accordance with the requirements of MPERS.",
        "All events subsequent to the date of the financial statements and for which MPERS requires adjustment or disclosure have been adjusted or disclosed.",
        "The effects of uncorrected misstatements are immaterial, both individually and in the aggregate, to the financial statements as a whole. A list of the uncorrected misstatements is attached to this representation letter.",
        "The financial statements have been prepared on a going concern basis, which we consider appropriate.",
    ]
    for i, item in enumerate(items_fs, 1):
        add_para(doc, f"{i}. {item}", indent=True)

    add_para(doc, "INFORMATION PROVIDED", bold=True)
    items_info = [
        "We have provided you with access to all information of which we are aware that is relevant to the preparation of the financial statements, such as records, documentation and other matters.",
        "We have provided you with additional information that you have requested from us for the purpose of the audit.",
        "We have provided you with unrestricted access to persons within the entity from whom you determined it necessary to obtain audit evidence.",
        "All transactions have been recorded in the accounting records and are reflected in the financial statements.",
        "We have disclosed to you the results of our assessment of the risk that the financial statements may be materially misstated as a result of fraud.",
        "We have disclosed to you all information in relation to fraud or suspected fraud that we are aware of and that affects the entity.",
        "We have disclosed to you all information in relation to allegations of fraud, or suspected fraud, affecting the entity's financial statements communicated by employees, former employees, analysts, regulators or others.",
        "We have disclosed to you all known instances of non-compliance or suspected non-compliance with laws and regulations whose effects should be considered when preparing financial statements.",
        "We have disclosed to you the identity of the entity's related parties and all the related party relationships and transactions of which we are aware.",
    ]
    for i, item in enumerate(items_info, 1):
        add_para(doc, f"{i}. {item}", indent=True)

    add_para(doc, "GOING CONCERN", bold=True)
    add_para(doc, f"We have assessed the ability of {CLIENT} to continue as a going concern. We acknowledge that conditions exist that may cast significant doubt on the entity's ability to continue as a going concern. We have obtained a letter of financial support from {HOLDING_CO} to support the going concern assumption. We believe that the going concern basis of preparation remains appropriate.", indent=True)

    add_signature_block(doc, DIRECTOR, "Director", CLIENT)
    doc.add_paragraph(f"Date: {CURRENT_DATE}")
    save(doc, "T2_Management_Representation_Letter.docx")


# ── T3: Bank Confirmation (ISA 505) ────────────────────────────────────────

def gen_t3():
    doc = new_doc()
    add_letterhead(doc)
    add_ref_date(doc, f"BC/{CLIENT}/{FYE_SHORT}")
    add_addressee(doc, "The Manager", BANK, "",
                  "[Branch Address]\n[City, State, Postcode]")
    add_subject(doc, f"BANK CONFIRMATION REQUEST — {CLIENT.upper()} (REGISTRATION NO. {REG_NO})")

    add_para(doc, "Dear Sir/Madam,")
    add_para(doc, f"In connection with our audit of the financial statements of {CLIENT} for the financial year ended {FYE}, we would appreciate it if you could confirm directly to us, the auditors, the following information as at {FYE}:")

    add_para(doc, "Please confirm the following:", bold=True)

    headers = ["No.", "Description", "Details as per our records", "Details as per your records"]
    rows = [
        ["1", "Current Account(s) — Account number(s) and balance(s)", "[To be completed]", ""],
        ["2", "Savings Account(s) — Account number(s) and balance(s)", "[To be completed]", ""],
        ["3", "Fixed Deposit(s) — Account number(s), amount(s), maturity date(s), interest rate(s)", "[To be completed]", ""],
        ["4", "Loans / Overdraft facilities — Type, account number(s), balance(s), interest rate(s), security/collateral", "[To be completed]", ""],
        ["5", "Letters of Credit / Bank Guarantees / Trade Finance facilities", "[To be completed]", ""],
        ["6", "Foreign currency accounts — Currency, account number(s), balance(s)", "[To be completed]", ""],
        ["7", "Standing instructions / Direct debits", "[To be completed]", ""],
        ["8", "Authorised signatories for the above accounts", "[To be completed]", ""],
        ["9", "Any assets held as security / liens / charges", "[To be completed]", ""],
        ["10", "Any other information relevant to the accounts of the above-named company", "", ""],
    ]
    add_table(doc, headers, rows)

    add_para(doc, "If the details in the third column agree with your records, please indicate accordingly. If there are any differences, please provide details in the fourth column.")
    add_para(doc, "Please send your reply directly to us at the address shown above. A stamped, self-addressed envelope is enclosed for your convenience.")
    add_para(doc, "This request is made with the knowledge and consent of the above-named company, as indicated by the authorised signature(s) below.")

    doc.add_paragraph()
    add_para(doc, "AUTHORITY TO DISCLOSE", bold=True)
    add_para(doc, f"We, {CLIENT}, hereby authorise {BANK} to disclose to our auditors, {AUDITOR}, the information requested above in respect of our accounts and facilities as at {FYE}.")
    doc.add_paragraph()
    doc.add_paragraph("____________________________")
    add_para(doc, DIRECTOR, bold=True)
    doc.add_paragraph(f"Director, {CLIENT}")
    doc.add_paragraph(f"Date: {CURRENT_DATE}")

    doc.add_paragraph()
    add_para(doc, "FOR BANK USE ONLY", bold=True)
    doc.add_paragraph()
    doc.add_paragraph("Confirmed by: ____________________________")
    doc.add_paragraph("Name: ____________________________")
    doc.add_paragraph("Designation: ____________________________")
    doc.add_paragraph("Bank Stamp: ")
    doc.add_paragraph("Date: ____________________________")

    save(doc, "T3_Bank_Confirmation.docx")


# ── T4: Debtor Confirmation (Related Party — ABC Related Co) ───────────────

def gen_t4():
    doc = new_doc()
    add_letterhead(doc)
    add_ref_date(doc, f"DC/{CLIENT}/{FYE_SHORT}")
    add_addressee(doc, "The Directors", "", RELATED_CO,
                  "[Address of ABC Related Co Sdn. Bhd.]")
    add_subject(doc, f"BALANCE CONFIRMATION REQUEST — AMOUNT DUE FROM {RELATED_CO.upper()} AS AT {FYE.upper()}")

    add_para(doc, "Dear Sirs,")
    add_para(doc, f"In connection with our audit of the financial statements of {CLIENT} for the financial year ended {FYE}, we would be grateful if you could confirm directly to us, the auditors, the balance owing by you to {CLIENT} as at {FYE}.")

    add_para(doc, "According to the records of our client, the following balance was outstanding as at the above date:", bold=True)
    doc.add_paragraph()

    headers = ["Description", "Amount (RM)"]
    rows = [
        ["Amount due from " + RELATED_CO, "[To be completed]"],
    ]
    add_table(doc, headers, rows)

    add_para(doc, "Please indicate below whether you agree or disagree with the above balance. If you disagree, please provide details of the difference on the reverse side of this letter or on a separate sheet.")
    doc.add_paragraph()
    add_para(doc, "( ) We AGREE with the balance stated above.")
    add_para(doc, "( ) We DISAGREE with the balance stated above. Details of differences are attached.")
    doc.add_paragraph()
    doc.add_paragraph("Confirmed by: ____________________________")
    doc.add_paragraph("Name: ____________________________")
    doc.add_paragraph("Designation: ____________________________")
    doc.add_paragraph("Company stamp: ")
    doc.add_paragraph("Date: ____________________________")
    doc.add_paragraph()
    add_para(doc, f"Please send your reply directly to us at the address shown above. This request has been made with the full knowledge and consent of {CLIENT}.")

    add_signature_block(doc, "[Partner Name]", "Audit Partner", AUDITOR)
    save(doc, "T4_Debtor_Confirmation.docx")


# ── T5: Creditor Confirmation (Holding Company — ABC Holding Co, Ltd) ──────

def gen_t5():
    doc = new_doc()
    add_letterhead(doc)
    add_ref_date(doc, f"CC/{CLIENT}/{FYE_SHORT}")
    add_addressee(doc, "The Directors", "", HOLDING_CO,
                  "[Address of ABC Holding Co, Ltd]")
    add_subject(doc, f"BALANCE CONFIRMATION REQUEST — AMOUNT DUE TO {HOLDING_CO.upper()} AS AT {FYE.upper()}")

    add_para(doc, "Dear Sirs,")
    add_para(doc, f"In connection with our audit of the financial statements of {CLIENT} for the financial year ended {FYE}, we would be grateful if you could confirm directly to us, the auditors, the balance owing by {CLIENT} to your company as at {FYE}.")

    add_para(doc, "According to the records of our client, the following balance was outstanding as at the above date:", bold=True)
    doc.add_paragraph()

    headers = ["Description", "Amount (RM)"]
    rows = [
        [f"Amount due to {HOLDING_CO}", "[To be completed]"],
    ]
    add_table(doc, headers, rows)

    add_para(doc, "Please indicate below whether you agree or disagree with the above balance. If you disagree, please provide details of the difference on the reverse side of this letter or on a separate sheet.")
    doc.add_paragraph()
    add_para(doc, "( ) We AGREE with the balance stated above.")
    add_para(doc, "( ) We DISAGREE with the balance stated above. Details of differences are attached.")
    doc.add_paragraph()
    doc.add_paragraph("Confirmed by: ____________________________")
    doc.add_paragraph("Name: ____________________________")
    doc.add_paragraph("Designation: ____________________________")
    doc.add_paragraph("Company stamp: ")
    doc.add_paragraph("Date: ____________________________")
    doc.add_paragraph()
    add_para(doc, f"Please send your reply directly to us at the address shown above. This request has been made with the full knowledge and consent of {CLIENT}.")

    add_signature_block(doc, "[Partner Name]", "Audit Partner", AUDITOR)
    save(doc, "T5_Creditor_Confirmation.docx")


# ── T6: Legal Confirmation ─────────────────────────────────────────────────

def gen_t6():
    doc = new_doc()
    add_letterhead(doc)
    add_ref_date(doc, f"LC/{CLIENT}/{FYE_SHORT}")
    add_addressee(doc, "The Senior Partner", "", "[Legal Firm Name]",
                  "[Legal Firm Address]")
    add_subject(doc, f"LEGAL CONFIRMATION REQUEST — {CLIENT.upper()} (REGISTRATION NO. {REG_NO})")

    add_para(doc, "Dear Sirs,")
    add_para(doc, f"In connection with our audit of the financial statements of {CLIENT} for the financial year ended {FYE}, we have been informed by the management of the company that you have acted as legal advisors to the company during the financial year and/or up to the date of this letter.")
    add_para(doc, "We would be grateful if you could provide us directly with the following information in respect of the period from 1 June 2024 to the date of your reply:")

    items = [
        "A list of all pending or threatened litigation, claims and assessments, indicating for each matter: (a) a brief description of the nature of the matter; (b) the progress of the case to date; (c) the action the company intends to take; (d) an evaluation of the likelihood of an unfavourable outcome and an estimate, if one can be made, of the amount or range of potential loss;",
        "A list of all outstanding matters on which you have been consulted, including details of unasserted claims that the management of the company has indicated are probable of assertion and which, if asserted, would have a reasonable possibility of an unfavourable outcome;",
        "Whether there are any other matters which you consider should be brought to our attention relating to the company's legal affairs;",
        "Details of any amounts owed to you by the company for services rendered during the period, including unbilled fees to date.",
    ]
    for i, item in enumerate(items, 1):
        add_para(doc, f"{i}. {item}", indent=True)

    add_para(doc, f"This request is made with the knowledge and consent of the management of {CLIENT}, who have authorised you to provide the information requested directly to us.")
    add_para(doc, "A stamped, self-addressed envelope is enclosed for your convenience. We would appreciate your response at your earliest convenience.")

    add_signature_block(doc, "[Partner Name]", "Audit Partner", AUDITOR)

    doc.add_paragraph()
    add_para(doc, "AUTHORITY TO DISCLOSE", bold=True)
    add_para(doc, f"We, {CLIENT}, hereby authorise our legal advisors to disclose to our auditors, {AUDITOR}, the information requested above.")
    doc.add_paragraph()
    doc.add_paragraph("____________________________")
    add_para(doc, DIRECTOR, bold=True)
    doc.add_paragraph(f"Director, {CLIENT}")
    doc.add_paragraph(f"Date: {CURRENT_DATE}")

    save(doc, "T6_Legal_Confirmation.docx")


# ── T7: Directors' Declaration (Companies Act 2016 S251(1)) ────────────────

def gen_t7():
    doc = new_doc()
    add_client_letterhead(doc)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("STATUTORY DECLARATION")
    run.bold = True
    run.font.size = Pt(14)

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = p2.add_run("Pursuant to Section 251(1)(b) of the Companies Act 2016")
    run2.font.size = Pt(10)
    run2.italic = True
    doc.add_paragraph()

    add_para(doc, f"I, {DIRECTOR.upper()}, being the director primarily responsible for the financial management of {CLIENT}, do solemnly and sincerely declare that the financial statements set out on pages [  ] to [  ] are in my opinion correct, and I make this solemn declaration conscientiously believing the same to be true and by virtue of the provisions of the Statutory Declarations Act, 1960.")
    doc.add_paragraph()
    add_para(doc, f"Subscribed and solemnly declared by the abovenamed {DIRECTOR.upper()} at [Place] in the State of Johor on this [  ] day of [  ] 2025.")
    doc.add_paragraph()
    doc.add_paragraph()
    doc.add_paragraph("____________________________")
    add_para(doc, DIRECTOR.upper(), bold=True)
    doc.add_paragraph()
    doc.add_paragraph()
    doc.add_paragraph("Before me,")
    doc.add_paragraph()
    doc.add_paragraph()
    doc.add_paragraph("____________________________")
    doc.add_paragraph("Commissioner for Oaths")

    save(doc, "T7_Directors_Declaration.docx")


# ── T8: Statement by Directors (Companies Act 2016 S251(1)(a)) ─────────────

def gen_t8():
    doc = new_doc()
    add_client_letterhead(doc)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("STATEMENT BY DIRECTORS")
    run.bold = True
    run.font.size = Pt(14)

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = p2.add_run("Pursuant to Section 251(2) of the Companies Act 2016")
    run2.font.size = Pt(10)
    run2.italic = True
    doc.add_paragraph()

    add_para(doc, f"We, the undersigned, being directors of {CLIENT}, do hereby state that, in the opinion of the directors:")
    doc.add_paragraph()
    add_para(doc, f"(a) the financial statements set out on pages [  ] to [  ] are drawn up in accordance with the Malaysian Private Entities Reporting Standard and the Companies Act 2016 so as to give a true and fair view of the financial position of the Company as at {FYE} and of its financial performance and cash flows for the financial year then ended; and", indent=True)
    doc.add_paragraph()
    add_para(doc, "(b) at the date of this statement, there are reasonable grounds to believe that the Company will be able to pay its debts as and when they fall due.", indent=True)
    doc.add_paragraph()
    add_para(doc, f"Signed on behalf of the Board of Directors in accordance with a resolution of the directors dated [  ].")
    doc.add_paragraph()
    doc.add_paragraph()

    # Two signature blocks side by side
    table = doc.add_table(rows=3, cols=2)
    table.cell(0, 0).text = "____________________________"
    table.cell(1, 0).text = DIRECTOR.upper()
    for run in table.cell(1, 0).paragraphs[0].runs:
        run.bold = True
    table.cell(2, 0).text = "Director"
    table.cell(0, 1).text = "____________________________"
    table.cell(1, 1).text = "[Second Director Name]"
    table.cell(2, 1).text = "Director"

    doc.add_paragraph()
    doc.add_paragraph(f"Date: {CURRENT_DATE}")

    save(doc, "T8_Statement_By_Directors.docx")


# ── T9: Audit Report (with Going Concern Material Uncertainty) ─────────────

def gen_t9():
    doc = new_doc()
    add_letterhead(doc)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("INDEPENDENT AUDITORS' REPORT")
    run.bold = True
    run.font.size = Pt(14)

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = p2.add_run(f"TO THE MEMBERS OF {CLIENT.upper()}")
    run2.bold = True
    run2.font.size = Pt(12)

    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run3 = p3.add_run(f"(Registration No. {REG_NO})")
    run3.font.size = Pt(10)
    p4 = doc.add_paragraph()
    p4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run4 = p4.add_run("(Incorporated in Malaysia)")
    run4.font.size = Pt(10)
    doc.add_paragraph()

    add_para(doc, "Report on the Audit of the Financial Statements", bold=True)
    doc.add_paragraph()

    add_para(doc, "Opinion", bold=True)
    add_para(doc, f"We have audited the financial statements of {CLIENT}, which comprise the statement of financial position as at {FYE}, and the statement of comprehensive income, statement of changes in equity and statement of cash flows for the financial year then ended, and notes to the financial statements, including a summary of significant accounting policies, as set out on pages [  ] to [  ].")
    add_para(doc, f"In our opinion, the accompanying financial statements give a true and fair view of the financial position of the Company as at {FYE}, and of its financial performance and its cash flows for the financial year then ended in accordance with the Malaysian Private Entities Reporting Standard and the requirements of the Companies Act 2016 in Malaysia.")
    doc.add_paragraph()

    add_para(doc, "Material Uncertainty Related to Going Concern", bold=True)
    add_para(doc, f"We draw attention to Note [  ] in the financial statements, which indicates that the Company incurred a net loss of RM [  ] during the financial year ended {FYE} and, as of that date, the Company's current liabilities exceeded its current assets by RM [  ]. As stated in Note [  ], these events or conditions, along with other matters as set forth in Note [  ], indicate that a material uncertainty exists that may cast significant doubt on the Company's ability to continue as a going concern.")
    add_para(doc, f"The directors of the Company have received a letter of financial support from {HOLDING_CO}, the holding company, confirming that it will provide continuing financial support to the Company to enable it to continue as a going concern and to meet its obligations as and when they fall due for at least twelve months from the date of approval of these financial statements.")
    add_para(doc, "Our opinion is not modified in respect of this matter.")
    doc.add_paragraph()

    add_para(doc, "Basis for Opinion", bold=True)
    add_para(doc, "We conducted our audit in accordance with approved standards on auditing in Malaysia and International Standards on Auditing (ISAs). Our responsibilities under those standards are further described in the Auditors' Responsibilities for the Audit of the Financial Statements section of our report.")
    add_para(doc, "We are independent of the Company in accordance with the By-Laws (on Professional Ethics, Conduct and Practice) of the Malaysian Institute of Accountants and the International Ethics Standards Board for Accountants' International Code of Ethics for Professional Accountants (including International Independence Standards), and we have fulfilled our other ethical responsibilities in accordance with these requirements.")
    add_para(doc, "We believe that the audit evidence we have obtained is sufficient and appropriate to provide a basis for our opinion.")
    doc.add_paragraph()

    add_para(doc, "Responsibilities of the Directors for the Financial Statements", bold=True)
    add_para(doc, "The directors of the Company are responsible for the preparation of financial statements of the Company that give a true and fair view in accordance with MPERS and the requirements of the Companies Act 2016 in Malaysia. The directors are also responsible for such internal control as the directors determine is necessary to enable the preparation of financial statements that are free from material misstatement, whether due to fraud or error.")
    add_para(doc, "In preparing the financial statements, the directors are responsible for assessing the Company's ability to continue as a going concern, disclosing, as applicable, matters related to going concern and using the going concern basis of accounting unless the directors either intend to liquidate the Company or to cease operations, or have no realistic alternative but to do so.")
    doc.add_paragraph()

    add_para(doc, "Auditors' Responsibilities for the Audit of the Financial Statements", bold=True)
    add_para(doc, "Our objectives are to obtain reasonable assurance about whether the financial statements as a whole are free from material misstatement, whether due to fraud or error, and to issue an auditors' report that includes our opinion. Reasonable assurance is a high level of assurance, but is not a guarantee that an audit conducted in accordance with approved standards on auditing in Malaysia and ISAs will always detect a material misstatement when it exists.")
    add_para(doc, "Misstatements can arise from fraud or error and are considered material if, individually or in the aggregate, they could reasonably be expected to influence the economic decisions of users taken on the basis of these financial statements.")
    add_para(doc, "As part of an audit in accordance with approved standards on auditing in Malaysia and ISAs, we exercise professional judgement and maintain professional scepticism throughout the audit. We also:")
    items = [
        "Identify and assess the risks of material misstatement of the financial statements, whether due to fraud or error, design and perform audit procedures responsive to those risks, and obtain audit evidence that is sufficient and appropriate to provide a basis for our opinion.",
        "Obtain an understanding of internal control relevant to the audit in order to design audit procedures that are appropriate in the circumstances, but not for the purpose of expressing an opinion on the effectiveness of the Company's internal control.",
        "Evaluate the appropriateness of accounting policies used and the reasonableness of accounting estimates and related disclosures made by the directors.",
        "Conclude on the appropriateness of the directors' use of the going concern basis of accounting and, based on the audit evidence obtained, whether a material uncertainty exists related to events or conditions that may cast significant doubt on the Company's ability to continue as a going concern.",
        "Evaluate the overall presentation, structure and content of the financial statements, including the disclosures, and whether the financial statements represent the underlying transactions and events in a manner that achieves fair presentation.",
    ]
    for item in items:
        add_para(doc, f"- {item}", indent=True)

    add_para(doc, "We communicate with the directors regarding, among other matters, the planned scope and timing of the audit and significant audit findings, including any significant deficiencies in internal control that we identify during our audit.")
    doc.add_paragraph()

    add_para(doc, "Other Matters", bold=True)
    add_para(doc, "This report is made solely to the members of the Company, as a body, in accordance with Section 266 of the Companies Act 2016 in Malaysia and for no other purpose. We do not assume responsibility to any other person for the content of this report.")
    doc.add_paragraph()
    doc.add_paragraph()

    doc.add_paragraph(AUDITOR.upper())
    doc.add_paragraph("[AF Number]")
    doc.add_paragraph("Chartered Accountants")
    doc.add_paragraph()
    doc.add_paragraph("[Partner Name]")
    doc.add_paragraph("[Approval Number]")
    doc.add_paragraph("Chartered Accountant")
    doc.add_paragraph()
    doc.add_paragraph(f"Date: {CURRENT_DATE}")
    doc.add_paragraph("[City, State]")

    save(doc, "T9_Audit_Report.docx")


# ── T10: Financial Support Letter (CRITICAL for Going Concern) ─────────────

def gen_t10():
    doc = new_doc()
    # Holding company letterhead
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(HOLDING_CO)
    run.bold = True
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor(0, 51, 102)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = p2.add_run("[Address of ABC Holding Co, Ltd]")
    run2.font.size = Pt(9)
    run2.font.color.rgb = RGBColor(100, 100, 100)
    doc.add_paragraph()

    add_ref_date(doc, f"FSL/{CLIENT}/{FYE_SHORT}")
    add_addressee(doc, "The Board of Directors", "", CLIENT,
                  "No.1, Jalan Eko Botani 2/12,\nTaman Eko Botani,\nJohor")

    add_subject(doc, f"LETTER OF FINANCIAL SUPPORT — {CLIENT.upper()}")

    add_para(doc, "Dear Sirs,")
    add_para(doc, f"We refer to the financial statements of {CLIENT} (\"the Company\") for the financial year ended {FYE}.")
    add_para(doc, f"We are aware that the Company has incurred losses and that its current liabilities may exceed its current assets. We understand that these conditions may cast significant doubt on the Company's ability to continue as a going concern.")
    doc.add_paragraph()

    add_para(doc, f"We, {HOLDING_CO}, as the holding company of {CLIENT}, hereby confirm and undertake the following:", bold=True)
    doc.add_paragraph()

    items = [
        f"We shall provide continuing financial support to {CLIENT} to enable it to meet its obligations as and when they fall due for a period of at least twelve (12) months from the date of approval of the financial statements for the financial year ended {FYE};",
        f"We shall not demand repayment of any amounts owing by {CLIENT} to us if such repayment would cause the Company to be unable to pay its other debts as and when they fall due;",
        f"We shall provide such additional financial assistance as may be necessary to enable {CLIENT} to continue to operate as a going concern;",
        "This letter of financial support is irrevocable and shall remain in force until such time as the Company is able to meet its obligations from its own resources without our support;",
        "This undertaking is given for the benefit of the Company, its directors, its creditors and its auditors.",
    ]
    for i, item in enumerate(items, 1):
        add_para(doc, f"{i}. {item}", indent=True)

    doc.add_paragraph()
    add_para(doc, f"We confirm that {HOLDING_CO} has adequate financial resources to honour this undertaking and that we are not aware of any circumstances which would prevent us from fulfilling our obligations under this letter.")
    add_para(doc, "This letter may be relied upon by the Company, its directors and its auditors in connection with the preparation and audit of the financial statements of the Company.")

    add_signature_block(doc, "[Director Name]", "Director", HOLDING_CO)
    doc.add_paragraph(f"Date: {CURRENT_DATE}")
    doc.add_paragraph()
    doc.add_paragraph()
    doc.add_paragraph("Witnessed by:")
    doc.add_paragraph()
    doc.add_paragraph("____________________________")
    doc.add_paragraph("[Witness Name]")
    doc.add_paragraph("[Designation]")

    save(doc, "T10_Financial_Support_Letter.docx")


# ── T11: Tax Computation Template ──────────────────────────────────────────

def gen_t11():
    doc = new_doc()
    add_client_letterhead(doc)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("TAX COMPUTATION")
    run.bold = True
    run.font.size = Pt(14)

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = p2.add_run(f"For the Financial Year Ended {FYE}")
    run2.font.size = Pt(11)
    doc.add_paragraph()

    add_para(doc, f"Tax Agent: {TAX_AGENT}", bold=True)
    add_para(doc, f"Year of Assessment: 2025")
    add_para(doc, f"Basis Period: 1 June 2024 to {FYE}")
    doc.add_paragraph()

    headers = ["", "Note", "RM", "RM"]
    rows = [
        ["Profit/(Loss) before taxation per financial statements", "", "", "[Amount]"],
        ["", "", "", ""],
        ["Add: Non-allowable expenses", "", "", ""],
        ["  Depreciation", "1", "[Amount]", ""],
        ["  Entertainment", "2", "[Amount]", ""],
        ["  Donation (non-approved)", "3", "[Amount]", ""],
        ["  Penalties and fines", "4", "[Amount]", ""],
        ["  Private expenses", "5", "[Amount]", ""],
        ["  General provisions", "6", "[Amount]", ""],
        ["  Other non-allowable expenses", "7", "[Amount]", ""],
        ["Total non-allowable expenses", "", "", "[Amount]"],
        ["", "", "", ""],
        ["Less: Non-taxable income", "", "", ""],
        ["  Dividend income (single-tier)", "8", "[Amount]", ""],
        ["  Other exempt income", "9", "[Amount]", ""],
        ["Total non-taxable income", "", "", "([Amount])"],
        ["", "", "", ""],
        ["Adjusted income/(loss)", "", "", "[Amount]"],
        ["", "", "", ""],
        ["Less: Capital allowances (Schedule 3, ITA 1967)", "", "", ""],
        ["  Current year capital allowances", "10", "[Amount]", ""],
        ["  Balancing allowance", "11", "[Amount]", ""],
        ["Add: Balancing charge", "12", "[Amount]", ""],
        ["Total capital allowances", "", "", "([Amount])"],
        ["", "", "", ""],
        ["Statutory income from business", "", "", "[Amount]"],
        ["Add: Other sources of income", "", "", "[Amount]"],
        ["Aggregate income", "", "", "[Amount]"],
        ["Less: Approved donations (S44(6))", "", "", "([Amount])"],
        ["Total / Chargeable income", "", "", "[Amount]"],
        ["", "", "", ""],
        ["Tax payable @ 24%", "", "", "[Amount]"],
        ["Less: Tax rebate (if chargeable income <= RM 600,000)", "", "", "([Amount])"],
        ["Tax payable", "", "", "[Amount]"],
        ["Less: Instalment payments (CP204)", "", "", "([Amount])"],
        ["Tax payable / (refundable)", "", "", "[Amount]"],
    ]
    add_table(doc, headers, rows)

    add_para(doc, "Notes:", bold=True)
    add_para(doc, "1. Depreciation per accounts is added back as it is not deductible for tax purposes. Capital allowances are claimed instead under Schedule 3 of the Income Tax Act 1967.")
    add_para(doc, "2. Entertainment expenses — 50% disallowance applies unless falling within the exceptions under the Income Tax Act 1967.")
    add_para(doc, "3. Donations to non-approved institutions are disallowed under S44 of the Income Tax Act 1967.")

    doc.add_paragraph()
    add_para(doc, f"Prepared by: {TAX_AGENT}")
    doc.add_paragraph(f"Date: {CURRENT_DATE}")

    save(doc, "T11_Tax_Computation.docx")


# ── T12: Capital Allowance Schedule ────────────────────────────────────────

def gen_t12():
    doc = new_doc()
    add_client_letterhead(doc)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("CAPITAL ALLOWANCE SCHEDULE")
    run.bold = True
    run.font.size = Pt(14)

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = p2.add_run(f"For the Financial Year Ended {FYE}")
    run2.font.size = Pt(11)

    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run3 = p3.add_run("(Schedule 3, Income Tax Act 1967)")
    run3.font.size = Pt(10)
    run3.italic = True
    doc.add_paragraph()

    headers = ["Asset Class", "Rate IA (%)", "Rate AA (%)", "Cost (RM)", "IA (RM)", "AA B/F (RM)", "AA C/Y (RM)", "Total AA (RM)", "Residual Exp (RM)"]
    rows = [
        ["Motor Vehicles", "20", "20", "", "", "", "", "", ""],
        ["Plant & Machinery", "20", "14", "", "", "", "", "", ""],
        ["Office Equipment", "20", "10", "", "", "", "", "", ""],
        ["Furniture & Fittings", "20", "10", "", "", "", "", "", ""],
        ["Computer & Software", "20", "20", "", "", "", "", "", ""],
        ["Renovation (S/S)", "—", "—", "", "", "", "", "", ""],
        ["", "", "", "", "", "", "", "", ""],
        ["TOTAL", "", "", "", "", "", "", "", ""],
    ]
    add_table(doc, headers, rows)

    doc.add_paragraph()
    add_para(doc, "Summary of Capital Allowances Claimed:", bold=True)
    doc.add_paragraph()

    headers2 = ["Description", "RM"]
    rows2 = [
        ["Initial allowance (IA) — current year additions", ""],
        ["Annual allowance (AA) — current year", ""],
        ["Balancing allowance", ""],
        ["Less: Balancing charge", ""],
        ["Total capital allowances claimed", ""],
        ["Capital allowances carried forward (if restricted)", ""],
    ]
    add_table(doc, headers2, rows2)

    add_para(doc, "Notes:", bold=True)
    add_para(doc, "IA = Initial Allowance (claimed in the year the asset is first used)")
    add_para(doc, "AA = Annual Allowance (claimed each year the asset is in use)")
    add_para(doc, "Capital allowances are restricted to 70% of adjusted income for the year (excess carried forward) — applicable if the company has adjusted income.")
    add_para(doc, "Small value assets (cost not exceeding RM2,000 each, total up to RM20,000 per YA) may claim 100% capital allowance.")

    doc.add_paragraph()
    add_para(doc, f"Prepared by: {TAX_AGENT}")
    doc.add_paragraph(f"Date: {CURRENT_DATE}")

    save(doc, "T12_Capital_Allowance.docx")


# ── T13: SSM Confirmation ─────────────────────────────────────────────────

def gen_t13():
    doc = new_doc()
    add_letterhead(doc)
    add_ref_date(doc, f"SSM/{CLIENT}/{FYE_SHORT}")
    add_addressee(doc, "Suruhanjaya Syarikat Malaysia (SSM)", "",
                  "Companies Commission of Malaysia",
                  "Menara SSM @ Sentral\nNo. 7, Jalan Stesen Sentral 5\nKuala Lumpur Sentral\n50623 Kuala Lumpur")
    add_subject(doc, f"COMPANY SEARCH REQUEST — {CLIENT.upper()} (REGISTRATION NO. {REG_NO})")

    add_para(doc, "Dear Sir/Madam,")
    add_para(doc, f"We wish to conduct a company search on {CLIENT} (Registration No. {REG_NO}) in connection with our statutory audit of the Company's financial statements for the financial year ended {FYE}.")

    add_para(doc, "We request the following information:", bold=True)
    items = [
        "Company profile (Form 9 / Section 14)",
        "Register of directors, managers and secretaries (Section 68)",
        "Register of members / shareholders",
        "Details of charges registered against the Company (if any)",
        "Annual returns filed",
        "Financial statements lodged with SSM",
        "Any winding-up petitions or striking-off actions",
        "Any changes in registered address, directors, or share capital during the period",
    ]
    for i, item in enumerate(items, 1):
        add_para(doc, f"{i}. {item}", indent=True)

    add_para(doc, "We enclose the prescribed fee for this search. Please provide the information at your earliest convenience.")

    add_signature_block(doc, "[Partner Name]", "Audit Partner", AUDITOR)
    save(doc, "T13_SSM_Confirmation.docx")


# ── T14: Director Circular Resolution ──────────────────────────────────────

def gen_t14():
    doc = new_doc()
    add_client_letterhead(doc)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("DIRECTORS' CIRCULAR RESOLUTION")
    run.bold = True
    run.font.size = Pt(14)

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = p2.add_run(f"(Pursuant to Section 289 of the Companies Act 2016)")
    run2.font.size = Pt(10)
    run2.italic = True
    doc.add_paragraph()

    add_para(doc, f"We, the undersigned, being all the directors of {CLIENT} (Registration No. {REG_NO}), hereby resolve as follows:")
    doc.add_paragraph()

    add_para(doc, "RESOLUTION 1: APPROVAL OF FINANCIAL STATEMENTS", bold=True)
    add_para(doc, f"THAT the financial statements of the Company for the financial year ended {FYE}, together with the Directors' Report and the Statement by Directors, a copy of which is annexed hereto, be and are hereby approved.", indent=True)
    doc.add_paragraph()

    add_para(doc, "RESOLUTION 2: AUTHORISATION TO SIGN", bold=True)
    add_para(doc, f"THAT {DIRECTOR.upper()} and [Second Director Name] be and are hereby authorised to sign the Statement by Directors, the Directors' Report and the financial statements on behalf of the Board of Directors.", indent=True)
    doc.add_paragraph()

    add_para(doc, "RESOLUTION 3: STATUTORY DECLARATION", bold=True)
    add_para(doc, f"THAT {DIRECTOR.upper()}, being the director primarily responsible for the financial management of the Company, be and is hereby authorised to make the Statutory Declaration pursuant to Section 251(1)(b) of the Companies Act 2016.", indent=True)
    doc.add_paragraph()

    add_para(doc, "RESOLUTION 4: MANAGEMENT REPRESENTATION LETTER", bold=True)
    add_para(doc, f"THAT {DIRECTOR.upper()} be and is hereby authorised to sign the Management Representation Letter addressed to the auditors, {AUDITOR}, in connection with the audit of the financial statements of the Company for the financial year ended {FYE}.", indent=True)
    doc.add_paragraph()

    add_para(doc, "RESOLUTION 5: AUDITORS' REMUNERATION", bold=True)
    add_para(doc, f"THAT the audit fees payable to {AUDITOR} for the statutory audit of the Company for the financial year ended {FYE} be fixed at RM [  ] and the same is hereby approved.", indent=True)
    doc.add_paragraph()

    add_para(doc, "This resolution shall be as valid and effectual as if it had been passed at a meeting of the Board of Directors duly convened and held.", bold=True)
    doc.add_paragraph()
    doc.add_paragraph()

    doc.add_paragraph("____________________________")
    add_para(doc, DIRECTOR.upper(), bold=True)
    doc.add_paragraph("Director")
    doc.add_paragraph()
    doc.add_paragraph()
    doc.add_paragraph("____________________________")
    doc.add_paragraph("[Second Director Name]")
    doc.add_paragraph("Director")
    doc.add_paragraph()
    doc.add_paragraph(f"Date: {CURRENT_DATE}")

    save(doc, "T14_Director_Circular_Resolution.docx")


# ── T15: Management Letter ─────────────────────────────────────────────────

def gen_t15():
    doc = new_doc()
    add_letterhead(doc)
    add_ref_date(doc, f"ML/{CLIENT}/{FYE_SHORT}")
    add_addressee(doc, "The Board of Directors", "", CLIENT,
                  "No.1, Jalan Eko Botani 2/12,\nTaman Eko Botani,\nJohor")
    add_subject(doc, f"MANAGEMENT LETTER — AUDIT FOR THE FINANCIAL YEAR ENDED {FYE.upper()}")

    add_para(doc, "Dear Sirs,")
    add_para(doc, f"In connection with our statutory audit of the financial statements of {CLIENT} for the financial year ended {FYE}, we wish to bring to your attention certain matters that came to our notice during the course of our audit. These matters are not exhaustive of all possible improvements but are those which we consider to be of sufficient importance to merit being reported to you.")
    add_para(doc, "The matters reported below do not affect our audit opinion on the financial statements.")
    doc.add_paragraph()

    # Finding 1
    add_para(doc, "1. GOING CONCERN", bold=True)
    add_para(doc, "Observation:", bold=True)
    add_para(doc, f"The Company has incurred losses during the financial year and its current liabilities exceeded its current assets as at {FYE}. These conditions indicate the existence of a material uncertainty that may cast significant doubt on the Company's ability to continue as a going concern.", indent=True)
    add_para(doc, "Risk:", bold=True)
    add_para(doc, "If the holding company is unable or unwilling to continue providing financial support, the Company may not be able to realise its assets and discharge its liabilities in the normal course of business.", indent=True)
    add_para(doc, "Recommendation:", bold=True)
    add_para(doc, "We recommend that management: (a) develop a detailed business plan to achieve profitability; (b) monitor cash flows closely; (c) obtain a formal written letter of financial support from the holding company on an annual basis; and (d) explore other sources of revenue or cost reduction measures.", indent=True)
    add_para(doc, "Management Response:", bold=True)
    add_para(doc, "[To be completed by management]", indent=True)
    doc.add_paragraph()

    # Finding 2
    add_para(doc, "2. INTERNAL CONTROLS OVER FINANCIAL REPORTING", bold=True)
    add_para(doc, "Observation:", bold=True)
    add_para(doc, "During our audit, we noted areas where internal controls could be strengthened, particularly in relation to segregation of duties, authorisation of transactions, and documentation of key accounting judgments.", indent=True)
    add_para(doc, "Risk:", bold=True)
    add_para(doc, "Inadequate internal controls increase the risk of errors and irregularities in the financial statements and may result in misappropriation of assets.", indent=True)
    add_para(doc, "Recommendation:", bold=True)
    add_para(doc, "We recommend that the Company: (a) establish formal written policies and procedures for key business processes; (b) implement proper segregation of duties where possible; (c) maintain adequate documentation for all transactions; and (d) conduct periodic reviews of internal controls.", indent=True)
    add_para(doc, "Management Response:", bold=True)
    add_para(doc, "[To be completed by management]", indent=True)
    doc.add_paragraph()

    # Finding 3
    add_para(doc, "3. RELATED PARTY TRANSACTIONS", bold=True)
    add_para(doc, "Observation:", bold=True)
    add_para(doc, f"The Company has significant balances and transactions with related parties, including {HOLDING_CO} and {RELATED_CO}. Formal agreements or transfer pricing documentation may not be in place for all such transactions.", indent=True)
    add_para(doc, "Risk:", bold=True)
    add_para(doc, "Absence of formal agreements may result in disputes and may also expose the Company to tax risks under the transfer pricing provisions of the Income Tax Act 1967.", indent=True)
    add_para(doc, "Recommendation:", bold=True)
    add_para(doc, "We recommend that the Company: (a) execute formal agreements for all related party transactions; (b) ensure transactions are conducted at arm's length; and (c) prepare transfer pricing documentation as required under the Income Tax (Transfer Pricing) Rules 2012.", indent=True)
    add_para(doc, "Management Response:", bold=True)
    add_para(doc, "[To be completed by management]", indent=True)
    doc.add_paragraph()

    # Finding 4
    add_para(doc, "4. TAX COMPLIANCE", bold=True)
    add_para(doc, "Observation:", bold=True)
    add_para(doc, "We recommend that the Company ensure timely submission of all tax returns and compliance with statutory deadlines to avoid penalties.", indent=True)
    add_para(doc, "Recommendation:", bold=True)
    add_para(doc, "Management should work closely with the tax agent to ensure: (a) timely filing of tax returns; (b) proper documentation of all tax positions; and (c) adequate provision for tax liabilities.", indent=True)
    add_para(doc, "Management Response:", bold=True)
    add_para(doc, "[To be completed by management]", indent=True)
    doc.add_paragraph()

    add_para(doc, "We would be pleased to discuss any of the above matters with you in further detail at your convenience. We would appreciate receiving your written responses to the above observations for inclusion in our audit file.")
    add_para(doc, "This letter has been prepared solely for the use of the Board of Directors and management of the Company and should not be distributed to other parties without our prior written consent.")

    add_signature_block(doc, "[Partner Name]", "Audit Partner", AUDITOR)
    save(doc, "T15_Management_Letter.docx")


# ── T16: Subsequent Events Inquiry Letter (ISA 560) ───────────────────────

def gen_t16():
    doc = new_doc()
    add_letterhead(doc)
    add_ref_date(doc, f"SE/{CLIENT}/{FYE_SHORT}")
    add_addressee(doc, DIRECTOR, "Director", CLIENT,
                  "No.1, Jalan Eko Botani 2/12,\nTaman Eko Botani,\nJohor")
    add_subject(doc, f"INQUIRY REGARDING SUBSEQUENT EVENTS — {CLIENT.upper()} FOR THE FINANCIAL YEAR ENDED {FYE.upper()}")

    add_para(doc, "Dear Sir,")
    add_para(doc, f"In connection with our audit of the financial statements of {CLIENT} for the financial year ended {FYE}, we are required by International Standard on Auditing (ISA) 560 \"Subsequent Events\" to perform certain procedures covering the period from {FYE} to the date of our auditors' report.")
    add_para(doc, "We would be grateful if you could provide us with information regarding the following matters that have occurred or become known to you since the financial year end:")
    doc.add_paragraph()

    items = [
        "Have there been any significant changes in the Company's business activities, operations, or financial position since the year end?",
        "Have any assets been impaired, written down, or written off since the year end?",
        "Have there been any significant commitments or contingent liabilities that have arisen since the year end?",
        "Have any unusual or significant transactions been entered into since the year end?",
        "Have there been any changes in share capital, reserves, or long-term borrowings since the year end?",
        "Have there been any sales or acquisitions of significant assets (including property, plant and equipment, and investments) since the year end?",
        "Have there been any significant changes in related party balances or transactions since the year end?",
        "Has the Company received any legal claims, lawsuits, or regulatory actions since the year end?",
        "Have there been any changes to the Company's insurance coverage since the year end?",
        "Have there been any issues regarding the Company's ability to continue as a going concern that have arisen since the year end?",
        f"Has the letter of financial support from {HOLDING_CO} been maintained and is there any indication that the holding company may not be able to honour its commitment?",
        "Have there been any changes in directors, key management personnel, or company secretary since the year end?",
        "Have there been any changes in the Company's accounting policies or methods since the year end?",
        "Are there any other events or developments that you believe should be brought to our attention?",
    ]
    for i, item in enumerate(items, 1):
        add_para(doc, f"{i}. {item}", indent=True)

    doc.add_paragraph()
    add_para(doc, "Please provide your responses below or on a separate sheet. Where the answer to any question is 'Yes', please provide full details.")
    doc.add_paragraph()

    # Response section
    headers = ["No.", "Response (Yes/No)", "Details (if Yes)"]
    rows = [[str(i), "", ""] for i in range(1, 15)]
    add_table(doc, headers, rows)

    add_para(doc, "We would appreciate your prompt response to enable us to complete our audit procedures.")

    add_signature_block(doc, "[Partner Name]", "Audit Partner", AUDITOR)

    doc.add_paragraph()
    add_para(doc, "ACKNOWLEDGEMENT BY DIRECTOR", bold=True)
    doc.add_paragraph()
    add_para(doc, "I confirm that the above responses are complete and accurate to the best of my knowledge.")
    doc.add_paragraph()
    doc.add_paragraph("____________________________")
    add_para(doc, DIRECTOR, bold=True)
    doc.add_paragraph(f"Director, {CLIENT}")
    doc.add_paragraph(f"Date: {CURRENT_DATE}")

    save(doc, "T16_Subsequent_Events_Inquiry.docx")


# ── Main ───────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print(f"Generating T1–T16 templates into: {OUTPUT_DIR}\n")

    generators = [
        gen_t1, gen_t2, gen_t3, gen_t4, gen_t5, gen_t6,
        gen_t7, gen_t8, gen_t9, gen_t10, gen_t11, gen_t12,
        gen_t13, gen_t14, gen_t15, gen_t16,
    ]

    for gen in generators:
        gen()

    print(f"\nDone — {len(generators)} templates generated.")
