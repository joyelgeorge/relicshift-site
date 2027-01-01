---
title: "B2B, B2C large or B2C small: which GSTR-1 table each WooCommerce order goes in"
slug: gstr1-tables-for-woocommerce-orders
meta_description: "A plain guide for Indian WooCommerce sellers: which GSTR-1 table each website order belongs in (4A, 5, 7, 8, 9B, 12, 13), the Rs 1 lakh B2C large limit, place of supply, refunds and due dates, with official GST sources."
date: 2026-12-29
author: RelicShift
status: draft (not published)
---

# B2B, B2C large or B2C small: which GSTR-1 table each WooCommerce order goes in

Your WooCommerce orders report shows sales. GSTR-1 wants the same sales split into tables, and each order belongs in
exactly one of them. Most mistakes sellers make come from three things: the B2C large limit changed in 2024, the place of
supply is the delivery state (not the billing state), and refunds are reported differently depending on the table the
original order went in.

This guide covers orders placed on your own website. Sales through Amazon, Flipkart and other marketplaces, exports
and SEZ sales have their own tables and are not covered here.

## The short answer

Ask three questions about each order:

1. **Did the buyer give a valid GSTIN?** Yes: **Table 4A (B2B)**, invoice by invoice.
2. **No GSTIN. Was it delivered to another state, with an invoice value above Rs 1,00,000?** Yes: **Table 5 (B2C large)**, invoice by invoice.
3. **Everything else to consumers:** **Table 7 (B2C others, often called B2CS)**, added up by state and tax rate, not invoice by invoice.

Nil-rated and exempt items go in **Table 8**. Refunds go in **Table 9B** or are netted in Table 7 (see below). Every
seller also fills **Table 12 (HSN summary)** and **Table 13 (documents issued)**.

| Order | Table | How it's reported |
|---|---|---|
| Buyer has a GSTIN (any state, any value) | 4A B2B | Each invoice, with the buyer's GSTIN |
| No GSTIN, delivered to another state, invoice value above Rs 1,00,000 | 5 B2C large | Each invoice |
| No GSTIN, delivered to another state, invoice value up to Rs 1,00,000 | 7 B2C others | Total per state and rate |
| No GSTIN, delivered in your own state, any value | 7 B2C others | Total per state and rate |
| Nil-rated, exempt or non-GST items | 8 | Totals |
| Refund on a B2B or B2C large invoice | 9B credit notes | Each credit note |
| Refund on a B2C small sale | 7 | Netted off the month's total |

## The Rs 1 lakh B2C large limit (it used to be Rs 2.5 lakh)

Until July 2024, only inter-state consumer invoices above Rs 2.5 lakh had to be listed one by one. Notification
No. 12/2024-Central Tax (10 July 2024) brought that down to **Rs 1 lakh**, and the GST portal's GSTR-1 manual applies
the new limit from the August 2024 return onward. Many older blog posts and some plugins still use Rs 2.5 lakh, so
check yours.

Two details catch people out:

- The limit is on the **invoice value**, which includes the tax, not just the taxable value.
- It applies only to **inter-state** sales. A Rs 3 lakh sale to a consumer in your own state still goes in Table 7.

## Place of supply: use the delivery address

Whether an order is "inter-state" depends on the place of supply. For goods that move, section 10(1)(a) of the IGST Act
says the place of supply is "the location of the goods at the time at which the movement of goods terminates for
delivery to the recipient". In WooCommerce terms that is the **shipping address state**, not the billing state. If an
order has no separate shipping address, the billing state is the delivery state.

This also decides the tax: a delivery in your own state carries CGST + SGST (or UTGST), a delivery elsewhere carries
IGST. If your store charges CGST + SGST on an order shipped to another state, both the invoice and the GSTR-1 figures
are wrong.

## A worked example

A seller in Kerala has these website orders in November:

| Order | Buyer | Delivered to | Invoice value | Goes in |
|---|---|---|---|---|
| #1041 | Company with a GSTIN | Karnataka | Rs 40,000 | 4A B2B (IGST) |
| #1042 | Consumer, no GSTIN | Tamil Nadu | Rs 1,20,000 | 5 B2C large (IGST) |
| #1043 | Consumer, no GSTIN | Maharashtra | Rs 2,500 | 7, Maharashtra row at that rate (IGST) |
| #1044 | Consumer, no GSTIN | Kerala | Rs 1,50,000 | 7, Kerala row (CGST + SGST): own state, so no B2C large |
| #1045 | Consumer, no GSTIN | Maharashtra | Rs 1,800, refunded in full | Netted off the Maharashtra row in Table 7 |

