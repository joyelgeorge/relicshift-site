# Copied unchanged from relicshift-site/src/build.py (main channel, 29 Dec 2026): the four
# WooCommerce search pages. The two Edge extension pages stay held until their Edge links exist.
GST_NOTE = ("Prices are in US dollars; in India, Gumroad shows the price in rupees at checkout. "
            "Gumroad handles payment and tax. Full refund if you reply to your receipt within 14 days.")

PAGES = [
{
 "slug": "gstr1-json-woocommerce",
 "product": "GSTR-1 Ready Pro",
 "category": "BusinessApplication",
 "title": "GSTR-1 JSON from WooCommerce orders in one click | GSTR-1 Ready",
 "description": "Make the GSTR-1 JSON file for the GST portal straight from your WooCommerce orders: B2B, B2CS, B2CL, credit notes, HSN summary and documents issued. Plus GST Offline Tool CSVs and GSTR-3B figures.",
 "h1": "GSTR-1 JSON from your WooCommerce orders, ready to upload",
 "lead": "Stop typing GSTR-1 by hand. GSTR-1 Ready turns a month of WooCommerce orders into one JSON file, built to the GST portal's Prepare Offline format and checked before you download it, for upload under Returns > GSTR-1 > Prepare Offline > Upload.",
 "offers": [("Shop, 1 site", "gstr1-ready-pro", "$29 a year", "29"),
            ("Accountant, up to 5 sites", "gstr1-ready-pro-accountant", "$79 a year", "79")],
 "sections": """
<h2>How to make the GSTR-1 JSON file from WooCommerce</h2>
<ol>
<li>Install GSTR-1 Ready and GSTR-1 Ready Pro, which both come in the Pro download. WooCommerce is the only other thing you need.</li>
<li>Click <b>Set up GST rates</b> once. CGST and SGST (or UTGST) apply in your own state, IGST everywhere else.</li>
<li>Add HSN or SAC codes to your products or categories. Customers can enter their GSTIN at checkout, and the plugin checks it.</li>
<li>At filing time, open <b>WooCommerce &gt; GST Returns</b>, pick the month and click <b>Download GSTR-1 JSON</b>.</li>
<li>On the GST portal, go to Returns, open GSTR-1, choose <b>Prepare Offline</b> and upload the file.</li>
</ol>
<h2>What goes into the file</h2>
<div class="table-wrap"><table>
<tr><th>GSTR-1 table</th><th>From your orders</th></tr>
<tr><td>4A B2B</td><td>Orders with a customer GSTIN</td></tr>
<tr><td>5 B2C (large)</td><td>Inter-state orders to consumers above Rs 1,00,000 (limit is a setting)</td></tr>
<tr><td>7 B2C (others)</td><td>All other consumer orders, net of credit notes</td></tr>
<tr><td>8 Nil-rated</td><td>Nil-rated and exempt items</td></tr>
<tr><td>9B Credit notes</td><td>Refunds on invoiced orders, registered and unregistered</td></tr>
<tr><td>12 HSN summary</td><td>Split into B2B and B2C, as the portal now asks</td></tr>
<tr><td>13 Documents issued</td><td>Invoice and credit note number ranges, cancelled ones counted</td></tr>
</table></div>
<h2>What the plugin does, and what Pro adds</h2>
<p>GSTR-1 Ready gives you GST rates, GSTIN at checkout, HSN codes, tax invoices numbered per financial year, credit notes, printable invoices and an on-screen GSTR-1 summary. <b>Pro adds the files you upload or hand over:</b></p>
<ul>
<li>The GSTR-1 JSON for the portal</li>
<li>GST Offline Tool CSV files (b2b, b2cl, b2cs, cdnr, cdnur, exemp, hsn, docs) in one zip</li>
<li>Your GSTR-3B outward supply figures (3.1(a), 3.1(c) and 3.2 by state)</li>
<li>Print every invoice and credit note of a month at once</li>
</ul>
""",
 "faq": [
  ("Does it file GSTR-1 for me?", "No. It makes the JSON file; you upload it on the GST portal and file there with your own login. Your orders never leave your website."),
  ("Which GSTR-1 tables are not covered yet?", "Exports (table 6A), SEZ supplies, e-commerce operator tables, amendments and debit notes. If you need those, add them on the portal after uploading."),
  ("Do I need the GST Offline Tool?", "No. The JSON uploads directly. The Offline Tool CSVs are there if your accountant prefers that route."),
  ("Which WooCommerce setups work?", "Classic and block checkout, and both order storage types (posts table and HPOS). Tested on WordPress 7.2 and WooCommerce 11.4."),
  ("I file for several clients. Which plan?", "The Accountant plan covers up to 5 WooCommerce sites with one licence key."),
 ],
 "related": ["bulk-e-way-bill-woocommerce", "e-invoice-woocommerce"],
},
{
 "slug": "bulk-e-way-bill-woocommerce",
 "product": "EWB Ready Pro",
 "category": "BusinessApplication",
 "title": "Bulk e-way bill generation from WooCommerce orders (JSON) | EWB Ready",
 "description": "Generate e-way bills in bulk for WooCommerce orders: one JSON file for up to 500 orders in the e-way bill portal's bulk format, checked against the portal's rules before you upload.",
 "h1": "Bulk e-way bills for WooCommerce orders, in one JSON file",
 "lead": "Most guides on bulk e-way bill generation assume Tally or an Excel template. If your shop runs on WooCommerce, EWB Ready builds the portal's bulk JSON straight from your orders and their GST invoices.",
 "offers": [("1 site", "ewb-ready-pro", "$29 a year", "29"),
            ("Up to 5 sites", "ewb-ready-pro-5-sites", "$79 a year", "79")],
 "sections": """
<h2>How to generate e-way bills in bulk from WooCommerce</h2>
<ol>
<li>Install the three plugins in the download: GSTR-1 Ready (makes the GST invoice), EWB Ready and EWB Ready Pro.</li>
<li>Save your transporter or vehicle once as a preset.</li>
<li>Open <b>WooCommerce &gt; E-way bills</b>. It lists every invoiced order in the period that needs an e-way bill, with what to fix on each one.</li>
<li>Select the orders (or use the bulk action on the Orders list) and download one JSON file, up to 500 orders.</li>
<li>On the e-way bill portal, go to <b>e-Waybill &gt; Generate Bulk</b> and upload the file.</li>
</ol>
<h2>Checked before you upload</h2>
<p>Each e-way bill is checked against the portal's rules first: GSTINs, PIN codes against states, HSN codes, transport mode and vehicle details, distance and invoice values. You fix problems in WooCommerce, not after the portal rejects the file.</p>
<h2>What the plugin does, and what Pro adds</h2>
<p>EWB Ready on its own handles one order at a time: an e-way bill box on the order, the same checks, a one-order JSON download, and the e-way bill number saved back and printed on the invoice. <b>Pro is for when you ship more than a few orders a day:</b></p>
<ul>
<li>One bulk JSON for up to 500 orders</li>
<li>The E-way bills page with every order still waiting for one</li>
<li>Saved transporters, applied to many orders at once</li>
<li>The e-way bill register as a CSV file for your accountant</li>
</ul>
""",
 "faq": [
  ("Does it generate e-way bills on the portal directly?", "No. It makes the bulk JSON file in the portal's format; you upload it yourself on the e-way bill portal. Nothing is sent from your website to the government."),
  ("Do I need GSTR-1 Ready too?", "Yes. EWB Ready uses the GST invoice that GSTR-1 Ready makes. All three plugins are in the Pro download."),
  ("Which orders need an e-way bill?", "Generally goods moved with a consignment value above Rs 50,000. The E-way bills page lists invoiced orders over the threshold so nothing is missed. Check your state's rules for intra-state movement."),
  ("Can I add the e-way bill number back to the order?", "Yes. Paste it in and it is saved on the order and printed on the tax invoice."),
 ],
 "related": ["gstr1-json-woocommerce", "e-invoice-woocommerce"],
},
{
 "slug": "e-invoice-woocommerce",
 "product": "E-Invoice Ready Pro",
 "category": "BusinessApplication",
 "title": "GST e-invoice (IRN) for WooCommerce: bulk upload JSON | E-Invoice Ready",
 "description": "Make GST e-invoices for WooCommerce B2B and export orders in bulk: IRP schema JSON checked against the portal's rules, split under 2 MB, then save IRN, acknowledgement and signed QR back on every order.",
 "h1": "GST e-invoices (IRN) for WooCommerce orders, in bulk",
 "lead": "If your turnover is above Rs 5 crore, your B2B invoices need an IRN. E-Invoice Ready builds the e-invoice JSON from your WooCommerce orders, checks it, and saves the IRN and signed QR back on each order.",
 "offers": [("1 site", "einvoice-ready-pro", "$39 a year", "39"),
            ("Up to 5 sites", "einvoice-ready-pro-5-sites", "$99 a year", "99")],
 "sections": """
<h2>How to generate e-invoices in bulk from WooCommerce</h2>
<ol>
<li>Install the three plugins in the download: GSTR-1 Ready, E-Invoice Ready and E-Invoice Ready Pro.</li>
<li>Open <b>WooCommerce &gt; E-invoices</b>. Every B2B and export invoice or credit note of the period that still needs an IRN is listed, with what to fix on each.</li>
<li>Download one file for up to 1,000 documents. It is split automatically into parts under the portal's 2 MB limit.</li>
<li>On the e-invoice portal, go to <b>e-Invoice &gt; Bulk Upload</b> and upload the file.</li>
<li>Download the portal's results and import them. IRN, acknowledgement number and date, and the signed QR are saved on every order at once and printed on the tax invoice.</li>
</ol>
<h2>Checked before the portal sees it</h2>
<p>Each e-invoice is checked against the portal's rules: GSTIN check digits, invoice number format, dates and the 30-day reporting rule, PIN codes against states, HSN codes, allowed tax rates, item limits and round-off. Discounts are spread into item lines so the tax matches the order.</p>
<h2>What the plugin does, and what Pro adds</h2>
<p>E-Invoice Ready on its own does one order at a time and prints the IRN and QR on the invoice. <b>Pro adds the bulk work:</b></p>
<ul>
<li>One file for up to 1,000 invoices and credit notes, split under 2 MB</li>
<li>Credit notes for refunds, linked to the original invoice</li>
<li>The E-invoices page with everything still waiting for an IRN</li>
<li>Bulk import of the portal's results</li>
<li>The e-invoice register as a CSV file for your accountant</li>
</ul>
""",
 "faq": [
  ("Who needs e-invoicing?", "Businesses whose aggregate turnover in any year since 2017-18 is above Rs 5 crore must issue e-invoices for B2B supplies and exports. B2C orders do not need an IRN, so the plugin skips them."),
  ("Does it talk to the IRP or need GSP API credentials?", "No. You upload the file on the portal yourself and import the results. No API account, no per-invoice fee, and your orders never leave your website."),
  ("Is the QR on the invoice the signed one?", "Yes. It prints the signed QR returned by the portal, and it scans back exactly."),
  ("Which schema does it use?", "The IRP e-invoice schema version 1.1."),
 ],
 "related": ["gstr1-json-woocommerce", "bulk-e-way-bill-woocommerce"],
},
{
 "slug": "partial-cod-woocommerce",
 "product": "CODGate Pro",
 "category": "BusinessApplication",
 "title": "Partial COD for WooCommerce: cut RTO with an advance | CODGate Pro",
 "description": "Reduce RTO on cash on delivery orders: take a partial COD advance online, hide COD from repeat returners, block risky PIN codes, auto-fill PIN at checkout and show a delivery check on product pages.",
 "h1": "Partial COD for WooCommerce: stop losing money on returned parcels",
 "lead": "Every COD parcel that comes back costs you shipping both ways. CODGate Pro asks risky COD shoppers to pay part of the order online first, so the courier collects only the balance and fewer orders return to origin.",
 "offers": [("1 site", "codgate-pro", "$39 a year", "39"),
            ("Agency, up to 5 sites", "codgate-pro-agency", "$79 a year", "79")],
 "sections": """
<h2>How partial COD works</h2>
<ol>
<li>A shopper picks cash on delivery. You decide when an advance is asked: every COD order, orders above a total, or only shoppers whose earlier COD orders came back.</li>
<li>They pay the advance (a percentage or a fixed amount) through the gateway you already use: Razorpay, PhonePe, Cashfree, PayU or any other.</li>
<li>The order gets an "Advance paid online" line, so the courier collects only the rest.</li>
<li>If the advance is not paid in time (24 hours by default), the COD order cancels itself and the stock goes back.</li>
</ol>
<h2>Other ways CODGate Pro cuts RTO</h2>
<ul>
<li><b>Repeat returner protection:</b> hide COD, or ask for an advance, when a shopper's earlier COD orders were returned.</li>
<li><b>PIN code checks:</b> refuse a PIN that belongs to another state, and optionally hide COD where India Post lists no delivery office.</li>
<li><b>PIN auto-fill:</b> type a 6-digit PIN and the state and city fill in, on classic and block checkout.</li>
<li><b>"Check delivery to your PIN" box</b> on product pages: place, COD yes or no, and usual delivery days.</li>
<li><b>Discount for paying online,</b> phone, email and PIN blocklists, a "Returned (RTO)" order status and a log of every hidden COD offer.</li>
</ul>
<h2>What CODGate does, and what Pro adds</h2>
<p>CODGate on its own decides when COD is offered: by order amount, PIN codes (exact, ranges or prefixes), your courier's PIN serviceability sheet, state, city, user role, shipping method and products, with an optional COD fee. It can import your rules from Smart COD for WooCommerce in one click. Pro adds everything above for Indian stores. Both plugins are in the download.</p>
""",
 "faq": [
  ("Do I need a new payment gateway for the advance?", "No. The advance is paid through whatever online gateway your store already has."),
  ("Does it work with the WooCommerce block checkout?", "Yes, block and classic checkout, and both order storage types (posts table and HPOS)."),
  ("Where does the PIN code data come from?", "India Post's All India Pincode Directory on data.gov.in, used under the Government Open Data License - India. It is stored inside the plugin, so no lookups go to an outside service."),
  ("Will it send my customer data anywhere?", "No. Orders and customers stay on your site. The only outside call is the licence check, which sends the licence key and product id to Gumroad."),
  ("I run stores for clients. Which plan?", "The Agency plan covers up to 5 sites with one licence key."),
 ],
 "related": ["gstr1-json-woocommerce"],
},
]
