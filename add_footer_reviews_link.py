#!/usr/bin/env python3
"""
Add Reviews link to footer Quick Links section on all pages.
"""

import os
import re

FOOTER_REVIEWS_JS = '''
            // Footer Reviews Link
            var footerReviewsLink = document.getElementById('footerReviewsLink');
            if (footerReviewsLink) {
                footerReviewsLink.addEventListener('click', function(e) {
                    e.preventDefault();
                    loadElfsightWidget();
                    openModal('reviewsModal');
                });
            }
'''

def fix_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content

    # Skip if already has footer reviews link
    if 'footerReviewsLink' in content:
        return False

    # 1. Add Reviews link to Quick Links section
    # Look for the pattern in footer Quick Links
    old_quick_links = '''<h3>Quick Links</h3>
                    <ul>
                        <li><a href="https://boschbergencounty.com/">Home</a></li>
                        <li><a href="https://boschbergencounty.com/nj/">Service Areas</a></li>
                        <li><a href="#contact">Schedule Service</a></li>
                        <li><a href="https://boschbergencounty.com/sitemap/">Sitemap</a></li>
                        <li><a href="https://boschbergencounty.com/privacy-policy/">Privacy Policy</a></li>
                        <li><a href="https://boschbergencounty.com/terms-of-service/">Terms of Service</a></li>
                    </ul>'''

    new_quick_links = '''<h3>Quick Links</h3>
                    <ul>
                        <li><a href="https://boschbergencounty.com/">Home</a></li>
                        <li><a href="https://boschbergencounty.com/nj/">Service Areas</a></li>
                        <li><a href="#contact">Schedule Service</a></li>
                        <li><a href="#" id="footerReviewsLink">Reviews</a></li>
                        <li><a href="https://boschbergencounty.com/sitemap/">Sitemap</a></li>
                        <li><a href="https://boschbergencounty.com/privacy-policy/">Privacy Policy</a></li>
                        <li><a href="https://boschbergencounty.com/terms-of-service/">Terms of Service</a></li>
                    </ul>'''

    content = content.replace(old_quick_links, new_quick_links)

    # 2. Add JavaScript for footer reviews link after openReviewsBtn handler
    if 'footerReviewsLink' not in content:
        # Try to insert after openReviewsBtn block
        content = re.sub(
            r"(// Open Reviews Modal button\s*var openReviewsBtn = document\.getElementById\('openReviewsBtn'\);\s*if \(openReviewsBtn\) \{\s*openReviewsBtn\.addEventListener\('click', function\(e\) \{\s*e\.preventDefault\(\);\s*loadElfsightWidget\(\);\s*openModal\('reviewsModal'\);\s*\}\);\s*\})\s*(\s*// Write Review Button)",
            r"\1" + FOOTER_REVIEWS_JS + r"\2",
            content
        )

    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

def main():
    base_dir = '/Users/globalaffiliate/bosch-bergen-county'
    updated = 0

    for root, dirs, files in os.walk(base_dir):
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        for filename in files:
            if filename.endswith('.html'):
                filepath = os.path.join(root, filename)
                # Skip index.html since we already updated it
                if filepath == os.path.join(base_dir, 'index.html'):
                    continue
                if fix_file(filepath):
                    updated += 1
                    print(f"Updated: {filepath}")

    print(f"\nTotal files updated: {updated}")

if __name__ == '__main__':
    main()
