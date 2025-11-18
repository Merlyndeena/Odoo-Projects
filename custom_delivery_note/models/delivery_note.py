from odoo import models, fields

class StockPicking(models.Model):
    _inherit = 'stock.picking'

    project = fields.Char(string='Project')
    attention = fields.Char(string='Attention')
    mobile = fields.Char(string='Mobile')
    incharge = fields.Char(string='In-charge')
    contact_no = fields.Char(string='Contact No.')
