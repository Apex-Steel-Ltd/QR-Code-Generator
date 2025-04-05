# Copyright (c) 2025, mania and contributors
# For license information, please see license.txt
from qr_code.generate_qr_code.utils import get_qr_code
# import frappe
from frappe.model.document import Document


class QRCodeGenerator(Document):
	def before_save(self):
		"""Generate QR Code before saving the document."""
		if self.qr_code_data:
			self.qr_code = get_qr_code(self.qr_code_data)
		    
