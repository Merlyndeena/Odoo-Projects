from odoo import models, fields

class SalesOrder(models.Model):
    _inherit = "sale.order"

    quotation_subject = fields.Char(string="Subject")
    quotation_introduction = fields.Char(string="Introduction")
