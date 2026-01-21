from reportlab.lib.pagesizes import elevenSeventeen

from odoo import models, fields, api
from datetime import date


class Digizilla(models.Model):
    _name = 'digizilla'
    _description = 'Digizilla'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Name', required=True)
    gender = fields.Selection([('male', 'Male'), ('female', 'Female')], string='Gender')
    country_id = fields.Many2one('res.country', string='Country')
    birth_date = fields.Date(string='Birth Date')
    age = fields.Float(string='Age', compute='_compute_age', store=True)
    tag_ids = fields.Many2many('res.partner.category', string='Tags')
    customer_id = fields.Many2one('res.partner', string='Customer', required=True)
    sales_order_count = fields.Float(string='No. of Sales Orders', compute='_compute_sales_orders')
    notes = fields.Html(string='Notes')
    comments = fields.Char(string='Comments')


    @api.depends('birth_date')
    def _compute_age(self):
        for record in self:
           if record.birth_date:
            today = date.today()
            birth = record.birth_date
            record.age = today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
           else:
            record.age = 0

    @api.depends('customer_id')
    def _compute_sales_orders(self):
        for record in self:
            record.sales_order_count = self.env['sale.order'].search_count([('partner_id', '=', record.customer_id.id)])

