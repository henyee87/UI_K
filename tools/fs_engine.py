"""
MPERS Financial Statements Engine.
Builds a complete DOCX from an fs_data dict.

Usage:
    from tools.fs_engine import FSEngine
    engine = FSEngine(fs_data)
    engine.generate("output.docx")
"""

from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

from tools.fs_helpers import (
    create_document, add_paragraph_text, add_centered_title,
    add_section_heading, format_number, set_cell_border,
    set_subtotal_borders, set_total_borders, _clear_cell_borders,
    set_cell_text, set_cell_number, create_borderless_table,
    create_bordered_note_table, keep_table_on_one_page,
    add_page_header, add_page_number, add_fs_footer,
    add_notes_page_header, _zero_cell_spacing,
    set_column_width, set_table_fixed_layout,
)


class FSEngine:
    """Generates a complete MPERS-compliant DOCX from an fs_data dict."""

    def __init__(self, fs_data):
        self.data = fs_data
        self.co = fs_data["company"]
        self.doc = None
        self._page_counter = 0

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def generate(self, output_path):
        """Build the full document and save to *output_path*."""
        self.doc = create_document()

        self._build_cover_page()
        self._build_contents_page()
        self._build_corporate_information()
        self._build_directors_report()
        self._build_statement_by_directors()
        self._build_statutory_declaration()

        if self.data.get("compilation_report"):
            self._build_compilation_report()

        self._build_sofp()
        self._build_soci()
        self._build_soce()

        if self.data.get("socf"):
            self._build_socf()

        if self.data.get("notes"):
            self._build_notes()

        self.doc.save(output_path)
        return output_path

    # ------------------------------------------------------------------
    # Shortcuts
    # ------------------------------------------------------------------

    @property
    def _name(self):
        return self.co["name"]

    @property
    def _no(self):
        return self.co["reg_no"]

    @property
    def _fye(self):
        return self.co["fye_date"]

    @property
    def _fy_start(self):
        return self.co.get("fy_start", "")

    @property
    def _is_first_year(self):
        return self.co.get("is_first_year", False)

    @property
    def _report_date(self):
        return self.co.get("report_date", "[DATE]")

    @property
    def _place(self):
        return self.co.get("place", "[PLACE]")

    @property
    def _directors(self):
        return self.co.get("directors", [])

    @property
    def _director1(self):
        return self._directors[0] if self._directors else "[DIRECTOR A]"

    @property
    def _director2(self):
        return self._directors[1] if len(self._directors) > 1 else "[DIRECTOR B]"

    @property
    def _has_comparatives(self):
        return not self._is_first_year

    def _header(self):
        add_page_header(self.doc, self._name, self._no)

    def _page_break(self):
        self.doc.add_page_break()

    # ------------------------------------------------------------------
    # Cover Page
    # ------------------------------------------------------------------

    def _build_cover_page(self):
        doc = self.doc
        add_paragraph_text(doc, f"Registration No. {self._no}", size=11,
                           space_after=0, alignment=WD_ALIGN_PARAGRAPH.LEFT)
        # Top spacer — push company name to upper-middle of page
        for _ in range(6):
            doc.add_paragraph()

        add_centered_title(doc, self._name, bold=True, size=14, space_after=6)
        add_centered_title(doc, f"Registration No. {self._no}", bold=False,
                           size=11, space_after=6)
        add_centered_title(doc, "(Incorporated in Malaysia)", bold=False,
                           size=11, space_after=36)
        add_centered_title(doc, "REPORTS AND FINANCIAL STATEMENTS", bold=True,
                           size=12, space_after=6)
        add_centered_title(
            doc,
            f"FOR THE FINANCIAL YEAR ENDED {self._fye.upper()}",
            bold=True, size=12, space_after=72,
        )
        for _ in range(3):
            doc.add_paragraph()
        audit_label = self.co.get("audit_label", "(UNAUDITED)")
        if audit_label:
            add_centered_title(doc, audit_label, bold=True, size=12,
                               space_after=72)
        for _ in range(2):
            doc.add_paragraph()

        p = doc.add_paragraph()
        run = p.add_run(
            "These financial statements and reports of the Company were circulated on"
        )
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

        doc.add_paragraph()

        p = doc.add_paragraph()
        run = p.add_run("_____________________________")
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

        add_centered_title(doc, self._director1, bold=True, size=11,
                           space_after=3)
        add_centered_title(doc, "Company Director", bold=False, size=11)

        self._page_break()

    # ------------------------------------------------------------------
    # Contents Page
    # ------------------------------------------------------------------

    def _build_contents_page(self):
        doc = self.doc
        # Contents page keeps centered alignment for header and titles
        add_paragraph_text(doc, f"Registration No. {self._no}", size=11,
                           space_after=24, alignment=WD_ALIGN_PARAGRAPH.LEFT)
        add_centered_title(doc, self._name, bold=True, size=12, space_after=3)
        add_centered_title(doc, "(Incorporated in Malaysia)", bold=False,
                           size=11, space_after=24)
        add_centered_title(doc, "REPORTS AND FINANCIAL STATEMENTS", bold=True,
                           size=11, space_after=3)
        add_centered_title(
            doc,
            f"FOR THE FINANCIAL YEAR ENDED {self._fye.upper()}",
            bold=True, size=11, space_after=36,
        )

        contents = self.data.get("contents", [])
        if not contents:
            contents = self._default_contents()

        table = create_borderless_table(doc, len(contents), 2)
        for i, (item, page) in enumerate(contents):
            set_cell_text(table.rows[i].cells[0], item, bold=(i == 0))
            set_cell_text(table.rows[i].cells[1], page, bold=(i == 0),
                          alignment=WD_ALIGN_PARAGRAPH.RIGHT)

        self._page_break()

    def _default_contents(self):
        """Generate a default contents list based on what sections exist."""
        items = [
            ("Contents", "Page"),
            ("", ""),
            ("Corporate Information", "I"),
            ("", ""),
            ("Directors' Report", "1 - 4"),
            ("", ""),
            ("Statement by Directors", "5"),
            ("", ""),
            ("Statutory Declaration", "5"),
            ("", ""),
        ]
        if self.data.get("compilation_report"):
            items += [("Accountants' Compilation Report", "6"), ("", "")]
        items += [
            ("Statement of Financial Position", ""),
            ("", ""),
            ("Statement of Comprehensive Income", ""),
            ("", ""),
            ("Statement of Changes in Equity", ""),
            ("", ""),
        ]
        if self.data.get("socf"):
            items += [("Statement of Cash Flows", ""), ("", "")]
        items += [("Notes to the Financial Statements", "")]
        return items

    # ------------------------------------------------------------------
    # Corporate Information
    # ------------------------------------------------------------------

    def _build_corporate_information(self):
        doc = self.doc
        self._header()
        add_section_heading(doc, "CORPORATE INFORMATION", space_before=0)
        doc.add_paragraph()

        corp_rows = []
        # Directors
        for i, d in enumerate(self._directors):
            label = "Board of Directors" if i == 0 else ""
            colon = ":" if i == 0 else ""
            corp_rows.append((label, colon, d))
        corp_rows.append(("", "", ""))

        corp_rows.append(("Secretary", ":", self.co.get("secretary", "[SECRETARY]")))
        corp_rows.append(("", "", ""))
        corp_rows.append(("Registered Office", ":", self.co.get("registered_office", "[REGISTERED OFFICE]")))
        corp_rows.append(("", "", ""))

        biz_label = self.co.get("business_address_label", "Principal Place of Business")
        corp_rows.append((biz_label, ":", self.co.get("business_address", "[BUSINESS ADDRESS]")))
        corp_rows.append(("", "", ""))
        corp_rows.append(("Principal Activities", ":", self.co.get("principal_activities", "[PRINCIPAL ACTIVITIES]")))

        table = create_borderless_table(doc, len(corp_rows), 3)
        for i, (label, colon, value) in enumerate(corp_rows):
            set_cell_text(table.rows[i].cells[0], label, bold=bool(label))
            set_cell_text(table.rows[i].cells[1], colon)
            set_cell_text(table.rows[i].cells[2], value)

        add_page_number(doc, "I", spacer_lines=10)
        self._page_break()

    # ------------------------------------------------------------------
    # Directors' Report
    # ------------------------------------------------------------------

    def _build_directors_report(self):
        dr = self.data.get("directors_report", {})
        pages = dr.get("pages", [])
        if pages:
            # Custom pages supplied by data dict
            for page_num, page_data in enumerate(pages, 1):
                self._build_dr_page(page_data, page_num)
            return

        # Default 4-page Directors' Report
        self._build_dr_default()

    def _build_dr_default(self):
        doc = self.doc
        dr = self.data.get("directors_report", {})

        # --- Page 1 ---
        self._header()
        add_section_heading(doc, "DIRECTORS' REPORT", space_before=0)
        doc.add_paragraph()

        add_paragraph_text(
            doc,
            f"The Directors hereby submit their report together with the "
            f"unaudited financial statements of the Company for the financial "
            f"year ended {self._fye}.",
            size=11, space_after=18,
        )

        add_section_heading(doc, "PRINCIPAL ACTIVITIES", space_before=12)
        add_paragraph_text(
            doc,
            dr.get("principal_activities_desc",
                    f"The Company is principally engaged in {self.co.get('principal_activities', '[ACTIVITIES]')}."),
            size=11, space_after=12,
        )
        add_paragraph_text(
            doc,
            "There have been no significant changes in the nature of these "
            "activities during the financial year.",
            size=11, space_after=18,
        )

        add_section_heading(doc, "FINANCIAL RESULTS", space_before=12)
        doc.add_paragraph()

        # Financial result table
        result_label = dr.get("financial_result_label",
                              "Total comprehensive income for the financial year")
        result_amount = dr.get("financial_result_amount", 0)
        fin_table = create_borderless_table(doc, 2, 2)
        set_cell_text(fin_table.rows[0].cells[1], "RM", bold=True,
                      alignment=WD_ALIGN_PARAGRAPH.RIGHT)
        set_cell_text(fin_table.rows[1].cells[0], result_label)
        set_cell_text(fin_table.rows[1].cells[1], format_number(result_amount),
                      bold=True, alignment=WD_ALIGN_PARAGRAPH.RIGHT)

        doc.add_paragraph()

        add_section_heading(doc, "DIVIDENDS", space_before=18)
        add_paragraph_text(
            doc,
            dr.get("dividends_text",
                    "No dividends have been paid or declared by the Company "
                    "since the end of the previous financial year and the "
                    "directors do not recommend any dividend for the current "
                    "financial year."),
            size=11, space_after=18,
        )

        add_section_heading(doc, "RESERVES AND PROVISIONS", space_before=12)
        add_paragraph_text(
            doc,
            dr.get("reserves_text",
                    "There were no material transfers to or from reserves or "
                    "provisions during the financial year."),
            size=11, space_after=18,
        )

        add_section_heading(doc, "ISSUES OF SHARES AND DEBENTURES",
                            space_before=12)
        add_paragraph_text(
            doc,
            dr.get("shares_text",
                    "There were no issues of shares or debentures during the "
                    "financial year."),
            size=11, space_after=18,
        )

        add_section_heading(doc, "SHARE OPTIONS", space_before=12)
        add_paragraph_text(
            doc,
            dr.get("share_options_text",
                    "There were no share options granted to any person to take "
                    "up unissued shares in the Company during the financial year."),
            size=11, space_after=18,
        )

        add_page_number(doc, "1")
        self._page_break()

        # --- Page 2 ---
        self._header()
        add_section_heading(doc, "DIRECTORS' REPORT (CONT'D)", space_before=0)
        doc.add_paragraph()

        add_section_heading(doc, "DIRECTORS", space_before=0)
        add_paragraph_text(
            doc,
            "The directors of the Company in office at any time during the "
            "financial year and since the end of the financial year up to the "
            "date of this report are:",
            size=11, space_after=12,
        )

        for director in self._directors:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.5)
            run = p.add_run(director)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(11)
            p.paragraph_format.space_after = Pt(3)

        doc.add_paragraph()

        add_section_heading(doc, "DIRECTORS' BENEFITS", space_before=12)
        add_paragraph_text(
            doc,
            "During and at the end of the financial year, no arrangements "
            "subsisted to which the Company is a party, with the object or "
            "objects of enabling directors of the Company to acquire benefits "
            "by means of the acquisition of shares in, or debentures of, the "
            "Company or any other body corporate.",
            size=11, space_after=12,
        )
        add_paragraph_text(
            doc,
            dr.get("directors_benefits_text2",
                    "Since the end of the previous financial year, no director "
                    "has received or become entitled to receive any benefit by "
                    "reason of a contract made by the Company or a related "
                    "corporation with the director or with a firm of which the "
                    "director is a member, or with a company in which the "
                    "director has a substantial financial interest."),
            size=11, space_after=18,
        )

        add_section_heading(doc, "DIRECTORS' REMUNERATIONS", space_before=12)
        add_paragraph_text(
            doc,
            dr.get("directors_rem_text",
                    "The amounts of the remuneration of the directors of the "
                    "Company during the financial year are disclosed in the "
                    "notes to the financial statements."),
            size=11, space_after=18,
        )

        add_section_heading(doc, "INDEMNITY AND INSURANCE COSTS",
                            space_before=12)
        add_paragraph_text(
            doc,
            "No indemnity was given to or insurance effected for any directors "
            "or officers of the Company.",
            size=11, space_after=18,
        )

        add_page_number(doc, "2")
        self._page_break()

        # --- Page 3 ---
        self._header()
        add_section_heading(doc, "DIRECTORS' REPORT (CONT'D)", space_before=0)
        doc.add_paragraph()

        add_section_heading(doc, "DIRECTORS' INTERESTS", space_before=0)
        add_paragraph_text(
            doc,
            "According to the register of directors' shareholdings, the "
            "interests of directors in office at the end of the financial year "
            "in the ordinary shares of the Company during the financial year "
            "are as follows:",
            size=11, space_after=12,
        )

        # Directors' interests - from data or default
        dir_interests = dr.get("directors_interests")
        if dir_interests:
            self._build_directors_interests_table(dir_interests)
        else:
            add_paragraph_text(
                doc,
                dr.get("directors_interests_text",
                        "The directors do not have any direct or indirect "
                        "interest in shares of the Company during the "
                        "financial year."),
                size=11, space_after=18,
            )

        doc.add_paragraph()

        add_section_heading(doc, "OTHER STATUTORY INFORMATION", space_before=12)
        add_paragraph_text(
            doc,
            "Before the financial statements were made out, the directors "
            "took reasonable steps:",
            size=11, space_after=12,
        )

        for item in [
            "I.\tto ascertain that action had been taken in relation to the "
            "writing-off of bad debts and the making of provision for doubtful "
            "debts and satisfied themselves that no known bad debts had been "
            "written-off and that adequate provision had been made for doubtful "
            "debts; and",
            "II.\tto ensure that any current assets which were unlikely to be "
            "realised in the ordinary course of business including the value of "
            "current assets as shown in the accounting records of the Company "
            "have been written down to an amount which the current assets might "
            "be expected so to realise.",
        ]:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            run = p.add_run(item)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(11)
            p.paragraph_format.space_after = Pt(12)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        add_paragraph_text(
            doc,
            "At the date of this report, the directors are not aware of any "
            "circumstances:",
            size=11, space_after=12,
        )

        for item in [
            "I.\twhich would render the amount written-off for bad debts or "
            "the amount of the provision for doubtful debts inadequate to any "
            "substantial extent; or",
            "II.\twhich would render the values attributed to current assets "
            "in the financial statements misleading; or",
            "III.\twhich have arisen which would render adherence to the "
            "existing method of valuation of assets or liabilities of the "
            "Company misleading or inappropriate; or",
            "IV.\tnot otherwise dealt with in this report or financial "
            "statements which would render any amount stated in the financial "
            "statements misleading.",
        ]:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            run = p.add_run(item)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(11)
            p.paragraph_format.space_after = Pt(12)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        add_page_number(doc, "3")
        self._page_break()

        # --- Page 4 ---
        self._header()
        add_section_heading(doc, "DIRECTORS' REPORT (CONT'D)", space_before=0)
        doc.add_paragraph()

        add_section_heading(doc, "OTHER STATUTORY INFORMATION (CONT'D)",
                            space_before=0)
        add_paragraph_text(
            doc,
            "At the date of this report, there does not exist:",
            size=11, space_after=12,
        )

        for item in [
            "I.\tany charge on the assets of the Company which has arisen "
            "since the end of the financial year which secures the liabilities "
            "of any other person; or",
            "II.\tany contingent liability which has arisen since the end of "
            "the financial year.",
        ]:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            run = p.add_run(item)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(11)
            p.paragraph_format.space_after = Pt(12)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        add_paragraph_text(
            doc,
            "No contingent or other liability has become enforceable or is "
            "likely to become enforceable within the period of twelve months "
            "after the end of the financial year which, in the opinion of the "
            "directors, will or may affect the ability of the Company to meet "
            "its obligations when they fall due.",
            size=11, space_after=18,
        )

        add_paragraph_text(
            doc, "In the opinion of the directors:", size=11, space_after=12,
        )

        for item in [
            "I.\tthe results of the operations of the Company during the "
            "financial year were not substantially affected by any item, "
            "transaction or event of a material and unusual nature; and",
            "II.\tthere has not arisen in the interval between the end of the "
            "financial year and the date of this report any item, transaction "
            "or event of a material and unusual nature likely to affect "
            "substantially the results of the operations of the Company for "
            "the financial year in which this report is made.",
        ]:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            run = p.add_run(item)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(11)
            p.paragraph_format.space_after = Pt(12)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        add_section_heading(doc, "AUDIT EXEMPTION", space_before=12)
        add_paragraph_text(
            doc,
            dr.get("audit_exemption_text",
                    "The Company is exempt from audit for the financial year "
                    "in accordance with the audit exemption criteria under "
                    "Section 267(2) of the Companies Act 2016."),
            size=11, space_after=24,
        )

        add_paragraph_text(
            doc,
            "Signed in accordance with a resolution of the directors.",
            size=11, space_after=36,
        )

        self._build_signature_block()

        doc.add_paragraph()
        add_paragraph_text(doc, self._place, size=11, space_after=3,
                           alignment=WD_ALIGN_PARAGRAPH.LEFT)
        add_paragraph_text(doc, f"Dated: {self._report_date}", size=11,
                           space_after=18, alignment=WD_ALIGN_PARAGRAPH.LEFT)

        add_page_number(doc, "4")
        self._page_break()

    def _build_directors_interests_table(self, interests):
        """Build directors' shareholdings table from data."""
        doc = self.doc
        headers = interests.get("headers", [])
        rows_data = interests.get("rows", [])
        num_cols = len(headers[0]) if headers else 4
        num_rows = len(headers) + len(rows_data)

        table = create_borderless_table(doc, num_rows, num_cols)
        for i, hdr_row in enumerate(headers):
            for j, val in enumerate(hdr_row):
                set_cell_text(table.rows[i].cells[j], val, bold=True,
                              alignment=WD_ALIGN_PARAGRAPH.RIGHT if j > 0
                              else WD_ALIGN_PARAGRAPH.LEFT)

        for i, data_row in enumerate(rows_data):
            row_idx = len(headers) + i
            for j, val in enumerate(data_row):
                set_cell_text(table.rows[row_idx].cells[j], val,
                              alignment=WD_ALIGN_PARAGRAPH.RIGHT if j > 0
                              else WD_ALIGN_PARAGRAPH.LEFT)

    def _build_dr_page(self, page_data, page_num):
        """Build a custom Directors' Report page from structured data."""
        doc = self.doc
        self._header()
        heading = page_data.get("heading", "DIRECTORS' REPORT")
        if page_num > 1:
            heading += " (CONT'D)"
        add_section_heading(doc, heading, space_before=0)
        doc.add_paragraph()

        for item in page_data.get("content", []):
            self._render_content_item(item)

        add_page_number(doc, str(page_num))
        self._page_break()

    # ------------------------------------------------------------------
    # Statement by Directors
    # ------------------------------------------------------------------

    def _build_statement_by_directors(self):
        doc = self.doc
        self._header()
        add_section_heading(doc, "STATEMENT BY DIRECTORS", space_before=0)
        add_paragraph_text(
            doc,
            "Pursuant to Section 251(2) of the Companies Act 2016",
            bold=True, size=11, space_after=18,
            alignment=WD_ALIGN_PARAGRAPH.LEFT,
        )

        add_paragraph_text(
            doc,
            f"In the opinion of the directors, the financial statements are "
            f"drawn up in accordance with Malaysian Private Entities Reporting "
            f"Standard (\"MPERS\") issued by the Malaysian Accounting Standards "
            f"Board (\"MASB\") and the requirements of the Companies Act 2016 "
            f"in Malaysia so as to give a true and fair view of the financial "
            f"position of the Company as of {self._fye} and of its financial "
            f"performance and cash flows for the financial year then ended.",
            size=11, space_after=18,
        )

        add_paragraph_text(
            doc,
            "Signed in accordance with a resolution of the directors.",
            size=11, space_after=30,
        )

        self._build_signature_block()

        doc.add_paragraph()
        add_paragraph_text(doc, self._place, size=11, space_after=3,
                           alignment=WD_ALIGN_PARAGRAPH.LEFT)
        add_paragraph_text(doc, f"Dated: {self._report_date}", size=11,
                           space_after=30, alignment=WD_ALIGN_PARAGRAPH.LEFT)

    # ------------------------------------------------------------------
    # Statutory Declaration
    # ------------------------------------------------------------------

    def _build_statutory_declaration(self):
        doc = self.doc

        add_section_heading(doc, "STATUTORY DECLARATION", space_before=18)
        add_paragraph_text(
            doc,
            "Pursuant to Section 251(1)(b) of the Companies Act 2016",
            bold=True, size=11, space_after=18,
            alignment=WD_ALIGN_PARAGRAPH.LEFT,
        )

        add_paragraph_text(
            doc,
            f"I, {self._director1}, the director primarily responsible for "
            f"the financial management of {self._name}, do solemnly and "
            f"sincerely declare that the financial statements are to the best "
            f"of my knowledge and belief, correct and I make this solemn "
            f"declaration conscientiously believing the same to be true, and "
            f"by virtue of the provisions of the Statutory Declarations Act, "
            f"1960.",
            size=11, space_after=18,
        )

        # Declaration table
        decl_lines = [
            ("Subscribed and solemnly declared by the", ")"),
            (f"abovenamed, {self._director1}", ")"),
            (f"at {self._place}", ")"),
            ("", ")"),
            (f"on this date of {self._report_date}", ")"),
        ]
        table = create_borderless_table(doc, 5, 3)
        for i, (text, bracket) in enumerate(decl_lines):
            run = set_cell_text(table.rows[i].cells[0], text)
            if self._director1 in text:
                run.bold = True
            set_cell_text(table.rows[i].cells[1], bracket)
            if i == 2:
                set_cell_text(table.rows[i].cells[2],
                              "_____________________________")
            if i == 3:
                set_cell_text(table.rows[i].cells[2], self._director1,
                              bold=True)

        doc.add_paragraph()
        add_paragraph_text(doc, "Before me,", size=11, space_after=30,
                           alignment=WD_ALIGN_PARAGRAPH.LEFT)
        add_paragraph_text(doc, "_____________________________", size=11,
                           space_after=3, alignment=WD_ALIGN_PARAGRAPH.LEFT)
        add_paragraph_text(doc, "COMMISSIONER FOR OATHS", bold=True, size=11,
                           space_after=18, alignment=WD_ALIGN_PARAGRAPH.LEFT)

        add_page_number(doc, "5")
        self._page_break()

    # ------------------------------------------------------------------
    # Compilation Report (optional)
    # ------------------------------------------------------------------

    def _build_compilation_report(self):
        doc = self.doc
        cr = self.data["compilation_report"]

        self._header()
        add_section_heading(doc, "ACCOUNTANTS' COMPILATION REPORT",
                            space_before=0)
        add_paragraph_text(doc, f"TO THE MEMBERS OF {self._name}",
                           bold=True, size=11, space_after=18,
                           alignment=WD_ALIGN_PARAGRAPH.LEFT)

        paragraphs = cr.get("paragraphs", [
            f"We have compiled the accompanying financial statements of "
            f"{self._name} based on information provided by the management.",

            "Management is responsible for these financial statements, "
            "including the preparation in accordance with Malaysian Private "
            "Entities Reporting Standard (\"MPERS\") issued by the Malaysian "
            "Accounting Standards Board (\"MASB\") and the Companies Act 2016 "
            "in Malaysia, as well as the accuracy and completeness of the "
            "information provided to prepare such financial statements.",

            "We performed this compilation engagement in accordance with "
            "International Standard on Related Services 4410 (Revised), "
            "Compilation Engagements.",

            "We have applied our expertise in accounting and financial "
            "reporting to assist management in the preparation and "
            "presentation of these financial statements. We have complied "
            "with relevant ethical requirements, including principles of "
            "integrity, objectivity, professional competence and due care.",

            "Since a compilation engagement is not an assurance engagement, "
            "we are not required to verify the accuracy or completeness of "
            "the information management provided to us to compile these "
            "financial statements. Accordingly, we do not express an audit "
            "opinion or a review conclusion on whether these financial "
            "statements are prepared in accordance with MPERS and the "
            "Companies Act 2016 in Malaysia.",

            "The financial statements, together with the management and the "
            "Directors, are subject to limitations of compilation engagement "
            "and are intended solely for the use of the members. They may not "
            "be suitable for other purposes.",
        ])

        for para in paragraphs:
            add_paragraph_text(doc, para, size=11, space_after=12)

        add_paragraph_text(doc, "_____________________________", size=11,
                           space_after=3, alignment=WD_ALIGN_PARAGRAPH.LEFT)
        add_paragraph_text(doc, cr.get("firm_name", "[FIRM NAME]"),
                           bold=True, size=11, space_after=3,
                           alignment=WD_ALIGN_PARAGRAPH.LEFT)
        add_paragraph_text(doc, cr.get("firm_no", "[FIRM NO.]"),
                           size=11, space_after=3,
                           alignment=WD_ALIGN_PARAGRAPH.LEFT)
        add_paragraph_text(doc, "Chartered Accountants", size=11,
                           space_after=18, alignment=WD_ALIGN_PARAGRAPH.LEFT)

        add_paragraph_text(doc, self._place, size=11, space_after=3,
                           alignment=WD_ALIGN_PARAGRAPH.LEFT)
        add_paragraph_text(doc, f"Date: {self._report_date}", size=11,
                           space_after=18, alignment=WD_ALIGN_PARAGRAPH.LEFT)

        page_label = cr.get("page_number", "6")
        add_page_number(doc, page_label)
        self._page_break()

    # ------------------------------------------------------------------
    # SOFP
    # ------------------------------------------------------------------

    def _build_sofp(self):
        doc = self.doc
        self._header()
        add_paragraph_text(doc, "STATEMENT OF FINANCIAL POSITION", bold=True,
                           size=11, space_after=3, underline=True,
                           alignment=WD_ALIGN_PARAGRAPH.LEFT)
        add_paragraph_text(doc, f"AS AT {self._fye.upper()}", bold=False,
                           size=11, space_after=24,
                           alignment=WD_ALIGN_PARAGRAPH.LEFT)

        sofp = self.data["sofp"]
        has_comp = self._has_comparatives

        # Determine columns: 5 with comparatives, 3 without
        if has_comp:
            num_cols = 5
        else:
            num_cols = 3

        # Collect all line items from all sections
        all_items = []

        # Year headers
        current_year = self.co.get("current_year", self._fye[:4])
        prior_year = self.co.get("prior_year", "")

        if has_comp:
            all_items.append({"type": "header_row",
                              "values": ["", "Note", current_year, "", prior_year]})
            all_items.append({"type": "header_row",
                              "values": ["", "", "RM", "", "RM"],
                              "border": True})
        else:
            all_items.append({"type": "header_row",
                              "values": ["", "Note", current_year]})
            all_items.append({"type": "header_row",
                              "values": ["", "", "RM"], "border": True})
        all_items.append({"type": "spacer"})

        # Build sections in SOFP order
        section_order = ["non_current_assets", "current_assets",
                         "equity", "non_current_liabilities",
                         "current_liabilities"]
        for section_key in section_order:
            if section_key in sofp:
                for item in sofp[section_key]:
                    all_items.append(item)

        self._build_fs_table(all_items, num_cols, has_comp)

        doc.add_paragraph()
        add_fs_footer(doc)
        sofp_page = sofp.get("page_number", "")
        if sofp_page:
            add_page_number(doc, sofp_page)
        self._page_break()

    # ------------------------------------------------------------------
    # SOCI
    # ------------------------------------------------------------------

    def _build_soci(self):
        doc = self.doc
        self._header()
        add_paragraph_text(doc, "STATEMENT OF COMPREHENSIVE INCOME",
                           bold=True, size=11, space_after=3, underline=True,
                           alignment=WD_ALIGN_PARAGRAPH.LEFT)
        add_paragraph_text(
            doc,
            f"FOR THE FINANCIAL YEAR ENDED {self._fye.upper()}",
            bold=False, size=11, space_after=24,
            alignment=WD_ALIGN_PARAGRAPH.LEFT,
        )

        soci = self.data["soci"]
        has_comp = self._has_comparatives
        num_cols = 5 if has_comp else 3

        current_year = self.co.get("current_year", self._fye[:4])
        prior_year = self.co.get("prior_year", "")

        all_items = []
        if has_comp:
            all_items.append({"type": "header_row",
                              "values": ["", "Note", current_year, "", prior_year]})
            all_items.append({"type": "header_row",
                              "values": ["", "", "RM", "", "RM"],
                              "border": True})
        else:
            all_items.append({"type": "header_row",
                              "values": ["", "Note", current_year]})
            all_items.append({"type": "header_row",
                              "values": ["", "", "RM"], "border": True})
        all_items.append({"type": "spacer"})

        for item in soci.get("items", soci if isinstance(soci, list) else []):
            all_items.append(item)

        self._build_fs_table(all_items, num_cols, has_comp)

        doc.add_paragraph()
        doc.add_paragraph()
        add_fs_footer(doc)
        soci_meta = self.data.get("soci", {})
        page = soci_meta.get("page_number", "") if isinstance(soci_meta, dict) else ""
        if page:
            add_page_number(doc, page)
        self._page_break()

    # ------------------------------------------------------------------
    # SOCE
    # ------------------------------------------------------------------

    def _build_soce(self):
        doc = self.doc
        self._header()
        add_paragraph_text(doc, "STATEMENT OF CHANGES IN EQUITY", bold=True,
                           size=11, space_after=3, underline=True,
                           alignment=WD_ALIGN_PARAGRAPH.LEFT)
        add_paragraph_text(
            doc,
            f"FOR THE FINANCIAL YEAR ENDED {self._fye.upper()}",
            bold=False, size=11, space_after=24,
            alignment=WD_ALIGN_PARAGRAPH.LEFT,
        )

        soce = self.data["soce"]
        columns = soce["columns"]
        rows_data = soce["rows"]
        num_cols = len(columns)

        table = create_borderless_table(doc, len(rows_data) + 2, num_cols)

        # Fixed layout so column widths are exact (borders fit numbers)
        set_table_fixed_layout(table)
        amt_w = 1.1
        desc_w = self._TABLE_WIDTH - amt_w * (num_cols - 1)
        set_column_width(table, 0, desc_w)
        for j in range(1, num_cols):
            set_column_width(table, j, amt_w)

        # Header rows
        for j, col_name in enumerate(columns):
            set_cell_text(table.rows[0].cells[j], col_name, bold=True,
                          alignment=WD_ALIGN_PARAGRAPH.RIGHT if j > 0
                          else WD_ALIGN_PARAGRAPH.LEFT)
        # RM row
        for j in range(num_cols):
            set_cell_text(table.rows[1].cells[j], "RM" if j > 0 else "",
                          bold=True,
                          alignment=WD_ALIGN_PARAGRAPH.RIGHT if j > 0
                          else WD_ALIGN_PARAGRAPH.LEFT)

        # Data rows
        for i, row_data in enumerate(rows_data):
            row_idx = i + 2
            row_type = row_data.get("type", "item")
            desc = row_data.get("desc", "")
            values = row_data.get("values", [])
            is_bold = row_type in ("total", "subtotal")

            set_cell_text(table.rows[row_idx].cells[0], desc, bold=is_bold)
            for j, val in enumerate(values):
                if j + 1 < num_cols:
                    text = format_number(val) if isinstance(val, (int, float)) else str(val) if val is not None else "-"
                    set_cell_text(
                        table.rows[row_idx].cells[j + 1], text,
                        bold=is_bold,
                        alignment=WD_ALIGN_PARAGRAPH.RIGHT,
                    )

            if row_type == "total":
                for j in range(1, num_cols):
                    set_total_borders(table.rows[row_idx].cells[j])
            elif row_type == "subtotal":
                for j in range(1, num_cols):
                    set_subtotal_borders(table.rows[row_idx].cells[j])

        keep_table_on_one_page(table)

        doc.add_paragraph()
        doc.add_paragraph()
        add_fs_footer(doc)
        page = soce.get("page_number", "")
        if page:
            add_page_number(doc, page)
        self._page_break()

    # ------------------------------------------------------------------
    # SOCF
    # ------------------------------------------------------------------

    def _build_socf(self):
        doc = self.doc
        socf = self.data["socf"]

        # SOCF may span multiple pages
        pages = socf.get("pages", [{"items": socf.get("items", [])}])

        for page_idx, page_data in enumerate(pages):
            self._header()
            title = "STATEMENT OF CASH FLOWS"
            if page_idx > 0:
                title += " (CONT'D)"
            add_paragraph_text(doc, title, bold=True, size=11, space_after=3,
                               underline=True, alignment=WD_ALIGN_PARAGRAPH.LEFT)
            add_paragraph_text(
                doc,
                f"FOR THE FINANCIAL YEAR ENDED {self._fye.upper()}",
                bold=False, size=11, space_after=24,
                alignment=WD_ALIGN_PARAGRAPH.LEFT,
            )

            items = page_data.get("items", [])
            has_comp = self._has_comparatives
            num_cols = 3 if has_comp else 2

            current_year = self.co.get("current_year", self._fye[:4])
            prior_year = self.co.get("prior_year", "")

            all_items = []
            if has_comp:
                all_items.append({"type": "header_row",
                                  "values": ["", current_year, prior_year]})
                all_items.append({"type": "header_row",
                                  "values": ["", "RM", "RM"], "border": True})
            else:
                all_items.append({"type": "header_row",
                                  "values": ["", current_year]})
                all_items.append({"type": "header_row",
                                  "values": ["", "RM"], "border": True})
            all_items.append({"type": "spacer"})

            for item in items:
                all_items.append(item)

            self._build_socf_table(all_items, num_cols, has_comp)

            # SOCF notes (if on this page)
            for note in page_data.get("notes", []):
                self._render_content_item(note)

            doc.add_paragraph()
            add_fs_footer(doc)
            page_num = page_data.get("page_number", "")
            if page_num:
                add_page_number(doc, page_num)
            self._page_break()

    def _build_socf_table(self, items, num_cols, has_comp):
        """Build a SOCF table (2 or 3 cols, 9pt font)."""
        doc = self.doc
        table = create_borderless_table(doc, len(items), num_cols)

        # Fixed layout so column widths are exact (borders fit numbers)
        set_table_fixed_layout(table)
        amt_w = 1.0  # 9pt font needs less width
        if has_comp and num_cols >= 3:
            desc_w = self._TABLE_WIDTH - amt_w - amt_w
            set_column_width(table, 0, desc_w)
            set_column_width(table, 1, amt_w)
            set_column_width(table, 2, amt_w)
        else:
            desc_w = self._TABLE_WIDTH - amt_w
            set_column_width(table, 0, desc_w)
            set_column_width(table, 1, amt_w)

        for i, item in enumerate(items):
            row = table.rows[i]
            item_type = item.get("type", "item")

            if item_type == "header_row":
                values = item.get("values", [])
                for j, val in enumerate(values):
                    set_cell_text(row.cells[j], val, size=9, bold=True,
                                  alignment=WD_ALIGN_PARAGRAPH.RIGHT if j > 0
                                  else WD_ALIGN_PARAGRAPH.LEFT)
                if item.get("border"):
                    for j in range(1, num_cols):
                        set_cell_border(row.cells[j], "single", 4, "000000",
                                        sides=['bottom'])
                continue

            if item_type == "spacer":
                continue

            desc = item.get("desc", "")
            is_bold = item_type in ("header", "subtotal", "total")

            set_cell_text(row.cells[0], desc, size=9, bold=is_bold)

            # Amount columns
            current = item.get("current")
            if current is not None:
                text = format_number(current) if isinstance(current, (int, float)) else str(current)
            else:
                text = ""
            set_cell_text(row.cells[1], text, size=9, bold=is_bold,
                          alignment=WD_ALIGN_PARAGRAPH.RIGHT)

            if has_comp and num_cols > 2:
                prior = item.get("prior")
                if prior is not None:
                    text_p = format_number(prior) if isinstance(prior, (int, float)) else str(prior)
                else:
                    text_p = ""
                set_cell_text(row.cells[2], text_p, size=9, bold=is_bold,
                              alignment=WD_ALIGN_PARAGRAPH.RIGHT)

            if item_type == "subtotal":
                for j in range(1, num_cols):
                    set_subtotal_borders(row.cells[j])
            elif item_type == "total":
                for j in range(1, num_cols):
                    set_total_borders(row.cells[j])

        keep_table_on_one_page(table)

    # ------------------------------------------------------------------
    # Notes
    # ------------------------------------------------------------------

    def _build_notes(self):
        doc = self.doc
        notes = self.data["notes"]
        is_first_note_page = True

        for note in notes:
            needs_new_page = note.get("new_page", True)
            if needs_new_page:
                # Use page_break_before on the header paragraph instead of
                # a separate page-break paragraph.  This avoids creating a
                # blank page when the previous content already fills a page.
                add_notes_page_header(
                    doc, self._name, self._no, self._fye,
                    is_contd=not is_first_note_page,
                    page_break_before=not is_first_note_page,
                )
                is_first_note_page = False

            number = note.get("number", "")
            title = note.get("title", "")
            if number and title:
                add_section_heading(
                    doc, f"{number}.\t{title}",
                    space_before=0 if needs_new_page else 12,
                    keep_with_next=True,
                )

            for content in note.get("content", []):
                self._render_content_item(content)

            page_num = note.get("page_number", "")
            if page_num:
                add_page_number(doc, page_num)

    # ------------------------------------------------------------------
    # Content renderer (used by Notes and custom DR pages)
    # ------------------------------------------------------------------

    def _render_content_item(self, item):
        """Render a single content item (paragraph, table, heading, etc.)."""
        doc = self.doc
        ctype = item.get("type", "paragraph")

        if ctype == "paragraph":
            add_paragraph_text(
                doc, item.get("text", ""),
                size=item.get("size", 10),
                bold=item.get("bold", False),
                space_after=item.get("space_after", 12),
                space_before=item.get("space_before", 0),
                keep_with_next=item.get("keep_with_next", False),
                alignment=item.get("alignment", WD_ALIGN_PARAGRAPH.JUSTIFY),
            )

        elif ctype == "sub_heading":
            add_section_heading(
                doc, item.get("text", ""),
                space_before=item.get("space_before", 6),
                keep_with_next=True,
            )

        elif ctype == "spacer":
            doc.add_paragraph()

        elif ctype == "table":
            data = item.get("data", [])
            if data:
                create_bordered_note_table(
                    doc, data,
                    header_rows=item.get("header_rows", 2),
                    subtotal_rows=item.get("subtotal_rows", []),
                    total_rows=item.get("total_rows", []),
                )
                doc.add_paragraph()

        elif ctype == "ppe_schedule":
            self._build_ppe_schedule(item)

        elif ctype == "depreciation_rates":
            for rate_line in item.get("rates", []):
                add_paragraph_text(doc, rate_line, size=11, space_after=3,
                                   alignment=WD_ALIGN_PARAGRAPH.LEFT)

        elif ctype == "bullet_list":
            for bullet in item.get("items", []):
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Inches(
                    item.get("indent", 0.3))
                run = p.add_run(bullet)
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)
                p.paragraph_format.space_after = Pt(
                    item.get("space_after", 12))
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        elif ctype == "indented_list":
            for list_item in item.get("items", []):
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Inches(
                    item.get("indent", 0.3))
                run = p.add_run(list_item)
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)
                p.paragraph_format.space_after = Pt(
                    item.get("space_after", 12))
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        elif ctype == "signature_block":
            self._build_signature_block()
            doc.add_paragraph()
            add_paragraph_text(doc, self._place, size=11, space_after=3,
                               alignment=WD_ALIGN_PARAGRAPH.LEFT)
            add_paragraph_text(doc, f"Date: {self._report_date}", size=11,
                               space_after=18,
                               alignment=WD_ALIGN_PARAGRAPH.LEFT)

    # ------------------------------------------------------------------
    # PPE Schedule builder
    # ------------------------------------------------------------------

    def _build_ppe_schedule(self, item):
        """Build a PPE (or investment property) schedule table.

        Borderless like all other FS tables. Only header, subtotal, and
        total rows get underline borders on amount cells.
        """
        doc = self.doc
        schedule_data = item.get("data", [])
        if not schedule_data:
            return

        num_rows = len(schedule_data)
        num_cols = len(schedule_data[0])
        font_size = item.get("font_size", 8)
        bold_values = item.get("bold_values", [])

        table = create_borderless_table(doc, num_rows, num_cols)

        # Fixed layout so column widths are exact (borders fit numbers)
        set_table_fixed_layout(table)
        amt_w = 0.85  # 8pt font needs less width
        desc_w = self._TABLE_WIDTH - amt_w * (num_cols - 1)
        set_column_width(table, 0, desc_w)
        for j in range(1, num_cols):
            set_column_width(table, j, amt_w)

        header_rows = item.get("header_rows", 3)
        subtotal_set = {(i % num_rows) for i in item.get("subtotal_rows", [])}
        total_set = {(i % num_rows) for i in item.get("total_rows", [])}

        for i, row_data in enumerate(schedule_data):
            row = table.rows[i]
            is_subtotal = i in subtotal_set
            is_total = i in total_set

            for j, val in enumerate(row_data):
                cell = row.cells[j]
                r = cell.paragraphs[0].add_run(str(val))
                r.font.name = 'Times New Roman'
                r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
                r.font.size = Pt(font_size)

                if i < header_rows or val in bold_values or is_subtotal or is_total:
                    r.bold = True

                if j > 0:
                    cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT

                _zero_cell_spacing(cell)

            # Header bottom border on amount cells (last header row)
            if i == header_rows - 1:
                for j in range(1, num_cols):
                    set_cell_border(row.cells[j], "single", 4, "000000",
                                    sides=['bottom'])
            # Subtotal borders on amount cells
            if is_subtotal:
                for j in range(1, num_cols):
                    set_subtotal_borders(row.cells[j])
            # Total borders on amount cells
            if is_total:
                for j in range(1, num_cols):
                    set_total_borders(row.cells[j])

        keep_table_on_one_page(table)

    # ------------------------------------------------------------------
    # FS table builder (SOFP / SOCI)
    # ------------------------------------------------------------------

    # Available table width: Letter (8.5") minus margins (1.25" + 1.25") = 6.0"
    _TABLE_WIDTH = 8.5 - 1.25 - 1.25  # 6.0"

    def _build_fs_table(self, items, num_cols, has_comp):
        """Build a standard FS table (SOFP or SOCI style)."""
        doc = self.doc
        table = create_borderless_table(doc, len(items), num_cols)

        # Fixed layout so column widths are exact (borders fit numbers)
        set_table_fixed_layout(table)
        if has_comp and num_cols >= 5:
            note_w, amt_w, spacer_w = 0.45, 1.1, 0.15
            desc_w = self._TABLE_WIDTH - note_w - amt_w - spacer_w - amt_w
            set_column_width(table, 0, desc_w)
            set_column_width(table, 1, note_w)
            set_column_width(table, 2, amt_w)
            set_column_width(table, 3, spacer_w)
            set_column_width(table, 4, amt_w)
        elif num_cols >= 3:
            note_w, amt_w = 0.45, 1.1
            desc_w = self._TABLE_WIDTH - note_w - amt_w
            set_column_width(table, 0, desc_w)
            set_column_width(table, 1, note_w)
            set_column_width(table, 2, amt_w)

        for i, item in enumerate(items):
            row = table.rows[i]
            item_type = item.get("type", "item")

            if item_type == "header_row":
                values = item.get("values", [])
                for j, val in enumerate(values):
                    is_note_col = (j == 1) if num_cols >= 3 else False
                    align = WD_ALIGN_PARAGRAPH.CENTER if is_note_col \
                        else (WD_ALIGN_PARAGRAPH.RIGHT if j > 1
                              else WD_ALIGN_PARAGRAPH.LEFT)
                    set_cell_text(row.cells[j], val, bold=True,
                                  alignment=align)
                # Add bottom border on amount columns for RM row
                if item.get("border"):
                    amt_cols = [2] if not has_comp else [2, 4]
                    for j in amt_cols:
                        if j < num_cols:
                            set_cell_border(row.cells[j], "single", 4,
                                            "000000", sides=['bottom'])
                continue

            if item_type == "spacer":
                continue

            desc = item.get("desc", "")
            note = item.get("note", "")
            current = item.get("current")
            prior = item.get("prior")
            is_header = item_type == "header"
            is_subtotal = item_type == "subtotal"
            is_total = item_type == "total"
            is_bold = is_header or is_subtotal or is_total

            # Col 0: description
            set_cell_text(row.cells[0], desc, bold=is_bold)

            # Col 1: note reference
            if num_cols >= 3:
                note_str = str(note) if note else ""
                set_cell_text(row.cells[1], note_str,
                              alignment=WD_ALIGN_PARAGRAPH.CENTER)

            # Col 2: current year amount
            amt_col = 2 if num_cols >= 3 else 1
            if current is not None:
                text = format_number(current) if isinstance(current, (int, float)) else str(current)
            else:
                text = ""
            set_cell_text(row.cells[amt_col], text, bold=is_bold,
                          alignment=WD_ALIGN_PARAGRAPH.RIGHT)

            # Col 3: spacer (if has comparatives)
            # Col 4: prior year amount
            if has_comp and num_cols >= 5:
                if prior is not None:
                    text_p = format_number(prior) if isinstance(prior, (int, float)) else str(prior)
                else:
                    text_p = ""
                set_cell_text(row.cells[4], text_p, bold=is_bold,
                              alignment=WD_ALIGN_PARAGRAPH.RIGHT)

            # Borders
            if is_subtotal and (current is not None or (has_comp and prior is not None)):
                amt_cols = [amt_col]
                if has_comp and num_cols >= 5:
                    amt_cols.append(4)
                for j in amt_cols:
                    set_subtotal_borders(row.cells[j])

            if is_total and (current is not None or (has_comp and prior is not None)):
                amt_cols = [amt_col]
                if has_comp and num_cols >= 5:
                    amt_cols.append(4)
                for j in amt_cols:
                    set_total_borders(row.cells[j])

        keep_table_on_one_page(table)

    # ------------------------------------------------------------------
    # Reusable signature block
    # ------------------------------------------------------------------

    def _build_signature_block(self):
        """Signature block: one column for single director, two for multiple."""
        doc = self.doc
        if len(self._directors) <= 1:
            table = create_borderless_table(doc, 3, 1)
            set_cell_text(table.rows[0].cells[0], "_____________________________")
            set_cell_text(table.rows[1].cells[0], self._director1, bold=True)
            set_cell_text(table.rows[2].cells[0], "Director")
        else:
            table = create_borderless_table(doc, 3, 2)
            set_cell_text(table.rows[0].cells[0], "_____________________________")
            set_cell_text(table.rows[0].cells[1], "_____________________________")
            set_cell_text(table.rows[1].cells[0], self._director1, bold=True)
            set_cell_text(table.rows[1].cells[1], self._director2, bold=True)
            set_cell_text(table.rows[2].cells[0], "Director")
            set_cell_text(table.rows[2].cells[1], "Director")
