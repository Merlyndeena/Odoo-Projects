from odoo import models, fields, api
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):
    _inherit = "sale.order"

    division_id = fields.Many2one('gaat.sales.division', string="Division")




    @api.constrains('division_id')
    def _check_division_mandatory(self):
        company = self.env.user.company_id
        if company.division_applicable:
            for order in self:
                if not order.division_id:
                    raise ValidationError("Division is required for this sale order!")

