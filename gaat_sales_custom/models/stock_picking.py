# models/stock_picking.py
from odoo import models, fields

class StockPicking(models.Model):
    _inherit = "stock.picking"

    division_id = fields.Many2one('gaat.sales.division', string="Division")
