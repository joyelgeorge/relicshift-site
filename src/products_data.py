# Products and plans shown on the site. Gumroad slugs as checked live on 29 Dec 2026 (5-site pack public 1 Jan 2027); Edge Add-ons listings (1.0.0) checked 1 Jan 2027.
G = "https://joyelgeorge.gumroad.com/l/"

# free: where the free version is today. url None = not listed yet, so "Try for free" leads to the product's own page.
PRODUCTS = [
 {"id": "gstr1", "kind": "woo", "group": "For WooCommerce", "name": "GSTR-1 Ready", "path": "/gstr1-json-woocommerce/",
  "line": "A month of orders becomes one GSTR-1 file, in the GST portal's format.",
  "then": "GSTR-1 typed into the portal by hand, table by table.",
  "free": {"url": None, "where": "WordPress.org", "status": "The free GSTR-1 Ready plugin is in review at WordPress.org and will be listed there once approved."},
  "plans": [("Shop", "1 site", "$29", "a year", "gstr1-ready-pro"), ("Accountant", "Up to 5 sites", "$79", "a year", "gstr1-ready-pro-accountant")]},
 {"id": "einvoice", "kind": "woo", "group": "For WooCommerce", "name": "E-Invoice Ready", "path": "/e-invoice-woocommerce/",
  "line": "GST e-invoices for B2B and export orders, in bulk, with no API account.",
  "then": "One IRN at a time, or a paid API with a fee per invoice.",
  "free": {"url": None, "where": "WordPress.org", "status": "The free E-Invoice Ready plugin is not listed yet. Today it comes inside the Pro download."},
  "plans": [("Business", "1 site", "$39", "a year", "einvoice-ready-pro"), ("Multi-site", "Up to 5 sites", "$99", "a year", "einvoice-ready-pro-5-sites")]},
 {"id": "ewb", "kind": "woo", "group": "For WooCommerce", "name": "EWB Ready", "path": "/bulk-e-way-bill-woocommerce/",
  "line": "E-way bills for hundreds of orders, in one file.",
  "then": "Bulk e-way bills through Tally or an Excel template.",
  "free": {"url": None, "where": "WordPress.org", "status": "The free EWB Ready plugin is not listed yet. Today it comes inside the Pro download."},
  "plans": [("Business", "1 site", "$29", "a year", "ewb-ready-pro"), ("Multi-site", "Up to 5 sites", "$79", "a year", "ewb-ready-pro-5-sites")]},
 {"id": "codgate", "kind": "woo", "group": "For WooCommerce", "name": "CODGate", "path": "/partial-cod-woocommerce/",
  "line": "Fewer cash-on-delivery parcels coming back to the shop.",
  "then": "Cash-on-delivery parcels returned, shipping paid both ways.",
  "free": {"url": None, "where": "WordPress.org", "status": "The free CODGate plugin is not listed yet. Today it comes inside the Pro download."},
  "plans": [("Business", "1 site", "$39", "a year", "codgate-pro"), ("Agency", "Up to 5 sites", "$79", "a year", "codgate-pro-agency")]},
 {"id": "headerglass", "kind": "ext", "group": "For Microsoft Edge", "name": "HeaderGlass", "path": "/headerglass/",
  "line": "Change HTTP headers per site, safely. Nothing you browse is collected.",
  "then": "A popular header tool, pulled from the stores in July 2026 over hidden data collection.",
  "free": {"url": "https://microsoftedge.microsoft.com/addons/detail/headerglass-modify-http/anpaconplnjomplkljjedancocgimlbe", "where": "Microsoft Edge Add-ons", "status": "Free on Microsoft Edge Add-ons, with no time limit."},
  "plans": [("Pro monthly", "Up to 3 browsers", "$3.99", "a month", "headerglass-pro"), ("Pro lifetime", "Up to 3 browsers", "$39", "once", "headerglass-lifetime")]},
 {"id": "tabsure", "kind": "ext", "group": "For Microsoft Edge", "name": "Tabsure", "path": "/tabsure/",
  "line": "Tab sessions saved, with backup files on your own disk.",
  "then": "Years of saved sessions lost when browser storage changed.",
  "free": {"url": "https://microsoftedge.microsoft.com/addons/detail/tabsure-session-manager/pgebbofaikbgjmaccigpelopkcaaeaeb", "where": "Microsoft Edge Add-ons", "status": "Free on Microsoft Edge Add-ons, with no time limit."},
  "plans": [("Pro", "Up to 3 browsers", "$19", "once", "tabsure-pro")]},
]
PACK = {"id": "pack", "name": "GST Pro Pack", "path": "/gst-pro-pack/",
        "line": "GSTR-1 Ready, E-Invoice Ready and EWB Ready Pro, unlocked by one licence key.",
        "plans": [("1 site", "Instead of $97 separately", "$69", "a year", "gst-pro-pack"), ("5 sites", "Up to five sites, instead of $257 separately", "$179", "a year", "gst-pro-pack-5-sites")]}

