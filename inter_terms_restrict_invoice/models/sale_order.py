# -*- coding: utf-8 -*-
# This module and its content is copyright of AGM Cart Trading WLL
# - © AGM Cart Trading WLL 2025. All rights reserved.


from odoo import fields, models


class SaleOrder(models.Model):
    """Inherits sale.order to remove narration from invoices"""

    _inherit = 'sale.order'

    def _prepare_invoice(self):
        invoice_vals = super(SaleOrder, self)._prepare_invoice()
        invoice_vals.pop('narration', None)
        return invoice_vals

