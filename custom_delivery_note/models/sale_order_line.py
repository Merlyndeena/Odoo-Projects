from odoo import models, fields, api, _
from odoo.exceptions import ValidationError
import logging



_logger = logging.getLogger(__name__)



class SaleOrder(models.Model):
    _inherit = "sale.order.line"

    image = fields.Binary(string="Image", copy=False)



    order_date = fields.Datetime(
        string="Order Date",
        related="order_id.date_order",
        store=True,
    )
    customer_id = fields.Many2one('res.partner', related='order_id.partner_id', store=True)
    description=fields.Text(string="Description")

    def _prepare_invoice_line(self, **optional_values):
        res = super()._prepare_invoice_line(**optional_values)
        res['image'] = self.image
        return res


