# Interface previews: each product doing its job, step by step. Elements with data-s="n" switch on at step n (site.js).
# Shown in simplified form; the names of screens and buttons follow the product pages.

FILE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 14l2 2 4-4"/></svg>'


def bar(url):
    return f'<div class="pv-bar"><i></i><i></i><i></i><span>{url}</span></div>'


def side(active, items=("Dashboard", "Orders", "Products", "GST Returns", "E-way bills", "E-invoices", "Settings")):
    return '<div class="pv-side">' + "".join(f'<b class="{"on" if t == active else ""}">{t}</b>' for t in items) + "</div>"


def wrap(name, steps, inner):
    return (f'<div class="pv" data-steps="{steps}" role="img" aria-label="{name}, shown in simplified form">{inner}</div>')


def rows(items, start, kind="st"):
    out = []
    for i, (label, before, after) in enumerate(items):
        s = start + i
        if kind == "box":
            out.append(f'<div class="pv-row" data-s="{s}"><i class="box"></i><span class="n">{label}</span><span class="st">{after}</span></div>')
        else:
            out.append(f'<div class="pv-row" data-s="{s}"><span class="n">{label}</span><span class="st">{after}</span></div>')
    return '<div class="pv-rows">' + "".join(out) + "</div>"


def gstr1():
    r = rows([("4A  B2B invoices", "", "Ready"), ("7  B2C (others)", "", "Ready"), ("9B  Credit notes", "", "Ready"),
              ("12  HSN summary", "", "Ready"), ("13  Documents issued", "", "Ready")], 1)
    main = (f'<div class="pv-main"><div class="pv-h"><strong>GST Returns</strong><span class="pv-sel">November</span></div>{r}'
            f'<span class="pv-btn" data-s="6">Download GSTR-1 JSON</span>'
            f'<div class="pv-chip" data-s="7">{FILE}<span>GSTR-1 file, November<small>Ready to upload on the GST portal</small></span></div></div>')
    return wrap("GSTR-1 Ready in WooCommerce", 7, bar("yourshop.in/wp-admin") + '<div class="pv-in">' + side("GST Returns") + main + "</div>")


def ewb():
    r = rows([("Order 1042 · Kochi", "", "Ready"), ("Order 1043 · Chennai", "", "Ready"), ("Order 1046 · Pune", "", "Ready"),
              ("Order 1049 · Jaipur", "", "Ready"), ("Order 1051 · Surat", "", "Ready")], 1, "box")
    main = (f'<div class="pv-main"><div class="pv-h"><strong>E-way bills</strong><span class="pv-sel">Saved transporter</span></div>{r}'
            f'<span class="pv-btn" data-s="6">Download bulk JSON</span>'
            f'<div class="pv-chip" data-s="7">{FILE}<span>Bulk e-way bill file<small>Upload under e-Waybill › Generate Bulk</small></span></div></div>')
    return wrap("EWB Ready in WooCommerce", 7, bar("yourshop.in/wp-admin") + '<div class="pv-in">' + side("E-way bills") + main + "</div>")


def einvoice():
    items = [("Invoice INV/26/0381", "IRN saved"), ("Invoice INV/26/0382", "IRN saved"), ("Credit note CN/26/0017", "IRN saved"),
             ("Invoice INV/26/0384", "IRN saved")]
    r = '<div class="pv-rows">' + "".join(
        f'<div class="pv-row" data-s="{4 + i}"><span class="n">{a}</span><i class="pv-qr" data-s="{4 + i}"></i><span class="st">{b}</span></div>'
        for i, (a, b) in enumerate(items)) + "</div>"
    main = (f'<div class="pv-main"><div class="pv-h"><strong>E-invoices</strong><span class="pv-sel">This period</span></div>'
            f'<div class="pv-chip" data-s="1">{FILE}<span>E-invoice file, checked<small>Upload under e-Invoice › Bulk Upload</small></span></div>'
            f'<span class="pv-btn" data-s="2">Import portal results</span>{r}</div>')
    return wrap("E-Invoice Ready in WooCommerce", 8, bar("yourshop.in/wp-admin") + '<div class="pv-in">' + side("E-invoices") + main + "</div>")


