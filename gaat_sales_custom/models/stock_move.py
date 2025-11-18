
from odoo import models, fields,_


from odoo import models

class StockMove(models.Model):
    _inherit = 'stock.move'

    def _get_new_picking_values(self):
        vals = super()._get_new_picking_values()
        if self.sale_line_id and self.sale_line_id.order_id and self.sale_line_id.order_id.division_id:
            vals['division_id'] = self.sale_line_id.order_id.division_id.id
        return vals
