#!/usr/bin/env python3
import sys, os
os.chdir('/home/frappe/frappe-bench')
sys.path.insert(0, 'apps')
sys.path.insert(0, 'sites')
import frappe
frappe.init(site='frontend', sites_path='/home/frappe/frappe-bench/sites')
frappe.connect()
frappe.db.set_default("allow_login_as_guest", "1")
frappe.db.set_default("disable_signup", "1")
frappe.db.commit()
print("Guest access enabled, signup disabled.")
frappe.destroy()
