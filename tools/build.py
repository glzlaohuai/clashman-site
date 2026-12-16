#!/usr/bin/env python3
"""Generate the ClashMan site: landing page, privacy policy and support in English and Simplified Chinese.

Run from anywhere:  python3 tools/build.py
Set APP_STORE_URL once the app is public (until then the button says "coming soon"),
and update UPDATED when the privacy policy changes.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://clashman.hiimobapps.cn"
APP_STORE_URL = ""
UPDATED = "2026-12-16"
EMAIL = "494763134@qq.com"

LANGS = {
    "en": {"dir": "", "hreflang": "en", "label": "English", "og": "en_US"},
    "zh": {"dir": "zh/", "hreflang": "zh-Hans", "label": "简体中文", "og": "zh_CN"},
}

T = {
    "en": {
        "features": "Features", "support": "Support", "privacy": "Privacy", "language": "Language",
        "contact": "Contact",
        "home_title": "ClashMan: Rule-Based Proxy for iPhone and iPad",
        "home_desc": "ClashMan connects your iPhone and iPad to proxy servers you already use. Import a Clash profile, subscription or share link and route traffic by your own rules. No servers, accounts, ads or tracking.",
        "kicker": "Rule-based proxy client",
        "h1": "Your servers. Your rules.",
        "lead": "ClashMan connects your iPhone and iPad to proxy servers you already use. Import a Clash profile, an HTTPS subscription or a share link, pick a node and decide which traffic goes where.",
        "store": "Download on the App Store", "soon": "App Store — coming soon",
        "fine": "iPhone and iPad with iOS 17 or later. No servers are included.",
        "intro": "ClashMan is a client, not a VPN service. It has no servers, accounts or analytics of its own: profiles and credentials stay encrypted on your device, and your traffic goes only to the servers you choose.",
        "cards": [
            ("Import anything", "Clash YAML files, HTTPS subscriptions, single share links, base64 link lists, single-peer WireGuard files and QR codes from your photos. Usage and expiry appear when your provider reports them."),
            ("Modern protocols", "Shadowsocks, VMess, VLESS, Trojan, Hysteria 2, TUIC v5, WireGuard and AnyTLS, with verified TLS by default."),
            ("Route by rules", "Global or rule mode with DOMAIN, DOMAIN-SUFFIX, DOMAIN-KEYWORD, IP-CIDR, GEOIP, RULE-SET and MATCH rules, select, url-test and fallback groups, and Fake-IP DNS that keeps domain rules working."),
            ("See what happens", "Live speed with a one-minute chart, latency tests for any node and on-device diagnostics for DNS, connections and failed dials. Switch nodes while connected."),
        ],
        "split_h": "Private by design",
        "split_p": "Profiles and credentials are encrypted on your device and never uploaded. Traffic totals and diagnostics stay on it too. Your subscription host, proxy server and DNS provider receive only what their service needs, so choose providers you trust.",
        "pro_h": "ClashMan Pro — one purchase",
        "pro_items": ["Multiple profiles and automatic subscription updates", "Batch latency tests and sorting", "Custom routing rules on top of your profile", "Compare and roll back earlier subscription versions", "30-day traffic history"],
        "pro_fine": "Pro is a one-time in-app purchase with no subscription. Use ClashMan only with servers you are authorised to use.",
        "privacy_title": "Privacy Policy", "privacy_desc": "ClashMan keeps profiles and credentials encrypted on your device. The app has no server of its own, no accounts, no ads and no tracking.",
        "updated": "Last updated", "support_title": "Support",
        "support_desc": "Help with importing profiles, connecting, rules and ClashMan Pro.",
    },
    "zh": {
        "features": "功能", "support": "支持", "privacy": "隐私", "language": "语言",
        "contact": "联系",
        "home_title": "ClashMan：适用于 iPhone 与 iPad 的规则分流代理",
        "home_desc": "ClashMan 让 iPhone 和 iPad 连接你已有的代理服务器。导入 Clash 配置、订阅或分享链接，按自己的规则分流。不提供节点，没有账号、广告和追踪。",
        "kicker": "规则分流代理客户端",
        "h1": "自备节点，规则由你。",
        "lead": "ClashMan 让 iPhone 和 iPad 连接你已有的代理服务器。导入 Clash 配置、HTTPS 订阅或分享链接，选择节点，并决定哪些流量走哪里。",
        "store": "在 App Store 下载", "soon": "App Store · 即将上架",
        "fine": "支持 iOS 17 及以上的 iPhone 和 iPad。应用不提供节点。",
        "intro": "ClashMan 是客户端，而不是 VPN 服务。它没有自己的服务器、账号或统计分析：配置和凭据加密保存在设备上，流量只发往你选择的服务器。",
        "cards": [
            ("多种导入方式", "支持 Clash YAML 文件、HTTPS 订阅、单条分享链接、base64 链接列表、单节点 WireGuard 配置，以及相册中的二维码。服务商提供时显示剩余流量和到期时间。"),
            ("主流协议", "支持 Shadowsocks、VMess、VLESS、Trojan、Hysteria 2、TUIC v5、WireGuard 和 AnyTLS，默认校验 TLS 证书。"),
            ("按规则分流", "全局或规则模式，支持 DOMAIN、DOMAIN-SUFFIX、DOMAIN-KEYWORD、IP-CIDR、GEOIP、RULE-SET 和 MATCH 规则，select、url-test 与 fallback 策略组，以及保留域名信息的 Fake-IP DNS。"),
            ("运行一目了然", "实时速度与一分钟曲线、任意节点测速，以及 DNS、连接和拨号失败的本机诊断。连接中也可以切换节点。"),
        ],
        "split_h": "隐私优先",
        "split_p": "配置和凭据加密保存在设备上，从不上传；流量统计和诊断记录也只留在本机。订阅服务商、代理服务器和 DNS 服务商只会收到其服务所需的请求，请选择可信的服务。",
        "pro_h": "ClashMan Pro · 一次购买",
        "pro_items": ["多配置管理和订阅自动更新", "批量测速和延迟排序", "在原配置之上添加自定义分流规则", "订阅版本比较与回滚", "近 30 天流量统计"],
        "pro_fine": "Pro 为一次性应用内购买，无自动续费。请仅在获得授权的服务器上使用 ClashMan。",
        "privacy_title": "隐私政策", "privacy_desc": "ClashMan 将配置和凭据加密保存在你的设备上。应用没有自己的服务器，没有账号、广告和追踪。",
        "updated": "最后更新", "support_title": "支持",
        "support_desc": "关于导入配置、连接、规则和 ClashMan Pro 的帮助。",
    },
}

PRIVACY = {
    "en": [
        ("Summary", ["ClashMan is published by hiimobapps. It is a client for proxy and VPN servers that you provide; it does not include or sell any server. The app has no server of its own, no accounts, no advertising, no tracking and no third-party analytics, and we do not collect personal data."]),
        ("Data on your device", ["Profiles, subscription addresses, node credentials, custom rules and earlier profile versions are encrypted on your device with a key kept in its keychain. Settings, traffic totals, the 30-day traffic history and diagnostics are also stored only on your device. None of this is sent to us."]),
        ("Your connections", ["When you connect, ClashMan adds a VPN configuration to iOS and sends your traffic, according to your profile and rules, to the servers in your profile. Those servers and your DNS provider can see your IP address and the destinations you visit, as described in their own policies. We never see or log this traffic.",
                              "ClashMan also connects to the internet in these cases: it downloads a subscription from the HTTPS address you enter; it downloads rule sets that your profile references, directly or through your chosen server; in rule mode it may download a public list of mainland China IP ranges from raw.githubusercontent.com; and latency checks and automatic groups send an HTTPS request to www.apple.com through the server being tested. These hosts see your IP address as any website would."]),
        ("Purchases", ["ClashMan Pro is sold and restored by Apple through the App Store. The app receives only the verified status of your purchase and never sees your payment details."]),
        ("Permissions", ["iOS asks you once to allow ClashMan to add a VPN configuration. Choosing a file or a QR code image uses the system pickers, which share only the item you select. The app does not request location, contacts, camera, microphone or advertising-tracking access."]),
        ("Keeping and deleting data", ["You can delete a profile in the app at any time. Deleting the app removes its data and its VPN configuration. We hold no data about you, so there is nothing for us to export or delete."]),
        ("Children", ["ClashMan does not knowingly collect information from anyone, including children."]),
        ("Contacting us", [f'If you email us, we use your message only to reply, and you can ask us to delete it at any time. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.']),
        ("Changes", ["If this policy changes, the updated version will be posted on this page with a new date. If translations differ, the English version prevails."]),
    ],
    "zh": [
        ("概要", ["ClashMan 由 hiimobapps 发布，是一款连接你自备代理或 VPN 服务器的客户端，不包含也不出售任何服务器。应用没有自己的服务器，没有账号、广告、追踪或第三方统计分析，我们不收集个人数据。"]),
        ("保存在设备上的数据", ["配置、订阅地址、节点凭据、自定义规则和历史版本都使用保存在钥匙串中的密钥加密存放在你的设备上。设置、流量统计、近 30 天流量记录和诊断信息也仅保存在设备上，不会发送给我们。"]),
        ("你的网络连接", ["连接时，ClashMan 会在 iOS 中添加一个 VPN 配置，并按照你的配置和规则把流量发送到配置中的服务器。这些服务器和你的 DNS 服务商可以看到你的 IP 地址和访问目标，具体以其各自的政策为准。我们不会看到或记录这些流量。",
                         "此外，ClashMan 仅在以下情况联网：从你输入的 HTTPS 地址下载订阅；直接或通过你选择的服务器下载配置中引用的规则集；在规则模式下可能从 raw.githubusercontent.com 下载公开的中国大陆 IP 段列表；测速和自动策略组会通过被测服务器向 www.apple.com 发起 HTTPS 请求。这些主机会像访问任何网站一样看到你的 IP 地址。"]),
        ("购买", ["ClashMan Pro 通过 App Store 由 Apple 销售和恢复。应用只会收到经过验证的购买状态，不会接触你的付款信息。"]),
        ("权限", ["iOS 会询问一次是否允许 ClashMan 添加 VPN 配置。选择文件或二维码图片使用系统选择器，只会共享你选中的项目。应用不申请定位、通讯录、相机、麦克风或广告追踪权限。"]),
        ("保留与删除", ["你可以随时在应用中删除配置。删除应用会移除其数据和 VPN 配置。我们没有保存任何关于你的数据，因此无需导出或删除。"]),
        ("儿童", ["ClashMan 不会有意收集任何人（包括儿童）的信息。"]),
        ("联系我们", [f'如果你给我们发邮件，我们只会用你的邮件来回复，你可以随时要求我们删除。联系方式：<a href="mailto:{EMAIL}">{EMAIL}</a>。']),
        ("变更", ["本政策如有变更，更新后的版本将发布在本页并注明新的日期。各语言版本如有差异，以英文版为准。"]),
    ],
}

SUPPORT = {
    "en": {
        "lead": "Questions, problems or ideas? Email us and we will reply. If something is not working, tell us your device, iOS version and the node type, but never send passwords or subscription links.",
        "faq_h": "Common questions",
        "faq": [
            ("Does ClashMan include servers or a VPN service?", "No. ClashMan is a client. Import a profile, subscription or share link from a provider or server you are authorised to use."),
            ("Which formats can I import?", "Clash YAML files, HTTPS subscriptions, single share links (ss, vmess, vless, trojan, hysteria2, tuic, anytls), base64 link lists, single-peer WireGuard files and QR codes from your photos. Up to 16 MiB, 5,000 nodes, 256 groups and 50,000 rules."),
            ("Why is Rule mode unavailable for my profile?", "Some rule types, groups or options in your profile are not supported yet. ClashMan then offers Global mode and lists the items under Profiles → Global only. The saved profile is not changed."),
            ("I cannot connect. What should I check?", "Run a latency test for the node on the Proxies tab and try another node. Check that the subscription is current, that the server allows your device, and Settings → Diagnostics for DNS and dial failures. Disconnect before changing profiles, mode, DNS or certificate settings."),
            ("How do automatic subscription updates work?", "With Pro, subscriptions marked for automatic updates refresh about every six hours while the app is active or when iOS grants background time. You can always tap Update subscription."),
            ("What does ClashMan Pro add?", "Multiple profiles and automatic updates, batch latency tests and sorting, custom routing rules, comparison and rollback of earlier versions, and 30-day traffic history. It is a one-time purchase."),
            ("How do I restore my purchase?", "Open Settings in ClashMan and tap Restore purchases. Use the same Apple Account you bought with."),
            ("How do I remove the VPN configuration?", "Open the Settings app → General → VPN & Device Management → VPN and remove ClashMan, or delete the app."),
        ],
        "req_h": "Requirements",
        "req": "iPhone or iPad with iOS 17 or later. The app is available in English and Simplified Chinese.",
    },
    "zh": {
        "lead": "有问题、遇到故障或有建议？欢迎发邮件给我们。如果有功能不正常，请告诉我们设备型号、iOS 版本和节点类型，但请不要发送密码或订阅链接。",
        "faq_h": "常见问题",
        "faq": [
            ("ClashMan 提供节点或 VPN 服务吗？", "不提供。ClashMan 是客户端，请导入你有权使用的服务商或服务器提供的配置、订阅或分享链接。"),
            ("支持导入哪些格式？", "Clash YAML 文件、HTTPS 订阅、单条分享链接（ss、vmess、vless、trojan、hysteria2、tuic、anytls）、base64 链接列表、单节点 WireGuard 配置，以及相册中的二维码。上限为 16 MiB、5,000 个节点、256 个策略组和 50,000 条规则。"),
            ("为什么我的配置不能使用规则模式？", "配置中有暂不支持的规则类型、策略组或选项。此时 ClashMan 提供全局模式，并在“配置 → 仅全局模式”中列出这些项目，已保存的配置不会被修改。"),
            ("无法连接时应检查什么？", "在“节点”页对该节点测速并尝试其他节点；确认订阅已更新、服务器允许你的设备连接，并在“设置 → 诊断日志”查看 DNS 和拨号失败记录。切换配置、模式、DNS 或证书设置前请先断开连接。"),
            ("订阅自动更新如何工作？", "开通 Pro 后，开启自动更新的订阅会在应用处于前台或 iOS 允许后台运行时，大约每六小时更新一次。你也可以随时点击“更新订阅”。"),
            ("ClashMan Pro 包含什么？", "多配置管理和自动更新、批量测速和延迟排序、自定义分流规则、历史版本比较与回滚，以及近 30 天流量统计。一次购买，永久使用。"),
            ("如何恢复购买？", "在 ClashMan 的“设置”中点击“恢复购买”，并使用购买时的 Apple 账户。"),
            ("如何移除 VPN 配置？", "打开“设置”App → 通用 → VPN 与设备管理 → VPN，移除 ClashMan；或者直接删除应用。"),
        ],
        "req_h": "系统要求",
        "req": "运行 iOS 17 或更高版本的 iPhone 或 iPad。应用支持英文和简体中文。",
    },
}

PAGES = ["index.html", "privacy.html", "support.html"]


def esc(s):
    return html.escape(s, quote=True)


def url(lang, page):
    p = LANGS[lang]["dir"] + ("" if page == "index.html" else page)
    return f"{SITE}/{p}"


def head(lang, page, title, desc):
    t = LANGS[lang]
    prefix = "../" if t["dir"] else ""
    alts = "".join(f'<link rel="alternate" hreflang="{LANGS[l]["hreflang"]}" href="{url(l, page)}">\n' for l in LANGS)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": f"{SITE}/#website", "name": "ClashMan", "url": f"{SITE}/", "inLanguage": ["en", "zh-Hans"]},
        {"@type": "WebPage", "@id": url(lang, page) + "#webpage", "url": url(lang, page), "name": title, "description": desc,
         "inLanguage": t["hreflang"], "isPartOf": {"@id": f"{SITE}/#website"}}]}
    return f"""<!doctype html>