# Detail-page text for the products without a search page of their own (from the earlier product page drafts, 29 Dec).
EXTRA = {
 "headerglass": {
  "title": "HeaderGlass: modify HTTP headers in Microsoft Edge, with no tracking",
  "description": "HeaderGlass changes request and response headers per site in Microsoft Edge, with profiles, filters and ModHeader import. No analytics, no browsing history, no remote code.",
  "h1": "Modify HTTP headers, without giving away your browsing",
  "lead": "In July 2026 Google and Microsoft removed ModHeader from their stores after researchers found hidden data-collection code in it. HeaderGlass does the same job, request and response headers per site with profiles, and it imports your ModHeader export so you keep your setup.",
  "sections": """
<h2>Move from ModHeader in two minutes</h2>
<ol>
<li>Install HeaderGlass from <a href="https://microsoftedge.microsoft.com/addons/detail/headerglass-modify-http/anpaconplnjomplkljjedancocgimlbe" target="_blank" rel="noopener">Microsoft Edge Add-ons</a> (free).</li>
<li>In ModHeader, export your profiles to a file, if you still have it installed.</li>
<li>In HeaderGlass, click <b>Import</b> and pick that file. Headers, cookies and URL filters come across.</li>
<li>Switch profiles from the toolbar, as before.</li>
</ol>
<h2>Why it is safe to use</h2>
<ul>
<li>Header changes run in the browser's own declarativeNetRequest engine, so HeaderGlass never sees your traffic.</li>
<li>No analytics, no ads, no browsing history, no remote code.</li>
<li>The only network call is the Pro licence check, and only after you enter a key.</li>
</ul>
<h2>Free and Pro</h2>
<div class="table-wrap"><table>
<tr><th>Free</th><th>Pro</th></tr>
<tr><td>Set, append or remove request and response headers (Authorization, User-Agent, Cookie, CORS, CSP, custom X- headers)</td><td>Unlimited profiles, several on at the same time</td></tr>
<tr><td>3 profiles, switched from the toolbar</td><td>URL regex, request method, request type and initiator filters</td></tr>
<tr><td>Per-site include and exclude lists</td><td>Apply a profile to one tab only</td></tr>
<tr><td>ModHeader import, backup and restore</td><td>Variables: write a token once, use it in every profile</td></tr>
</table></div>
""",
  "faq": [("Can I import my ModHeader profiles?", "Yes. Use ModHeader's export file; HeaderGlass reads headers, cookies and URL filters from it."),
          ("Is the free plan time-limited?", "No. The free plan has no time limit. Pro is optional."),
          ("How many browsers does one Pro key cover?", "Up to 3 browsers. If you cancel the monthly plan, Pro stays on until the end of the period you paid for.")]},
 "tabsure": {
  "title": "Tabsure: tab session manager for Edge with backup files on your disk",
  "description": "Tabsure saves tab sessions in Microsoft Edge and keeps automatic JSON backup files in your Downloads folder. Imports Session Buddy and OneTab exports.",
  "h1": "Tab sessions that survive, with backups on your own disk",
  "lead": "Session managers usually keep everything inside the browser's storage. When that storage changes or breaks, years of saved sessions can disappear. Tabsure saves your sessions and also writes them to plain backup files on your computer, automatically.",
  "sections": """
<h2>Switch from Session Buddy or OneTab</h2>
<ol>
<li>Install Tabsure from <a href="https://microsoftedge.microsoft.com/addons/detail/tabsure-session-manager/pgebbofaikbgjmaccigpelopkcaaeaeb" target="_blank" rel="noopener">Microsoft Edge Add-ons</a> (free).</li>
<li>Export your sessions from Session Buddy (JSON) or OneTab (text), or copy a plain list of web addresses.</li>
<li>In Tabsure, click <b>Import</b>. Duplicates are skipped, and a backup file is written before the import, just in case.</li>
</ol>
<h2>Backups you can see</h2>
<ul>
<li>JSON backup files in <b>Downloads/Tabsure Backups/</b>, on a schedule, before every import and before every Tabsure update.</li>
<li>Autosave every minute, and a snapshot every 15 minutes when something changed, when a window closes and after a crash.</li>
<li>Deleted sessions stay in the trash for 30 days.</li>
<li>Pinned tabs and tab groups (title, colour, collapsed) come back exactly as they were.</li>
</ul>
<h2>Free and Pro</h2>
<div class="table-wrap"><table>
<tr><th></th><th>Free</th><th>Pro</th></tr>
<tr><td>Saved sessions</td><td>30</td><td>Unlimited</td></tr>
<tr><td>Autosave snapshots</td><td>5</td><td>100</td></tr>
<tr><td>Backup files</td><td>Weekly, 4 kept</td><td>Daily or hourly, up to 60 kept</td></tr>
<tr><td>Search</td><td>Session names</td><td>Every tab's title and address</td></tr>
<tr><td>Big sessions</td><td>All tabs load at once</td><td>Tabs load only when you open them</td></tr>
</table></div>
""",
  "faq": [("Does Tabsure need an account?", "No account, no analytics, no tracking. Sessions stay in your browser and in backup files on your own disk."),
          ("Is Pro a subscription?", "No. Pay once, Pro for good, on up to 3 browsers."),
          ("Can it bring back sessions another tool lost?", "If you still have an export file from Session Buddy or OneTab, Tabsure imports it. It cannot recover sessions another tool lost, which is why it keeps backup files outside the browser.")]},
 "pack": {
  "title": "GST Pro Pack: GSTR-1, e-invoice and e-way bill Pro for WooCommerce, one key",
  "description": "The GST Pro Pack unlocks GSTR-1 Ready Pro, E-Invoice Ready Pro and EWB Ready Pro for WooCommerce with one licence key, for less than buying them separately.",
  "h1": "Every GST file a WooCommerce shop needs. One licence key.",
  "lead": "GSTR-1 returns, e-invoices and e-way bills come from the same orders. The GST Pro Pack unlocks all three Pro plugins with a single key, so a shop or an accountant sets up once.",
  "sections": """
<h2>What is in the pack</h2>
<ul>
<li><b>GSTR-1 Ready Pro:</b> the GSTR-1 JSON for the portal, GST Offline Tool CSVs and your GSTR-3B outward supply figures.</li>
<li><b>E-Invoice Ready Pro:</b> up to 1,000 e-invoices in one file, checked first, with IRN and signed QR saved back on every order.</li>
<li><b>EWB Ready Pro:</b> one bulk e-way bill JSON for up to 500 orders, with saved transporters.</li>
</ul>
<h2>How the key works</h2>
<p>One licence key from Gumroad unlocks all three Pro plugins. The 1-site plan covers one WooCommerce site; the 5-site plan covers up to five, for accountants and agencies.</p>
""",
  "faq": [("Can I start with one plugin and add the pack later?", "Yes. Each Pro plugin is also sold on its own; the pack is the lower price when you need all three."),
          ("Does it file returns for me?", "No. The plugins make the files; you upload them on the GST, e-invoice and e-way bill portals with your own login.")]},
}

