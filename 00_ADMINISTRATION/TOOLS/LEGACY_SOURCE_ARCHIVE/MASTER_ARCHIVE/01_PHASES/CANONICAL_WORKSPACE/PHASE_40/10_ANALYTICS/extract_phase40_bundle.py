#!/usr/bin/env python3
"""Split the supplied Phase 40 bundle into page-bounded source records."""

import argparse
import csv
import hashlib
from pathlib import Path

import fitz


SOURCES = [
    ("P40-S001", "LFAC constitution - 20 October 2018", "P1", "SG-040-LFAC", 8, 19, "LFAC_-_Constitution_as_at_20th_October_2018.pdf", "primary supplied constitution", "Constitution is not a financial statement"),
    ("P40-S002", "LFAC financial statements - 2016-17", "P1", "SG-040-LFAC", 20, 40, "Financial_Statements_2016-2017_FY.pdf", "supplied financial record", "Assurance and accounting basis are limited to the report wording"),
    ("P40-S003", "LFAC financial statements - 2017-18", "P1", "SG-040-LFAC", 41, 61, "LFAC_Financial_Statement_2017-18.pdf", "supplied financial record", "Assurance and accounting basis are limited to the report wording"),
    ("P40-S004", "LFAC financial statements - 2018-19", "P1", "SG-040-LFAC", 62, 81, "LFAC_Financial_Statement_2018-19.pdf", "supplied financial record", "Assurance and accounting basis are limited to the report wording"),
    ("P40-S005", "LFAC financial statements - 2019-20", "P1", "SG-040-LFAC", 82, 99, "LFAC_Financial_Statement_2019-20.pdf", "supplied financial record", "Audit report includes an emphasis of matter on the basis of accounting"),
    ("P40-S006", "LFAC financial statements - 2021-22", "P1", "SG-040-LFAC", 100, 102, "lfac_23.pdf", "supplied financial record", "Rendered scan has OCR imperfections"),
    ("P40-S007", "LFAC ACNC annual statement - 2022-23", "P2", "SG-040-LFAC", 103, 115, "ACNC_Annual_Statement_(LFAC)_2022-23.pdf", "supplied public filing", "Rendered scan has no reliable text layer"),
    ("P40-S008", "LFAC financial statements - 2023-24", "P1", "SG-040-LFAC", 116, 127, "LFAC_Financial_Statement_2023-24.pdf", "supplied financial record", "Assurance and accounting basis are limited to the report wording"),
    ("P40-S009", "TCC ACNC charity register summary", "P2", "SG-040-TCC-PRIMARY", 129, 130, "ACNCCharityRegisterSummary.pdf", "supplied public filing", "Current charity record; not historical title evidence"),
    ("P40-S010", "TCC governor report - activities in 2017-18", "P1", "SG-040-TCC-PRIMARY", 131, 131, "Governor_Report.doc", "supplied rendered document", "Rendered non-PDF source; original pagination may differ"),
    ("P40-S011", "TCC annual financial statements - 2014-15", "P1", "SG-040-TCC-PRIMARY", 132, 149, "Annual_Financial_Statement_2014-15.pdf", "supplied financial record", "Assurance and accounting basis are limited to the report wording"),
    ("P40-S012", "TCC annual financial statements - 2015-16", "P1", "SG-040-TCC-PRIMARY", 150, 166, "TCC_SOA_2015-16.pdf", "supplied financial record", "Assurance and accounting basis are limited to the report wording"),
    ("P40-S013", "TCC annual financial statements - 2016-17", "P1", "SG-040-TCC-PRIMARY", 167, 183, "2016-17_TCC_Financial_Statement.pdf", "supplied financial record", "Compilation wording states no audit or review assurance"),
    ("P40-S014", "TCC annual financial statements - 2017-18", "P1", "SG-040-TCC-PRIMARY", 184, 200, "2017-18_Financial_Statement.pdf", "supplied financial record", "Compilation wording states no audit or review assurance"),
    ("P40-S015", "TCC annual financial statements - 2018-19", "P1", "SG-040-TCC-PRIMARY", 201, 217, "TCC_2018-19_Financial_Statement.pdf", "supplied financial record", "Compilation wording states no audit or review assurance"),
    ("P40-S016", "TCC annual financial statements - 2019-20", "P1", "SG-040-TCC-PRIMARY", 218, 234, "TCC_AFS_as_at_31-3-2020.pdf", "supplied financial record", "Compilation wording states no audit or review assurance"),
    ("P40-S017", "TCC annual financial statements - 2020-21", "P1", "SG-040-TCC-PRIMARY", 235, 251, "TCC_2021_-_SIGNED_Financial_Statements.pdf", "supplied financial record", "Compilation report states no audit or review assurance"),
    ("P40-S018", "TCC annual financial statements - 2021-22", "P1", "SG-040-TCC-PRIMARY", 252, 268, "TCC_AFS_as_at_31-3-2022.pdf", "supplied financial record", "Compilation report states no audit or review assurance"),
    ("P40-S019", "TCC annual financial statements - 2022-23", "P1", "SG-040-TCC-PRIMARY", 269, 284, "TCC_AFS_as_at_31-3-2023.pdf", "supplied financial record", "Compilation report states no audit or review assurance"),
    ("P40-S020", "TCC annual financial statements and minutes - 2023-24", "P1", "SG-040-TCC-PRIMARY", 285, 302, "TCC_AFS_&_Minutes_2023.pdf", "supplied financial record", "Compilation report states no audit or review assurance"),
    ("P40-S021", "TCC annual financial statements - 2024-25", "P1", "SG-040-TCC-PRIMARY", 303, 318, "TCC_AFS_as_at_31-3-2025.pdf", "supplied financial record", "Compilation report states no audit or review assurance"),
    ("P40-S022", "TCC annual financial statements - 2025-26", "P1", "SG-040-TCC-PRIMARY", 319, 335, "AFS_2025-26.pdf", "supplied financial record", "Compilation report states no audit or review assurance"),
    ("P40-S023", "TCC constitution", "P1", "SG-040-TCC-SECONDARY", 336, 359, "Constitution_of_TIbet_Cultural_Centre_Limited.pdf", "primary supplied constitution", "Scanned source; Clause 144 is on combined PDF page 359"),
    ("P40-S024", "TCC governor report - activities in 2017-18 (second set)", "P1", "SG-040-TCC-SECONDARY", 360, 360, "Governor_Report.doc", "supplied rendered document", "Duplicate supplied record set; rendered non-PDF source"),
    ("P40-S025", "TCC annual financial statements - 2016-17 (second set)", "P1", "SG-040-TCC-SECONDARY", 361, 377, "2016-17_TCC_Financial_Statement.pdf", "supplied financial record", "Duplicate supplied record set"),
    ("P40-S026", "TCC annual financial statements - 2018-19 (second set)", "P1", "SG-040-TCC-SECONDARY", 378, 394, "TCC_2018-19_Financial_Statement.pdf", "supplied financial record", "Duplicate supplied record set"),
    ("P40-S027", "TCC annual financial statements - 2019-20 (second set)", "P1", "SG-040-TCC-SECONDARY", 395, 411, "TCC_AFS_as_at_31-3-2020.pdf", "supplied financial record", "Duplicate supplied record set"),
    ("P40-S028", "TCC annual financial statements - 2020-21 (second set)", "P1", "SG-040-TCC-SECONDARY", 412, 428, "TCC_2021_-_SIGNED_Financial_Statements.pdf", "supplied financial record", "Duplicate supplied record set"),
    ("P40-S029", "TCC annual financial statements - 2021-22 (second set)", "P1", "SG-040-TCC-SECONDARY", 429, 445, "TCC_AFS_as_at_31-3-2022.pdf", "supplied financial record", "Duplicate supplied record set"),
    ("P40-S030", "TCC annual financial statements - 2022-23 (second set)", "P1", "SG-040-TCC-SECONDARY", 446, 461, "TCC_AFS_as_at_31-3-2023.pdf", "supplied financial record", "Duplicate supplied record set"),
    ("P40-S031", "TCC annual financial statements and minutes - 2023-24 (second set)", "P1", "SG-040-TCC-SECONDARY", 462, 479, "TCC_AFS_&_Minutes_2023.pdf", "supplied financial record", "Duplicate supplied record set"),
    ("P40-S032", "TCC annual financial statements - 2024-25 (second set)", "P1", "SG-040-TCC-SECONDARY", 480, 495, "TCC_Financial_Statement_2024-25.pdf", "supplied financial record", "Duplicate supplied record set"),
    ("P40-S033", "TCC annual financial statements - 2025-26 (second set)", "P1", "SG-040-TCC-SECONDARY", 496, 511, "AFS_2025-26.pdf", "supplied financial record", "Duplicate supplied record set"),
    ("P40-S034", "SPA constitution - 19 November 2019", "P1", "SG-040-SPA", 513, 525, "SPA_Constitution_as_at_2019-11-19.pdf", "primary supplied constitution", "Constitution does not prove ownership of either modern parcel"),
    ("P40-S035", "ACNC register capture - SPA, TCC and TCC PBI", "P2", "SG-040-ENTITY", 526, 534, "Skip to main content.txt", "supplied public filing", "Current register capture; SPA registration was voluntarily revoked"),
    ("P40-S036", "VicPlan property report - 35 Belgrave-Ferny Creek Road", "P2", "SG-040-PROPERTY", 535, 541, "35-Belgrave-Ferny-Creek-Road-Ferny-Creek-(ID209660358)-Vicplan-Planning-Property-Report.pdf", "supplied public property report", "Planning and parcel report, not title evidence"),
    ("P40-S037", "Detailed property report - Lot 2 TP827991", "P2", "SG-040-PROPERTY", 542, 543, "Lot-2-TP827991-(ID1620587)-Detailed-Property-Report.pdf", "supplied public property report", "Property report, not title evidence"),
    ("P40-S038", "Kibby v Registrar of Titles and Santiniketan Park Association Inc [1998] VSC 148", "P3", "SG-040-KIBBY", 545, 551, "148 (1).rtf", "supplied rendered court record", "Civil vesting judgment; not a complete title history"),
    ("P40-S039", "Benbrika & Ors v The Queen [2010] VSCA 281 - RTF source", "P3", "SG-040-BENBRIKA", 552, 610, "281.rtf", "supplied rendered court record", "Unrelated legal record retained because supplied in bundle"),
    ("P40-S040", "Benbrika & Ors v The Queen [2010] VSCA 281 - AustLII text capture", "P3", "SG-040-BENBRIKA", 611, 828, "AustLIIAustLIISupreme Court of Vict.txt", "supplied public court text capture", "Unrelated legal record; rendered web capture"),
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest().upper()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--phase-root", type=Path, required=True)
    args = parser.parse_args()

    extracted = args.phase_root / "01_SOURCE_REGISTER" / "EXTRACTED_ORIGINALS"
    extracted.mkdir(parents=True, exist_ok=True)
    index_path = args.phase_root / "01_SOURCE_REGISTER" / "phase40_master_source_register.csv"
    pdf = fitz.open(args.source)
    if pdf.page_count != 828:
        raise SystemExit(f"Unexpected source page count: {pdf.page_count}")

    rows = []
    for source_id, name, source_class, group, first, last, original_name, provenance, limitation in SOURCES:
        output = extracted / f"{source_id}_{original_name.replace(' ', '_')}"
        output = output.with_suffix(".pdf")
        child = fitz.open()
        child.insert_pdf(pdf, from_page=first - 1, to_page=last - 1)
        child.set_metadata({"title": name, "subject": "Phase 40 page-bounded source extract"})
        child.save(output, garbage=4, deflate=True)
        child.close()
        rows.append({
            "source_id": source_id,
            "source_name": name,
            "source_class": source_class,
            "independence_group": group,
            "local_locator": str(output.relative_to(args.phase_root)).replace("/", "\\"),
            "combined_pdf_pages": f"{first}-{last}",
            "source_filename": original_name,
            "provenance": provenance,
            "status": "captured",
            "assurance": "see source wording",
            "limitation": limitation,
            "sha256": sha256(output),
        })

    rows.insert(0, {
        "source_id": "P40-S000",
        "source_name": "Organised Financial, Legal, Charity and Property Records combined bundle",
        "source_class": "P1",
        "independence_group": "SG-040-BUNDLE",
        "local_locator": "14_RAW_DOCUMENTS\\P40-R000_combined_source_bundle.pdf",
        "combined_pdf_pages": "1-828",
        "source_filename": "Organised_Financial_Legal_Records.pdf",
        "provenance": "user-supplied file copied unchanged from Downloads",
        "status": "captured",
        "assurance": "source container only",
        "limitation": "Compiled bundle; page-bounded extracts are derived from this container",
        "sha256": sha256(args.source),
    })

    with index_path.open("w", newline="", encoding="ascii") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} source rows")
    print(index_path)


if __name__ == "__main__":
    main()