<html lang="{t['hreflang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url(lang, page)}">
{alts}<link rel="alternate" hreflang="x-default" href="{url('en', page)}">
<link rel="icon" href="{prefix}assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{prefix}assets/icon.png">
<meta name="theme-color" content="#F2F5F4" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0A1211" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ClashMan">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url(lang, page)}">
<meta property="og:locale" content="{t['og']}">
<meta property="og:image" content="{SITE}/assets/icon.png">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="{prefix}assets/styles.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
"""


def bar(lang, page):
    t, s = LANGS[lang], T[lang]
    prefix = "../" if t["dir"] else ""
    home = "./" if page != "index.html" else "./"
    items = "".join(
        f'<li><a href="{prefix}{LANGS[l]["dir"]}{page}" hreflang="{LANGS[l]["hreflang"]}" lang="{LANGS[l]["hreflang"]}"'
        + (' aria-current="true"' if l == lang else "") + f'>{LANGS[l]["label"]}</a></li>' for l in LANGS)
    return f"""<header class="bar"><div class="wrap bar-in">
<a class="brand" href="{home}"><img src="{prefix}assets/icon.png" alt="" width="32" height="32"><span>ClashMan</span></a>
<nav><a href="./#features">{s['features']}</a><a href="support.html">{s['support']}</a><a href="privacy.html">{s['privacy']}</a>
<details class="langs"><summary aria-label="{s['language']}">{t['label']}</summary><ul>{items}</ul></details></nav>
</div></header>
"""


def foot(lang):
    s = T[lang]
    return f"""<footer class="foot"><div class="wrap foot-in">
