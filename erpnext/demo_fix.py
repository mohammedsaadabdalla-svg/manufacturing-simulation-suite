import frappe
import time

frappe.init(site='frontend', sites_path='/home/frappe/frappe-bench/sites')
frappe.connect()

company = "teto"
wh_store = "Stores - teto - T"

def create_doc(doctype, data):
    try:
        doc = frappe.get_doc({"doctype": doctype, **data})
        doc.insert()
        frappe.db.commit()
        print(f"  Created {doctype}: {doc.name}")
        return doc.name
    except Exception as e:
        print(f"  Error creating {doctype}: {e}")
        return None

def submit_doc(name, doctype):
    try:
        doc = frappe.get_doc(doctype, name)
        doc.submit()
        frappe.db.commit()
        print(f"  Submitted {doctype}: {name}")
        return True
    except Exception as e:
        print(f"  Error submitting {doctype} {name}: {e}")
        return False

# Get existing data
customers = frappe.get_all("Customer", pluck="name")
quotations = frappe.get_all("Quotation", filters={"docstatus": 1}, pluck="name")
suppliers = frappe.get_all("Supplier", pluck="name")
purchase_orders = frappe.get_all("Purchase Order", filters={"docstatus": 1}, pluck="name")

print("=" * 60)
print("FIX: Creating Sales Orders directly")
print("=" * 60)

for cust in customers[:2]:
    so_name = create_doc("Sales Order", {
        "customer": cust,
        "company": company,
        "transaction_date": "2026-09-15",
        "delivery_date": "2026-10-15",
        "items": [
            {"item_code": "LAPTOP-001", "qty": 5, "rate": 1200, "delivery_date": "2026-10-01", "warehouse": wh_store},
            {"item_code": "MOUSE-001", "qty": 10, "rate": 25, "delivery_date": "2026-10-01", "warehouse": wh_store},
        ],
    })
    if so_name:
        submit_doc(so_name, "Sales Order")
    time.sleep(0.3)

print("\n" + "=" * 60)
print("FIX: Creating Sales Invoices directly")
print("=" * 60)

so_list = frappe.get_all("Sales Order", filters={"docstatus": 1}, pluck="name")
si_names = []
for so_name in so_list:
    so = frappe.get_doc("Sales Order", so_name)
    si_name = create_doc("Sales Invoice", {
        "customer": so.customer,
        "company": company,
        "posting_date": "2026-09-15",
        "items": [{"item_code": item.item_code, "qty": item.qty, "rate": item.rate, "warehouse": wh_store, "so_detail": item.name, "sales_order": so.name} for item in so.items],
    })
    if si_name:
        submit_doc(si_name, "Sales Invoice")
        si_names.append(si_name)
    time.sleep(0.3)

print("\n" + "=" * 60)
print("FIX: Creating Purchase Invoices directly")
print("=" * 60)

pi_names = []
for po_name in purchase_orders:
    po = frappe.get_doc("Purchase Order", po_name)
    pi_name = create_doc("Purchase Invoice", {
        "supplier": po.supplier,
        "company": company,
        "posting_date": "2026-09-15",
        "items": [{"item_code": item.item_code, "qty": item.qty, "rate": item.rate, "warehouse": wh_store, "po_detail": item.name, "purchase_order": po.name} for item in po.items],
    })
    if pi_name:
        submit_doc(pi_name, "Purchase Invoice")
        pi_names.append(pi_name)
    time.sleep(0.3)

print("\n" + "=" * 60)
print("FIX: Creating Payment Entries")
print("=" * 60)

for si_name in si_names:
    try:
        si = frappe.get_doc("Sales Invoice", si_name)
        pe = frappe.get_doc({
            "doctype": "Payment Entry",
            "payment_type": "Receive",
            "party_type": "Customer",
            "party": si.customer,
            "paid_amount": si.grand_total,
            "received_amount": si.grand_total,
            "company": company,
            "mode_of_payment": "Cash",
            "reference_doctype": "Sales Invoice",
            "reference_name": si.name,
        })
        pe.insert()
        pe.submit()
        frappe.db.commit()
        print(f"  Payment Received: {pe.name} - ${si.grand_total}")
    except Exception as e:
        print(f"  Error: {e}")
    time.sleep(0.3)

for pi_name in pi_names:
    try:
        pi = frappe.get_doc("Purchase Invoice", pi_name)
        pe = frappe.get_doc({
            "doctype": "Payment Entry",
            "payment_type": "Pay",
            "party_type": "Supplier",
            "party": pi.supplier,
            "paid_amount": pi.grand_total,
            "received_amount": pi.grand_total,
            "company": company,
            "mode_of_payment": "Cash",
            "reference_doctype": "Purchase Invoice",
            "reference_name": pi.name,
        })
        pe.insert()
        pe.submit()
        frappe.db.commit()
        print(f"  Payment Paid: {pe.name} - ${pi.grand_total}")
    except Exception as e:
        print(f"  Error: {e}")
    time.sleep(0.3)

print("\n" + "=" * 60)
print("ALL DONE! Full ERPNext demo is live!")
print("=" * 60)
print("\nBrowse: http://localhost:8080")

frappe.destroy()