If #1042 were refunded, the seller would issue a credit note and report it in **Table 9B** as a credit note to an
unregistered person, because the original sat in Table 5. A refund on #1041 would be a credit note to a registered
person in Table 9B.

## Refunds and credit notes

- **B2C small (Table 7):** the portal's GSTR-1 FAQ says these "supplies net of debit notes and credit notes are reported",
  so you subtract refunds from that month's state-and-rate totals.
- **B2B and B2C large:** each credit note is reported separately in Table 9B.
- **Deadline:** section 34(2) of the CGST Act lets you declare a credit note no later than **30 November** after the end of
  the financial year of the original sale, or the date you file the annual return, whichever is earlier. A refund on a
  March 2026 sale must be in a return filed by 30 November 2026. After that, the tax on that sale can no longer be
  reduced by a credit note.

## Table 12: HSN summary, now split into B2B and B2C

From the May 2025 return, the portal shows Table 12 in two tabs, **B2B supplies** and **B2C supplies**, and the HSN code
must be picked from a dropdown rather than typed. How many digits you need depends on your aggregate annual turnover
(AATO): at least **4 digits up to Rs 5 crore** and at least **6 digits above Rs 5 crore**. So every product in your store
needs an HSN code, and each sale's HSN line has to land in the right tab.

## Table 13: documents issued

The GSTR-1 FAQ says that if you enter anything in Tables 4 to 10, 14 or 15, **Table 13 is compulsory**. It lists your
invoice and credit note number ranges for the month, with how many were cancelled. Number your invoices in an unbroken
series per financial year (a GST invoice number can be at most 16 characters) and this table is easy.

## When it's due

GSTR-1 is due on the **11th of the next month** for monthly filers, and on the **13th of the month after the quarter**
for quarterly filers.

## Doing it from WooCommerce without retyping

You can work all of this out from a spreadsheet export of your orders, but it means sorting every order by GSTIN, state
and invoice value each month, then adding up Table 7 per state and rate and building the HSN summary by hand.

We make a free plugin, **GSTR-1 Ready**, that does the sorting inside WooCommerce: it issues numbered GST invoices and
credit notes, collects and checks the buyer's GSTIN at checkout, and shows every table above filled in for any month,
with warnings for missing HSN codes and invalid GSTINs.

**[GSTR-1 Ready Pro](https://joyelgeorge.gumroad.com/l/gstr1-ready-pro)** ($29 a year for one shop) adds the files: the
GSTR-1 JSON you upload on the portal under Returns > GSTR-1 > Prepare Offline > Upload, the GST Offline Tool CSVs, and
your GSTR-3B outward supply figures. Accountants filing for several shops can use the
**[Accountant plan](https://joyelgeorge.gumroad.com/l/gstr1-ready-pro-accountant)** ($79 a year, up to 5 sites).
More on the [GSTR-1 JSON from WooCommerce](https://relicshift.com/gstr1-json-woocommerce/) page.

*This guide explains the rules as published on the official sources below. It isn't tax advice; check your first
return with your accountant.*

## Official sources

- GST portal user manual, Form GSTR-1 (tables 4A, 5, 7, 8, 9B, 12, 13; B2C large limit from August 2024; Table 12 tabs from May 2025): https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm
- GST portal FAQs on Form GSTR-1 (due dates, B2C small netted of credit notes, HSN digits by AATO, Table 13 compulsory): https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm
- Section 34, CGST Act 2017 (credit notes, 30 November limit): https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/acts/2017_CGST_act/active/chapter7/section34_v1.00.html
- Section 10, IGST Act 2017 (place of supply of goods): https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/acts/2017_IGST_Act/active/chapterv/section10_v1.00.html
- Notification No. 12/2024-Central Tax dated 10 July 2024 (B2C large limit Rs 2.5 lakh -> Rs 1 lakh), as reported by Taxscan: https://www.taxscan.in/gstn-issues-advisory-on-reporting-supplies-to-unregistered-dealers-in-gstr-1-gstr-5/433979
