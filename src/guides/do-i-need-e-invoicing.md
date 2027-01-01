---
title: "Do I need GST e-invoicing? The Rs 5 crore test, what it covers, and the 30-day limit"
slug: do-i-need-e-invoicing
meta_description: "Who must issue GST e-invoices (IRN) in India: the Rs 5 crore aggregate turnover test from 1 August 2023, which documents are covered, why B2C orders are not, who is exempt, and the 30-day reporting limit for Rs 10 crore and above."
date: 2027-01-01
author: RelicShift
status: draft (not published)
---

# Do I need GST e-invoicing? The Rs 5 crore test, what it covers, and the 30-day limit

E-invoicing means reporting an invoice to the government's Invoice Registration Portal (IRP) and printing the IRN and
signed QR code it returns on the invoice. For an online store the practical questions are short: does the rule apply
to my business, to which of my orders, and how quickly do I have to report them.

## Does it apply to my business?

Since **1 August 2023**, e-invoicing applies to registered businesses whose aggregate turnover exceeded **Rs 5 crore**.
Notification No. 10/2023-Central Tax replaced the words "ten crore rupees" with "five crore rupees" in the principal
notification (No. 13/2020-Central Tax). The test looks at **any preceding financial year from 2017-18 onwards**, so a
business that crossed Rs 5 crore once stays in, even if a later year was smaller.

Aggregate turnover is counted on your PAN across all your GST registrations, not per GSTIN.

## Which of my orders need an e-invoice?

Once the rule applies, it covers these documents:

- tax invoices for **B2B supplies** (buyer has a GSTIN);
- **credit notes and debit notes** on those supplies;
- **exports**, supplies to **SEZs** and deemed exports, with or without payment of tax.

**B2C orders are not covered.** An order from a consumer without a GSTIN gets your normal GST invoice. For a typical
online store, that means only the orders where the buyer entered a GSTIN at checkout, plus any exports.

## Who is exempt whatever the turnover

The exemption applies to the business as a whole:

- SEZ units (including free trade and warehousing zones);
- insurers, banking companies, financial institutions and NBFCs;
- goods transport agencies supplying road transport of goods;
- suppliers of passenger transport services;
- suppliers of admission to cinema in multiplex screens.

## What happens if an invoice isn't reported

Under Rule 48(5) of the CGST Rules, an invoice that should have been reported to the IRP and wasn't is not treated as
a valid tax invoice. The practical effect falls on your buyer: without a valid invoice they can't rely on it for input
tax credit. That's usually why B2B customers ask for the IRN.

## The 30-day limit for Rs 10 crore and above

GSTN's advisory of 5 November 2024 set a reporting window: from **1 April 2025**, businesses with an aggregate annual
turnover of **Rs 10 crore or more** can't report a document to the IRP if it is **more than 30 days old**. It applies to
invoices, credit notes and debit notes alike. An invoice dated 1 May must be reported by 31 May; after that the IRP
refuses it. Below Rs 10 crore there is no such window, but reporting at the time of invoicing is still the rule.

## Under Rs 5 crore and a customer wants an IRN

Businesses below the limit can report invoices voluntarily, and some larger buyers ask suppliers to do so. Whether
enabling it obliges you to report every B2B invoice is a point on which opinions differ, so confirm the position with
your accountant before you switch it on.

## Reporting without a paid GST Suvidha Provider

Businesses with a modest number of B2B invoices don't need a paid provider. The IRP accepts a JSON file through its
Bulk Upload page and returns the IRN, acknowledgement number and signed QR code for each invoice.

For WooCommerce stores, we make **E-Invoice Ready**, which builds that file from the order and its GST invoice, checks
it against the portal's rules (including the 30-day window), and prints the IRN and QR code on the invoice. **[E-Invoice
Ready Pro](https://joyelgeorge.gumroad.com/l/einvoice-ready-pro)** ($39 a year for one site) handles many invoices and
credit notes in one file and imports the portal's results back onto the orders. For accountants and agencies, the
**[multi-site plan](https://joyelgeorge.gumroad.com/l/einvoice-ready-pro-5-sites)** covers up to 5 sites for $99 a year.
More on the [e-invoicing for WooCommerce](https://relicshift.com/e-invoice-woocommerce/) page.

*This guide explains the rules as published in the sources below. It isn't tax advice.*

## Sources

- Notification No. 10/2023-Central Tax, 10 May 2023 (Rs 5 crore from 1 August 2023): https://gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf
- EY tax alert on Notification 10/2023 ("any preceding financial year from 2017-18 onwards"): https://www.ey.com/en_in/technical/alerts-hub/2023/05/cbic-lowers-turnover-threshold-for-e-invoicing-to-inr5-crores-with-effect-from-1-august-2023
- Commercial Tax Directorate, Government of West Bengal, e-invoice pamphlet (documents covered, B2C not covered, exempt entities, Rule 48(5)): https://comtax.wb.gov.in/GST/GST_Forms/e_invoice_pamphlet_English.pdf
- GSTN advisory of 5 November 2024 on the 30-day limit, as reported by Taxmann: https://www.taxmann.com/post/blog/time-limit-of-30-days-for-reporting-e-invoice-on-irp-portal-for-taxpayers-with-aato-of-10-crores-and-above-gstn-update/