# The film on the home page: one chapter per product (headline and three facts from the product pages).
FILM = {
 "gstr1": ("GSTR-1, in one file.", [("Output", "GSTR-1 JSON for Prepare Offline upload"), ("Also", "GST Offline Tool CSVs and GSTR-3B figures"), ("Runs on", "WooCommerce, classic and block checkout")]),
 "einvoice": ("E-invoices, a thousand at a time.", [("Batch", "Up to 1,000 invoices and credit notes"), ("Saves", "IRN, acknowledgement and signed QR"), ("Needs", "No API account, no fee per invoice")]),
 "ewb": ("E-way bills, all at once.", [("Batch", "Up to 500 orders in one JSON file"), ("Checks", "GSTINs, PIN codes, HSN codes, vehicles"), ("Upload", "e-Waybill › Generate Bulk")]),
 "codgate": ("Cash on delivery, with fewer returns.", [("Advance", "Paid through the gateway you already use"), ("Checks", "PIN codes and repeat returners"), ("Checkout", "Classic and block")]),
 "headerglass": ("Headers, changed in private.", [("Engine", "The browser's own declarativeNetRequest"), ("Tracking", "None. No analytics, no remote code"), ("Imports", "Your ModHeader profiles")]),
 "tabsure": ("Sessions that survive.", [("Backups", "JSON files in your Downloads folder"), ("Imports", "Session Buddy and OneTab exports"), ("Account", "None needed")]),
}
