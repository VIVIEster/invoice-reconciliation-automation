from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from reconciliation_demo import XmlEvidence, classify


def test_reconciled():
    external = {"status": "ACTIVE", "gross_amount": 100.0, "supplier_name": "Supplier A"}
    erp = {"gross_amount": 100.0}
    xml = XmlEvidence(
        found=True, invoice_key="INV-1", supplier="Supplier A",
        amount=100.0, status="AUTHORIZED"
    )
    result = classify("INV-1", external, erp, xml)
    assert result["result"] == "RECONCILED"
    assert result["review_required"] is False


def test_external_only_goes_to_review():
    external = {"status": "ACTIVE", "gross_amount": 100.0, "supplier_name": "Supplier A"}
    result = classify("INV-1", external, None, XmlEvidence(found=True))
    assert result["result"] == "MISSING_IN_ERP"
    assert result["review_required"] is True


def test_canceled_is_not_missing():
    external = {"status": "CANCELED", "gross_amount": 100.0, "supplier_name": "Supplier A"}
    result = classify("INV-1", external, None, XmlEvidence(found=True))
    assert result["result"] == "CANCELED"
    assert result["review_required"] is False


def test_amount_mismatch():
    external = {"status": "ACTIVE", "gross_amount": 150.0, "supplier_name": "Supplier A"}
    erp = {"gross_amount": 100.0}
    result = classify("INV-1", external, erp, XmlEvidence(found=True))
    assert result["result"] == "SOURCE_MISMATCH"
    assert result["amount_difference"] == 50.0


def test_missing_xml_requires_review():
    external = {"status": "ACTIVE", "gross_amount": 100.0, "supplier_name": "Supplier A"}
    erp = {"gross_amount": 100.0}
    result = classify("INV-1", external, erp, XmlEvidence(found=False))
    assert result["result"] == "REVIEW_MISSING_XML"
