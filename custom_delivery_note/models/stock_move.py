from odoo import models, fields

class StockMove(models.Model):
    _inherit = 'stock.move'

    image = fields.Binary(
        related='sale_line_id.image',
        string='Product Image',
        store=False
    )
    description = fields.Text(
        related='sale_line_id.description',
        string='Description',
        store=False
    )
