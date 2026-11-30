#!/usr/bin/env python3
"""
Add Reviews link to footer Quick Links section on all pages (version 2).
Uses regex to handle different Quick Links formats.
"""

import os
import re

def fix_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content

    # Skip if already has footer reviews link in HTML
    if 'id="footerReviewsLink"' in content:
        return False

    # Add Reviews link after Schedule Service in Quick Links section using regex
    # Pattern 1: Schedule Service followed by Sitemap
    content = re.sub(
        r'(<li><a href="#contact">Schedule Service</a></li>)\s*(<li><a href="https://boschbergencounty\.com/sitemap/">Sitemap</a></li>)',
        r'\1\n                        <li><a href="#" id="footerReviewsLink">Reviews</a></li>\n                        \2',
        content
    )

    # Pattern 2: Sitemap followed by Schedule Service (alternate order)
    if 'id="footerReviewsLink"' not in content:
        content = re.sub(
            r'(<li><a href="https://boschbergencounty\.com/sitemap/">Sitemap</a></li>)\s*(<li><a href="#contact">Schedule Service</a></li>)',
            r'\1\n                        \2\n                        <li><a href="#" id="footerReviewsLink">Reviews</a></li>',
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