def codgate():
    main = ('<div class="pv-main" style="max-width:62%;margin:0 auto"><div class="pv-h"><strong>Checkout</strong><span class="pv-sel">Total ₹1,250</span></div>'
            '<div class="pv-field" data-s="1">PIN code<span class="pv-fill" data-s="1">682001</span></div>'
            '<div class="pv-field" data-s="2">City, state<span class="pv-fill" data-s="2">Kochi, Kerala</span></div>'
            '<div class="pv-opt"><i></i>Pay online now</div>'
            '<div class="pv-opt" data-s="3"><i></i>Cash on delivery</div>'
            '<div class="pv-note" data-s="4">Pay ₹200 online now and ₹1,050 to the courier.</div>'
            '<span class="pv-btn" data-s="5">Pay advance and place order</span></div>')
    return wrap("CODGate at a WooCommerce checkout", 6, bar("yourshop.in/checkout") + '<div class="pv-in">' + main + "</div>")


def headerglass():
    pop = ('<div class="pv-pop"><div class="pv-h"><strong style="font-size:3cqw">HeaderGlass</strong><span class="pv-tog" data-s="1"></span></div>'
           '<span class="pv-sel">Profile: Staging API</span>'
           '<div class="pv-kv" data-s="2"><b>Authorization</b> Bearer ••••••</div>'
           '<div class="pv-kv" data-s="3"><b>X-Env</b> staging</div>'
           '<div class="pv-kv" data-s="4"><b>Cache-Control</b> no-cache</div>'
           '<div class="pv-chip" data-s="5" style="font-size:2cqw">Only on api.example.com</div></div>')
    page = '<div class="pv-page"><i class="t"></i><i></i><i></i><i style="width:80%"></i><i></i><i style="width:60%"></i></div>'
    return wrap("HeaderGlass in Microsoft Edge", 6, bar("api.example.com") + page + pop)


def tabsure():
    cols = ["#2438D6", "#8A6D3B", "#3F7F6A", "#9A4B5C"]
    items = [("Research", "24 tabs"), ("Client project", "12 tabs"), ("Reading list", "8 tabs"), ("Travel plans", "6 tabs")]
    lst = "".join(f'<div class="pv-row" data-s="{i + 1}"><i class="pv-dot" style="background:{cols[i]}"></i><span class="n">{a}</span><span class="st">{b}</span></div>'
                  for i, (a, b) in enumerate(items))
    pop = (f'<div class="pv-pop" style="width:56%"><div class="pv-h"><strong style="font-size:3cqw">Tabsure</strong><span class="pv-sel">Save session</span></div>'
           f'<div class="pv-rows">{lst}</div></div>')
    page = '<div class="pv-page"><i class="t"></i><i></i><i></i><i style="width:80%"></i><i></i></div>'
    toast = '<div class="pv-toast" data-s="5">Backup saved to Downloads/Tabsure Backups</div>'
    return wrap("Tabsure in Microsoft Edge", 6, bar("edge://newtab") + page + pop + toast)


def pack():
    tiles = "".join(f'<div class="pv-tile" data-s="{i + 1}">{n}<span class="lk">Pro unlocked</span></div>'
                    for i, n in enumerate(["GSTR-1 Ready", "E-Invoice Ready", "EWB Ready"]))
    return wrap("GST Pro Pack", 5, bar("yourshop.in/wp-admin") + f'<div class="pv-pack" data-k="4">{tiles}</div>'
                + '<div class="pv-key" data-s="4">One licence key</div>')


PREVIEWS = {"gstr1": gstr1, "ewb": ewb, "einvoice": einvoice, "codgate": codgate, "headerglass": headerglass, "tabsure": tabsure, "pack": pack}


def preview(pid):
    return PREVIEWS[pid]()
