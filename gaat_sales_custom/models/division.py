from odoo import models, fields

class GaatSalesDivision(models.Model):
    _name = "gaat.sales.division"
    _description = "Sales Division"

    name = fields.Char(string="Division Name")
