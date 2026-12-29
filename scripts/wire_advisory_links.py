import glob
import re

# 1. Update jswebsite/ HTML files: add Advisory to desktop nav, mobile drawer, and footer
js_updated = 0
for fpath in glob.glob('jswebsite/**/*.html', recursive=True):
    norm = fpath.replace('\\', '/')
    if any(norm.endswith(skip) for skip in ['facility-advisory.html', 'admin.html', '404.html', 'portal.html']):
        continue
    depth = norm.count('/') - 1
    prefix = '../' * depth
    advisory_href = f'{prefix}facility-advisory'

    with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read()
    orig = text

    if 'facility-advisory' not in text:
        # Case A: index.html / experience.html floating nav
        target_idx_nav = '<li><a class="nav-item-link" href="industries.html">Industries Served</a></li>'
        if target_idx_nav in text:
            text = text.replace(
                target_idx_nav,
                target_idx_nav + '\n<li><a class="nav-item-link" href="facility-advisory">Advisory</a></li>',
                1,
            )

        # Case A mobile drawer
        target_idx_mob = '<span>🏢 Industries Served</span> <i class="fa-solid fa-chevron-right"></i>\n</a>'
        if target_idx_mob in text:
            text = text.replace(
                target_idx_mob,
                target_idx_mob + '\n<a class="mobile-drawer-link" href="facility-advisory">\n<span>🤝 Facility Advisory</span> <i class="fa-solid fa-chevron-right"></i>\n</a>',
                1,
            )

        # Case B: standard subpage nav (root or nested)
        target_sub_nav = f'<li><a class="nav-link" href="{prefix}industries.html">Industries</a></li>'
        target_sub_nav_act = f'<li><a class="nav-link active" href="{prefix}industries.html">Industries</a></li>'
        if target_sub_nav in text:
            text = text.replace(
                target_sub_nav,
                target_sub_nav + f'\n<li><a class="nav-link" href="{advisory_href}">Advisory</a></li>',
                1,
            )
        elif target_sub_nav_act in text:
            text = text.replace(
                target_sub_nav_act,
                target_sub_nav_act + f'\n<li><a class="nav-link" href="{advisory_href}">Advisory</a></li>',
                1,
            )

        # Footer link in jswebsite
        target_footer = f'<li><a href="{prefix}services/janitorial-services.html">Commercial Janitorial</a></li>'
        if target_footer in text:
            text = text.replace(
                target_footer,
                f'<li><a href="{advisory_href}" style="color:#FCD34D !important;font-weight:700;">Facility Advisory &amp; Consulting</a></li>\n' + target_footer,
                1,
            )

    if text != orig:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(text)
        js_updated += 1

# 2. Update website/ HTML files: add Facility Advisory & Consulting cross-link in footer
pws_updated = 0
for fpath in glob.glob('website/**/*.html', recursive=True):
    norm = fpath.replace('\\', '/')
    if any(norm.endswith(skip) for skip in ['admin.html', '404.html']):
        continue
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read()
    orig = text

    if 'facility-advisory' not in text:
        t1 = '<li><a href="https://hygeiaservices.com/" target="_blank" class="footer-nav-link" style="color:var(--brand-gold);font-weight:700;">🏢 Commercial Janitorial Services ↗</a></li>'
        r1 = t1 + '\n              <li><a href="https://hygeiaservices.com/facility-advisory" target="_blank" class="footer-nav-link" style="color:#FCD34D;font-weight:700;">🤝 Facility Advisory &amp; Consulting ↗</a></li>'
        if t1 in text:
            text = text.replace(t1, r1, 1)
        else:
            m = re.search(r'(<li><a[^>]+href="https://hygeiaservices\.com/?"[^>]*>.*?</a></li>)', text, re.IGNORECASE)
            if m:
                line = m.group(1)
                add_line = '<li><a href="https://hygeiaservices.com/facility-advisory" target="_blank" rel="noopener" style="color:#FCD34D;font-weight:700;">🤝 Facility Advisory &amp; Consulting ↗</a></li>'
                text = text.replace(line, line + '\n' + add_line, 1)

    if text != orig:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(text)
        pws_updated += 1

print(f'Updated {js_updated} jswebsite files and {pws_updated} website files.')
