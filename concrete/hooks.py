app_name = "concrete"
app_title = "Concrete"
app_publisher = "EmkanDevs"
app_description = "Customizations"
app_email = "info@finbyz.tech"
app_license = "mit"

# Apps
# ------------------

required_apps = ["frappe/erpnext"]

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "concrete",
# 		"logo": "/assets/concrete/logo.png",
# 		"title": "Concrete",
# 		"route": "/concrete",
# 		"has_permission": "concrete.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/concrete/css/concrete.css"
# app_include_js = "/assets/concrete/js/concrete.js"

# include js, css files in header of web template
# web_include_css = "/assets/concrete/css/concrete.css"
# web_include_js = "/assets/concrete/js/concrete.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "concrete/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "concrete/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "concrete.utils.jinja_methods",
# 	"filters": "concrete.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "concrete.install.before_install"
# after_install = "concrete.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "concrete.uninstall.before_uninstall"
# after_uninstall = "concrete.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "concrete.utils.before_app_install"
# after_app_install = "concrete.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "concrete.utils.before_app_uninstall"
# after_app_uninstall = "concrete.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "concrete.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# Testing
# -------

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "concrete.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "concrete.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["concrete.utils.before_request"]
# after_request = ["concrete.utils.after_request"]

# Job Events
# ----------
# before_job = ["concrete.utils.before_job"]
# after_job = ["concrete.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"concrete.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []



# Item / Item Group customizations
# --------------------------------
doctype_js = {
	"Item": "public/js/item.js",
	# Journal Entry form script comes from mkan_customization (same logic); loading both
	# redeclares PARTY_REQUIRED_METHOD and breaks the form.
}

doc_events = {
	"Item": {"before_insert": "concrete.concrete.doc_events.item.set_item_naming"},
	"Journal Entry": {
		"before_validate": "concrete.concrete.doc_events.journal_entry.before_validate",
		"validate": [
			"concrete.concrete.doc_events.project_dimension_validation.validate",
			"concrete.concrete.doc_events.journal_entry.validate",
		],
	},
	"Payment Entry": {
		"validate": [
			"concrete.concrete.doc_events.project_dimension_validation.validate",
		],
	},
	"Purchase Invoice": {
		"validate": [
			"concrete.concrete.doc_events.project_dimension_validation.validate",
		],
	},
	"Purchase Receipt": {
		"validate": [
			"concrete.concrete.doc_events.project_dimension_validation.validate",
		],
	},
	"Sales Invoice": {
		"validate": [
			"concrete.concrete.doc_events.project_dimension_validation.validate",
		],
	},
	"Delivery Note": {
		"validate": [
			"concrete.concrete.doc_events.project_dimension_validation.validate",
		],
	},
}

override_whitelisted_methods = {
	"erpnext.accounts.doctype.journal_entry.journal_entry.get_account_details_and_party_type": "concrete.concrete.override.journal_entry.get_account_details_and_party_type",
}


# Patch ERPNext's party-type validation so accounts flagged "Require Party in Journal Entry"
# accept their Required Party Type, and blank-Account-Type accounts block a party.
from concrete.concrete.override.journal_entry import apply_monkey_patches  # noqa: E402

apply_monkey_patches()


# Fixtures: Concrete accounting setup from TASK42541 (dimensions, fields, rules, approval workflows).
# The workflow_transitions app creates each workflow's server and client scripts when the workflow is saved,
# so only the one extra script is listed here.
fixtures = [
	{"dt": "Workflow State", "filters": [["name", "in", [
				"Approved",
				"Cancel",
				"Cancelled",
				"Draft",
				"Pending",
				"Pending Approval",
				"Pending Approval (Accounting)",
				"Rejected",
			]]]},
	{"dt": "Workflow Action Master", "filters": [["name", "in", [
				"Approve",
				"Cancel",
				"Reject",
				"Review",
				"Send for Approval",
			]]]},
	{"dt": "Accounting Dimension", "filters": [["name", "in", [
				"Region Location",
				"Asset",
				"Task",
				"Employee",
				"Department",
			]]]},
	{"dt": "Custom Field", "filters": [["name", "in", [
				"Sales Invoice-custom_cpc_recovery_shortfall_reason",
				"Sales Invoice-custom_advance_payment_amount",
				"Sales Order-custom_advance_amount",
				"Payment Entry Reference-net_total",
				"Sales Order-retention_amount",
				"Payment Entry-custom_payment_reference_doctype",
				"Payment Entry-custom_payment_reference_name",
				"Stock Entry-custom_reference_documents",
				"Stock Entry-custom_remark",
				"Accounting Entry-accounting_dimensions_section",
				"Accounting Entry-department",
				"Accounting Entry-region_location",
				"Accounting Entry-asset",
				"Accounting Entry-custom_column_break_mtjuy",
				"Accounting Entry-employee",
				"Accounting Entry-task",
				"Accounting Entry Detail-accounting_dimensions_section",
				"Accounting Entry Detail-region_location",
				"Accounting Entry Detail-asset",
				"Accounting Entry Detail-task",
				"Journal Entry-workflow_state",
				"Payment Entry-workflow_state",
				"Payment Entry-workflow_progress",
				"Payment Entry-custom_html",
				"Payment Entry-invoice_released_memo",
				"Sales Invoice-workflow_state",
				"Sales Invoice-workflow_progress",
				"Sales Invoice-custom_html",
				"Sales Invoice-retention_recovery",
				"Sales Invoice-total_deductions",
				"Sales Order-workflow_state",
				"Sales Order-workflow_progress",
				"Sales Order-custom_html",
				"Process Payment Reconciliation-workflow_state",
				"Process Payment Reconciliation-workflow_progress",
				"Process Payment Reconciliation-custom_html",
				"Purchase Invoice-invoice_released_memo",
				"Payment Entry-state_change",
				"Payment Entry-userdetail_workflow",
				"Sales Invoice-state_change",
				"Sales Invoice-userdetail_workflow",
				"Sales Order-state_change",
				"Sales Order-userdetail_workflow",
				"Process Payment Reconciliation-state_change",
				"Process Payment Reconciliation-userdetail_workflow",
				"Journal Entry Account-custom_project_name",
			]]]},
	{"dt": "Property Setter", "filters": [["name", "in", [
				"Journal Entry Account-asset-hidden",
				"Journal Entry Account-region_location-hidden",
				"Purchase Receipt-set_warehouse-reqd",
				"Purchase Receipt-supplier_delivery_note-reqd",
			]]]},
	{"dt": "Workflow", "filters": [["name", "in", [
				"Journal Entry Approval",
				"Payment Entery Approval",
				"Sales Invoice Approval",
				"Sales Order",
				"Payment Reconciliation Approval",
			]]]},
	{"dt": "Server Script", "filters": [["name", "in", ["Delete Reminder For Payment Entry"]]]},
]
