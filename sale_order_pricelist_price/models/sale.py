# -*- coding: utf-8 -*-
# License AGPL-3.0 or later (https://www.gnuorg/licenses/agpl.html).

from odoo import api, fields, models, _


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    pricelist_price_unit = fields.Float(
        compute="_compute_sale_price_uit"
    )

    def _compute_sale_price_uit(self):
        for record in self:
            pricelist_price_unit = record.product_id.with_context(pricelist=record.order_id.pricelist_id.id).price
            record.update({'pricelist_price_unit': pricelist_price_unit})