<span>© 2026 hiimobapps</span>
<span><a href="privacy.html">{s['privacy']}</a> · <a href="support.html">{s['support']}</a> · {s['contact']}: <a href="mailto:{EMAIL}">{EMAIL}</a></span>
</div></footer>
</body>
</html>
"""


def index(lang):
    s = T[lang]
    prefix = "../" if LANGS[lang]["dir"] else ""
    shot = "home-zh.png" if lang == "zh" else "home-en.png"
    shot2 = "proxies-zh.png" if lang == "zh" else "proxies-en.png"
    btn = (f'<a class="btn primary" href="{APP_STORE_URL}">{s["store"]}</a>' if APP_STORE_URL
           else f'<span class="btn primary soon" aria-disabled="true">{s["soon"]}</span>')
    cards = "".join(f"<article><h2>{esc(h)}</h2><p>{esc(p)}</p></article>" for h, p in s["cards"])
    pro = "".join(f"<li>{esc(i)}</li>" for i in s["pro_items"])
    return (head(lang, "index.html", s["home_title"], s["home_desc"]) + bar(lang, "index.html") + f"""<main>
<section class="hero"><div class="wrap hero-in">
<div><p class="kicker">{esc(s['kicker'])}</p><h1>{esc(s['h1'])}</h1><p class="lead">{esc(s['lead'])}</p>
<div class="actions">{btn}<a class="btn" href="support.html">{s['support']}</a></div><p class="fine">{esc(s['fine'])}</p></div>
<div class="phone"><img src="{prefix}assets/shots/{shot}" alt="" width="900" height="1956"></div>
</div></section>
<section class="wrap intro"><p>{esc(s['intro'])}</p>
<div class="grid" id="features">{cards}</div>
<div class="split"><div class="split-shot"><div class="phone"><img src="{prefix}assets/shots/{shot2}" alt="" width="900" height="1956" loading="lazy"></div></div>
<div><h2>{esc(s['split_h'])}</h2><p>{esc(s['split_p'])}</p></div></div>
<div class="pro"><div><h2>{esc(s['pro_h'])}</h2><ul>{pro}</ul></div><p class="fine">{esc(s['pro_fine'])}</p></div>
</section>
</main>
""" + foot(lang))


def privacy(lang):
    s = T[lang]
    body = "".join(f"<h2>{esc(h)}</h2>" + "".join(f"<p>{p}</p>" for p in ps) for h, ps in PRIVACY[lang])
    return (head(lang, "privacy.html", f"{s['privacy_title']} | ClashMan", s["privacy_desc"]) + bar(lang, "privacy.html")
            + f'<main class="wrap doc"><h1>{s["privacy_title"]}</h1><p class="sub">{s["updated"]}: {UPDATED}</p>{body}</main>\n' + foot(lang))


def support(lang):
    s, d = T[lang], SUPPORT[lang]
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in d["faq"])
    return (head(lang, "support.html", f"{s['support_title']} | ClashMan", s["support_desc"]) + bar(lang, "support.html")
            + f'<main class="wrap doc"><h1>{s["support_title"]}</h1><p class="lead">{esc(d["lead"])}</p>\n'
            + f'<p class="contact">{"邮箱" if lang == "zh" else "Email"}: <a href="mailto:{EMAIL}?subject=ClashMan">{EMAIL}</a></p>\n'
            + f'<h2>{esc(d["faq_h"])}</h2>{faq}\n<h2>{esc(d["req_h"])}</h2><p>{esc(d["req"])}</p></main>\n' + foot(lang))


def main():
    for lang, conf in LANGS.items():
        out = ROOT / conf["dir"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(index(lang), encoding="utf-8")
        (out / "privacy.html").write_text(privacy(lang), encoding="utf-8")
        (out / "support.html").write_text(support(lang), encoding="utf-8")
    urls = "".join(f"<url><loc>{url(l, p)}</loc></url>" for l in LANGS for p in PAGES)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print("built", ", ".join(LANGS))


if __name__ == "__main__":
    main()
