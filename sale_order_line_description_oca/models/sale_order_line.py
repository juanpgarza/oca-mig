from odoo import models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    def _compute_name(self):
        res = super()._compute_name()
        for line in self:
            if not line.product_id:
                continue
            product = line.product_id
            partner = line.order_id.partner_id
            if partner:
                product = product.with_context(lang=partner.lang)
            line.name = product.description_sale
        return res
