---
title: "E-way bills for courier parcels from an online store: when you need one and who generates it"
slug: e-way-bill-courier-parcels-online-store
meta_description: "When an Indian online seller needs an e-way bill for a courier shipment: the Rs 50,000 consignment value (tax included), who fills Part A and Part B, the 50 km rule, validity, and the exceptions. With the CGST Rules text."
date: 2027-01-01
author: RelicShift
status: draft (not published)
---

# E-way bills for courier parcels from an online store: when you need one and who generates it

Most parcels an online store sends are well under the e-way bill limit, so the question only comes up now and then:
a large order, a bulk B2B dispatch, or stock moving to a warehouse. When it does, three points decide what to do: the
value that counts, who is responsible, and what the courier has to add.

This guide follows Rule 138 of the CGST Rules, 2017. It covers goods you ship from your own website or shop. It isn't
tax advice; your accountant can confirm anything specific to your goods or state.

## When an e-way bill is required

Rule 138(1) applies to "every registered person who causes movement of goods of consignment value exceeding fifty
thousand rupees". Three details follow from the wording.

- **"Exceeding":** a consignment of exactly Rs 50,000 is below the line. Rs 50,001 is above it.
- **Tax is included:** Explanation 2 to Rule 138(1) says the consignment value is the value declared in the invoice,
  bill of supply or delivery challan, and "also includes the central tax, State or Union territory tax, integrated tax
  and cess charged". An order with a taxable value of Rs 45,000 and 18% GST is Rs 53,100, so it needs one.
- **Exempt goods are left out:** the same Explanation excludes the value of exempt goods when one invoice carries both
  exempt and taxable items.

Several states have set a higher limit for movements that stay inside the state, so check your state GST department's
notification if most of your parcels are local.

## Two movements that need one at any value

Rule 138(1) has provisos for two inter-state cases that apply whatever the value:

- goods sent by a principal in one state to a **job worker** in another;
- **handicraft goods** moved from one state to another by a person who is exempt from GST registration.

Below the limit, the e-way bill is optional. You can still generate one if you want a record of the movement.

## Who generates it when a courier carries the parcel

The duty sits with the registered person who causes the movement, which for an online order is normally you, the
seller. The rule lets the courier do the paperwork on your behalf. The second proviso to Rule 138(1) reads:

> "where the goods to be transported are supplied through an ecommerce operator or a courier agency, on an
> authorization received from the consignor, the information in Part A of FORM GST EWB-01 may be furnished by such
> e-commerce operator or courier agency"

So there are two workable routes:

1. **You generate Part A** (invoice, buyer, delivery PIN code, HSN codes, values) with the courier's transporter ID,
   and the courier completes **Part B** (the vehicle) when the parcel is loaded.
2. **The courier generates it for you**, on your written authorisation. The responsibility remains yours, so keep the
   authorisation and check the e-way bill number against your invoice.

## The 50 km rule for Part B

You don't always have to fill Part B. The proviso to Rule 138(3) says Part B need not be furnished where the goods
travel up to 50 km within the state from your place of business to the transporter's place of business for onward
transport. A pickup to the courier's local hub usually fits this; the courier then adds Part B for the onward journey.

## How long it stays valid

Under Rule 138(10), an e-way bill for normal cargo is valid for one day for up to 200 km, plus one more day for every
200 km or part of it after that. A Kochi to Delhi road movement of about 2,700 km therefore has 14 days, counted from
when the e-way bill is generated.

## A quick checklist per order

| Question | If yes |
|---|---|
| Consignment value (with GST, without exempt items) above Rs 50,000? | E-way bill required |
| Inter-state dispatch to a job worker, or handicraft goods by an unregistered maker? | Required at any value |
| Courier picking up within 50 km, same state, for onward transport? | Part A with the courier's transporter ID is enough for that leg |
| Courier generating it for you? | Give written authorisation and keep a copy |

## Generating e-way bills from WooCommerce orders

For a shop that ships a few large orders a month, typing each e-way bill into the portal is manageable. It gets slow
when every B2B dispatch needs one, and the mistakes are the usual ones: a PIN code that doesn't match the state, a
missing HSN code, or an invoice number the portal refuses.

The portal accepts a JSON file under e-Waybill > Generate Bulk. We make **EWB Ready**, a WooCommerce plugin that builds
that file from the order and its GST invoice and checks it against the portal's rules before you upload. **[EWB Ready
Pro](https://joyelgeorge.gumroad.com/l/ewb-ready-pro)** ($29 a year for one site) puts many orders in one file, keeps
your couriers' transporter IDs, and lists every invoiced order still waiting for an e-way bill. For agencies and
accountants, the **[multi-site plan](https://joyelgeorge.gumroad.com/l/ewb-ready-pro-5-sites)** covers up to 5 sites
for $79 a year. More on the [bulk e-way bills for WooCommerce](https://relicshift.com/bulk-e-way-bill-woocommerce/) page.

## Sources

- Rule 138, CGST Rules 2017, as published by the Chhattisgarh State GST Department (Rule 138(1) with its provisos and Explanation 2; Rule 138(3) proviso; Rule 138(10) validity table): https://cggst.com/uploads/document/1754393662-rule-cgst-138.pdf
- CBIC, Chapter on Electronic Way Bill (Rule 138(1), optional generation below the limit): https://cbic-gst.gov.in/ewaybill-rules.html
