from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any
import xml.etree.ElementTree as ET

import pandas as pd

AMOUNT_TOLERANCE = 0.01


@dataclass
class XmlEvidence:
    found: bool
    invoice_key: str | None = None
    supplier: str | None = None
    amount: float | None = None
    status: str | None = None


def normalize_text(value: Any) -> str:
    if value is None or pd.isna(value):
        return ""
    return " ".join(str(value).strip().split())


def validate_source(df: pd.DataFrame, required: set[str], source_name: str) -> None:
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"{source_name}: missing required columns: {sorted(missing)}")

    keys = df["invoice_key"].map(normalize_text)
    if (keys == "").any():
        raise ValueError(f"{source_name}: blank invoice_key found")
    if keys.duplicated().any():
        duplicated = sorted(keys[keys.duplicated(keep=False)].unique())
        raise ValueError(f"{source_name}: duplicated invoice_key values: {duplicated}")


def read_xml_evidence(xml_path: Path) -> XmlEvidence:
    if not xml_path.is_file():
        return XmlEvidence(found=False)

    root = ET.parse(xml_path).getroot()

    def text(tag: str) -> str:
        node = root.find(tag)
        return normalize_text(node.text if node is not None else "")

    amount_text = text("grossAmount")
    return XmlEvidence(
        found=True,
        invoice_key=text("invoiceKey"),
        supplier=text("supplier"),
        amount=float(amount_text) if amount_text else None,
        status=text("status"),
    )


def _row(key, result, review, external_found, erp_found, xml_found,
         amount_diff, rule_id, notes):
    return {
        "invoice_key": key,
        "result": result,
        "review_required": review,
        "external_found": external_found,
        "erp_found": erp_found,
        "xml_found": xml_found,
        "amount_difference": amount_diff,
        "rule_id": rule_id,
        "notes": notes,
    }


def classify(
    invoice_key: str,
    external: dict[str, Any] | None,
    erp: dict[str, Any] | None,
    xml: XmlEvidence,
) -> dict[str, Any]:
    external_found = external is not None
    erp_found = erp is not None

    if external_found and normalize_text(external.get("status")).upper() == "CANCELED":
        return _row(
            invoice_key, "CANCELED", False, external_found, erp_found, xml.found,
            None, "RULE_CANCELED",
            "Canceled document is excluded from missing-document analysis."
        )

    if external_found and not erp_found:
        return _row(
            invoice_key, "MISSING_IN_ERP", True, True, False, xml.found,
            None, "RULE_EXTERNAL_ONLY",
            "External record exists but ERP record is missing."
        )

    if erp_found and not external_found:
        return _row(
            invoice_key, "ERP_ONLY", True, False, True, xml.found,
            None, "RULE_ERP_ONLY",
            "ERP record has no external counterpart."
        )

    assert external is not None and erp is not None

    ext_amount = float(external["gross_amount"])
    erp_amount = float(erp["gross_amount"])
    difference = round(ext_amount - erp_amount, 2)

    if abs(difference) > AMOUNT_TOLERANCE:
        return _row(
            invoice_key, "SOURCE_MISMATCH", True, True, True, xml.found,
            abs(difference), "RULE_AMOUNT_MISMATCH",
            "Gross amount differs between external source and ERP."
        )

    if not xml.found:
        return _row(
            invoice_key, "REVIEW_MISSING_XML", True, True, True, False,
            0.0, "RULE_XML_REQUIRED",
            "Sources agree, but supporting XML is unavailable."
        )

    if (
        xml.invoice_key != invoice_key
        or normalize_text(xml.supplier) != normalize_text(external["supplier_name"])
    ):
        return _row(
            invoice_key, "XML_MISMATCH", True, True, True, True,
            0.0, "RULE_XML_MISMATCH",
            "XML fields differ from the external report."
        )

    return _row(
        invoice_key, "RECONCILED", False, True, True, True,
        0.0, "RULE_BOTH_MATCH",
        "Sources and XML agree."
    )


def run(
    external_path: Path,
    erp_path: Path,
    xml_dir: Path,
    output_dir: Path,
) -> tuple[Path, Path]:
    external_df = pd.read_excel(external_path)
    erp_df = pd.read_excel(erp_path)

    validate_source(
        external_df,
        {"invoice_key", "invoice_number", "supplier_name", "gross_amount",
         "status", "xml_filename"},
        "external_report",
    )
    validate_source(
        erp_df,
        {"invoice_key", "erp_document_id", "invoice_number", "supplier_name",
         "gross_amount"},
        "erp_report",
    )

    external_map = {
        normalize_text(row["invoice_key"]): row.to_dict()
        for _, row in external_df.iterrows()
    }
    erp_map = {
        normalize_text(row["invoice_key"]): row.to_dict()
        for _, row in erp_df.iterrows()
    }

    rows = []
    for key in sorted(set(external_map) | set(erp_map)):
        external = external_map.get(key)
        erp = erp_map.get(key)

        xml = XmlEvidence(found=False)
        if external is not None:
            filename = normalize_text(external.get("xml_filename"))
            if filename:
                xml = read_xml_evidence(xml_dir / filename)

        rows.append(classify(key, external, erp, xml))

    result = pd.DataFrame(rows)
    output_dir.mkdir(parents=True, exist_ok=True)

    result_path = output_dir / "reconciliation_result.xlsx"
    audit_path = output_dir / "audit_report.xlsx"

    result.to_excel(result_path, index=False, sheet_name="Results")

    summary = (
        result.groupby("result", dropna=False)
        .size()
        .reset_index(name="count")
        .sort_values(["count", "result"], ascending=[False, True])
    )

    with pd.ExcelWriter(audit_path, engine="openpyxl") as writer:
        summary.to_excel(writer, index=False, sheet_name="Summary")
        result.to_excel(writer, index=False, sheet_name="Audit")

    return result_path, audit_path


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    result, audit = run(
        root / "sample-data" / "external_report.xlsx",
        root / "sample-data" / "erp_report.xlsx",
        root / "sample-data" / "xml",
        root / "output",
    )
    print(f"Created: {result}")
    print(f"Created: {audit}")
