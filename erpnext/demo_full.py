import frappe
import json
import time

frappe.init(site='frontend', sites_path='/home/frappe/frappe-bench/sites')
frappe.connect()

company = "teto"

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

# Use existing warehouses
wh_store = "Stores - teto - T"
wh_fg = "Finished Goods - teto - T"
wh_wip = "Work In Progress - teto - T"
wh_raw = "Raw Materials - teto - T"

print("=" * 60)
print("STEP 1: SELLING - Creating Customers")
print("=" * 60)

customers = [
    {"customer_name": "Acme Corp", "customer_type": "Company", "customer_group": "Commercial", "territory": "All Territories", "default_currency": "USD", "company": company},
    {"customer_name": "TechStart Inc", "customer_type": "Company", "customer_group": "Commercial", "territory": "All Territories", "default_currency": "USD", "company": company},
    {"customer_name": "Global Trading Co", "customer_type": "Company", "customer_group": "Commercial", "territory": "All Territories", "default_currency": "USD", "company": company},
    {"customer_name": "Individual - Robert Brown", "customer_type": "Individual", "customer_group": "Individual", "territory": "All Territories", "default_currency": "USD", "company": company},
]

customer_names = []
for cust_data in customers:
    name = create_doc("Customer", cust_data)
    if name:
        customer_names.append(name)
    time.sleep(0.2)

print("\n" + "=" * 60)
print("STEP 2: STOCK - Adding opening stock to items")
print("=" * 60)

items_to_stock = ["LAPTOP-001", "MOUSE-001", "KB-001", "MONITOR-001", "CABLE-001", "RAW-MAT-001", "COMP-PCB-001"]
for item_code in items_to_stock:
    se_name = create_doc("Stock Entry", {
        "stock_entry_type": "Material Receipt",
        "company": company,
        "items": [{"item_code": item_code, "qty": 50, "t_warehouse": wh_store}]
    })
    if se_name:
        submit_doc(se_name, "Stock Entry")
    time.sleep(0.3)

print("\n" + "=" * 60)
print("STEP 3: SELLING - Creating Quotations")
print("=" * 60)

quotations = [
    {
        "quotation_to": "Customer",
        "party_name": customer_names[0] if len(customer_names) > 0 else "Acme Corp",
        "customer_name": "Acme Corp",
        "company": company,
        "transaction_date": "2026-09-15",
        "valid_till": "2026-10-15",
        "items": [
            {"item_code": "LAPTOP-001", "qty": 10, "rate": 1200, "delivery_date": "2026-10-01"},
            {"item_code": "MOUSE-001", "qty": 10, "rate": 25, "delivery_date": "2026-10-01"},
        ],
    },
    {
        "quotation_to": "Customer",
        "party_name": customer_names[1] if len(customer_names) > 1 else "TechStart Inc",
        "customer_name": "TechStart Inc",
        "company": company,
        "transaction_date": "2026-09-15",
        "valid_till": "2026-10-15",
        "items": [
            {"item_code": "MONITOR-001", "qty": 20, "rate": 350, "delivery_date": "2026-10-15"},
            {"item_code": "KB-001", "qty": 20, "rate": 85, "delivery_date": "2026-10-15"},
            {"item_code": "CABLE-001", "qty": 20, "rate": 15, "delivery_date": "2026-10-15"},
        ],
    },
]

quote_names = []
for qt_data in quotations:
    name = create_doc("Quotation", qt_data)
    if name:
        quote_names.append(name)
        submit_doc(name, "Quotation")
    time.sleep(0.3)

print("\n" + "=" * 60)
print("STEP 4: SELLING - Creating Sales Orders from Quotations")
print("=" * 60)

so_names = []
for quote_name in quote_names:
    try:
        quote = frappe.get_doc("Quotation", quote_name)
        so = quote.make_sales_order()
        so_doc = frappe.get_doc(so)
        so_doc.insert()
        frappe.db.commit()
        so_name = so_doc.name
        print(f"  Created Sales Order: {so_name}")
        so_doc.submit()
        frappe.db.commit()
        print(f"  Submitted Sales Order: {so_name}")
        so_names.append(so_name)
    except Exception as e:
        print(f"  Error: {e}")
    time.sleep(0.3)

print("\n" + "=" * 60)
print("STEP 5: BUYING - Creating Suppliers")
print("=" * 60)

suppliers = [
    {"supplier_name": "Dell Technologies", "supplier_type": "Company", "supplier_group": "All Supplier Groups"},
    {"supplier_name": "LG Electronics", "supplier_type": "Company", "supplier_group": "All Supplier Groups"},
    {"supplier_name": "Samsung Components", "supplier_type": "Company", "supplier_group": "All Supplier Groups"},
]

supplier_names = []
for sup_data in suppliers:
    name = create_doc("Supplier", sup_data)
    if name:
        supplier_names.append(name)
    time.sleep(0.2)

print("\n" + "=" * 60)
print("STEP 6: BUYING - Material Requests & Purchase Orders")
print("=" * 60)

