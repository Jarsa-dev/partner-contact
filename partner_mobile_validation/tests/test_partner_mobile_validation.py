# Copyright 2026 Jarsa
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import TransactionCase


class TestPartnerMobileValidation(TransactionCase):
    def test_mobile_and_phone_are_independent(self):
        partner = self.env["res.partner"].create(
            {"name": "Partner", "phone": "+33 1 41 98 12 42"}
        )
        partner.mobile = "+33 6 12 34 56 78"
        self.assertEqual(partner.phone, "+33 1 41 98 12 42")
        self.assertEqual(
            partner.mobile_sanitized, partner._phone_format(fname="mobile")
        )
        self.assertEqual(
            self.env["res.partner"].search(
                [("phone_mobile_search", "=", "+33 6 12 34 56 78")]
            ),
            partner,
        )

    def test_only_partners_have_a_mobile(self):
        """hr.employee has mail.thread.phone too, and its users without HR access
        can only read the fields of hr.employee.public"""
        self.assertNotIn("mobile_sanitized", self.env["mail.thread.phone"]._fields)
