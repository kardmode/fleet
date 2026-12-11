# -*- coding: utf-8 -*-
"""Custom fields on Vehicle that the production site has had since 2016 but fleet's own Vehicle doctype never carried.

They were made by hand in the desk, so a fresh site (a test or staging copy) had none of them and the Vehicle form,
the Vehicle Expiry Summary report and the Salik link broke. create_custom_fields only creates what is missing and
updates the rest to these same values, so running it on production changes nothing.
"""
from __future__ import unicode_literals

from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

CUSTOM_FIELDS = {
	"Vehicle": [
		{
			"fieldname": "status",
			"fieldtype": "Select",
			"label": "Status",
			"options": "Active\nInactive",
			"default": "Active",
			"insert_after": "cb1_details",
			"in_standard_filter": 1,
		},
		{
			"fieldname": "registration",
			"fieldtype": "Data",
			"label": "Registration",
			"insert_after": "sb_legal",
		},
		{
			"fieldname": "registration_expiry_date",
			"fieldtype": "Date",
			"label": "Registration Expiry Date",
			"insert_after": "registration",
			"in_list_view": 1,
		},
		{
			"fieldname": "salik_account",
			"fieldtype": "Link",
			"label": "Salik Account",
			"options": "Salik Accounts",
			"insert_after": "insurance_expiry",
		},
		{
			"fieldname": "salik_tag",
			"fieldtype": "Data",
			"label": "Salik Tag",
			"insert_after": "salik_account",
		},
	]
}


def after_migrate():
	create_custom_fields(CUSTOM_FIELDS, ignore_validate=True)
