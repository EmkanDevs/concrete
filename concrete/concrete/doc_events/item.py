import frappe
from frappe import _


def set_item_naming(doc, method=None):
	"""Build the Item Code as L1-L2-L3-SUBGROUP-NNNN before the Item is inserted.

	Item is named from its item_code (autoname = field:item_code), so setting
	item_code here is enough; the form shows a preview until save.
	"""
	l1 = (doc.custom_abbreviation_l1 or "").strip()
	l2 = (doc.custom_abbreviation_l2 or "").strip()
	l3 = (doc.custom_abbreviation_l3 or "").strip()
	abbr = (doc.custom_abbreviation or "").strip()

	if not all([l1, l2, l3, abbr]):
		frappe.throw(
			_("Cannot generate Item Code because one or more abbreviations are missing."),
			title=_("Missing Abbreviation"),
		)

	prefix = f"{l1}-{l2}-{l3}-{abbr}-"
	like_prefix = prefix.replace("\\", "\\\\").replace("%", r"\%").replace("_", r"\_")

	# Lock the last row for this prefix so two users saving at once get different numbers.
	last_item = frappe.db.sql(
		"""
		SELECT name
		FROM `tabItem`
		WHERE name LIKE %s
		ORDER BY name DESC
		LIMIT 1
		FOR UPDATE
		""",
		(like_prefix + "%",),
	)

	last_number = 0
	if last_item:
		try:
			last_number = int(last_item[0][0].rsplit("-", 1)[1])
		except (ValueError, IndexError):
			last_number = 0

	doc.item_code = f"{prefix}{last_number + 1:04d}"
