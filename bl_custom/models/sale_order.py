from odoo import fields, models

class SaleOrder(models.Model):
    _inherit = "sale.order"

    delivery_remarks = fields.Char(string="Delivery Remarks")
    standard_policy = fields.Text(string="Standard Policy")

    # def _prepare_invoice_line(self, order_line):
    #     res = super()._prepare_invoice_line(order_line)
    #     # Explicitly copy the binary image from sale order line
    #     res['image'] = order_line.image
    #     return res
