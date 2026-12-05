"""Tiny invoice service used to test SudoDocs Team docs."""
from flask import Flask, jsonify, request

app = Flask(__name__)
INVOICES = {}


@app.route("/api/invoices", methods=["GET"])
def list_invoices():
    """List all invoices."""
    return jsonify(list(INVOICES.values()))


@app.route("/api/invoices", methods=["POST"])
def create_invoice():
    """Create an invoice. Body: customer (str), amount_cents (int)."""
    data = request.get_json() or {}
    if not data.get("customer") or not isinstance(data.get("amount_cents"), int):
        return jsonify(error="customer and amount_cents are required"), 400
    invoice_id = len(INVOICES) + 1
    INVOICES[invoice_id] = {"id": invoice_id, "customer": data["customer"],
                            "amount_cents": data["amount_cents"], "status": "draft"}
    return jsonify(INVOICES[invoice_id]), 201


@app.route("/api/invoices/<int:invoice_id>/dispatch", methods=["POST"])
def dispatch_invoice(invoice_id):
    """Mark a draft invoice as sent. Sent invoices cannot be edited."""
    invoice = INVOICES.get(invoice_id)
    if not invoice:
        return jsonify(error="not found"), 404
    invoice["status"] = "sent"
    return jsonify(invoice)


if __name__ == "__main__":
    app.run(port=int(__import__("os").environ.get("INVOICES_LISTEN_PORT", "5000")))