mr_name = create_doc("Material Request", {
    "material_request_type": "Purchase",
    "company": company,
    "items": [
        {"item_code": "RAW-MAT-001", "qty": 200, "schedule_date": "2026-09-30", "warehouse": wh_store},
        {"item_code": "COMP-PCB-001", "qty": 100, "schedule_date": "2026-09-30", "warehouse": wh_store},
    ]
})
if mr_name:
    submit_doc(mr_name, "Material Request")

po_names = []
for i, sup_name in enumerate(supplier_names[:2]):
    items = [
        [{"item_code": "RAW-MAT-001", "qty": 200, "rate": 45, "schedule_date": "2026-09-30", "warehouse": wh_store}, {"item_code": "COMP-PCB-001", "qty": 100, "rate": 30, "schedule_date": "2026-09-30", "warehouse": wh_store}],
        [{"item_code": "MONITOR-001", "qty": 50, "rate": 280, "schedule_date": "2026-10-20", "warehouse": wh_store}, {"item_code": "MOUSE-001", "qty": 100, "rate": 18, "schedule_date": "2026-10-20", "warehouse": wh_store}],
    ]
    po_name = create_doc("Purchase Order", {
        "supplier": sup_name,
        "company": company,
        "transaction_date": "2026-09-15",
        "schedule_date": "2026-10-20",
        "items": items[i],
    })
    if po_name:
        submit_doc(po_name, "Purchase Order")
        po_names.append(po_name)
    time.sleep(0.3)

print("\n" + "=" * 60)
print("STEP 7: MANUFACTURING - BOM & Work Order")
print("=" * 60)

bom_name = create_doc("BOM", {
    "item": "FG-LAPTOP-001",
    "company": company,
    "items": [
        {"item_code": "LAPTOP-001", "qty": 1, "rate": 1200},
        {"item_code": "MOUSE-001", "qty": 1, "rate": 25},
        {"item_code": "KB-001", "qty": 1, "rate": 85},
    ]
})
if bom_name:
    submit_doc(bom_name, "BOM")

wo_name = create_doc("Work Order", {
    "production_item": "FG-LAPTOP-001",
    "bom_no": bom_name,
    "qty": 5,
    "company": company,
    "wip_warehouse": wh_wip,
    "fg_warehouse": wh_fg,
    "source_warehouse": wh_store,
})

print("\n" + "=" * 60)
print("STEP 8: ACCOUNTING - Sales Invoice from Sales Order")
print("=" * 60)

si_names = []
for so_name in so_names:
    try:
        so = frappe.get_doc("Sales Order", so_name)
        si = so.make_sales_invoice()
        si_doc = frappe.get_doc(si)
        si_doc.insert()
        frappe.db.commit()
        si_name = si_doc.name
        print(f"  Created Sales Invoice: {si_name}")
        si_doc.submit()
        frappe.db.commit()
        print(f"  Submitted Sales Invoice: {si_name}")
        si_names.append(si_name)
    except Exception as e:
        print(f"  Error: {e}")
    time.sleep(0.3)

print("\n" + "=" * 60)
print("STEP 9: ACCOUNTING - Purchase Invoice from Purchase Order")
print("=" * 60)

pi_names = []
for po_name in po_names:
    try:
        po = frappe.get_doc("Purchase Order", po_name)
        pi = po.make_purchase_invoice()
        pi_doc = frappe.get_doc(pi)
        pi_doc.insert()
        frappe.db.commit()
        pi_name = pi_doc.name
        print(f"  Created Purchase Invoice: {pi_name}")
        pi_doc.submit()
        frappe.db.commit()
        print(f"  Submitted Purchase Invoice: {pi_name}")
        pi_names.append(pi_name)
    except Exception as e:
        print(f"  Error: {e}")
    time.sleep(0.3)

print("\n" + "=" * 60)
print("STEP 10: ACCOUNTING - Payment Entries")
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
        print(f"  Created Payment Entry (Receive): {pe.name} - ${si.grand_total}")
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
        print(f"  Created Payment Entry (Pay): {pe.name} - ${pi.grand_total}")
    except Exception as e:
        print(f"  Error: {e}")
    time.sleep(0.3)

print("\n" + "=" * 60)
print("DEMO COMPLETE!")
print("=" * 60)
print("\nBrowse your ERPNext at http://localhost:8080")
print("Check these pages:")
print("  /app/lead            - 3 CRM Leads")
print("  /app/opportunity     - 3 Opportunities")
print("  /app/customer        - 4 Customers")
print("  /app/item            - 8 Items (Laptops, Monitors, Keyboards, etc.)")
print("  /app/warehouse       - Warehouses (Stores, WIP, Finished Goods)")
print("  /app/stock-entry     - Stock Entries (opening stock)")
print("  /app/quotation       - 2 Quotations")
print("  /app/sales-order     - 2 Sales Orders")
print("  /app/sales-invoice   - 2 Sales Invoices")
print("  /app/supplier        - 3 Suppliers")
print("  /app/material-request - 1 Material Request")
print("  /app/purchase-order  - 2 Purchase Orders")
print("  /app/purchase-invoice - 2 Purchase Invoices")
print("  /app/bom             - 1 Bill of Material")
print("  /app/work-order      - 1 Work Order (5 units)")
print("  /app/payment-entry   - Payment Entries (Receive & Pay)")

frappe.destroy()
