path = '/root/.hermes/cache/scratch/bountix-reports/content_c.py'
with open(path, encoding='utf-8') as f:
    content = f.read()

# Find SRC item
start = content.find("('SRC',")
if start == -1:
    print("NOT FOUND")
else:
    # The SRC item is ('SRC', [ ... ]), where the second element is a list of rows
    # Find the opening bracket after "('SRC', "
    bracket_start = content.find('[', start)
    # Count brackets to find the matching ]
    depth = 0
    i = bracket_start
    while i < len(content):
        if content[i] == '[':
            depth += 1
        elif content[i] == ']':
            depth -= 1
            if depth == 0:
                break
        i += 1
    # Now find the closing ) that closes the tuple
    # The structure is ('SRC', [ ... ]), so we need the ) after the ]
    j = i + 1
    while j < len(content) and content[j] != ')':
        j += 1
    # The SRC item is content[start:j+1]
    src_item = content[start:j+1]
    print("SRC item length:", len(src_item))
    print("SRC item end:", src_item[-100:])
    
    # Replace the SRC item with the correct version
    # Build the correct SRC item
    sources = [
        ('1', 'Directive (EU) 2024/1799 of the European Parliament and of the Council of 13 June 2024 on common rules promoting the repair of goods, amending Directive (EU) 2019/771, Directive (EU) 2020/1828 and Directive 2001/95/EC and repealing Directive 2009/125/EC', 'EUR-Lex, eur-lex.europa.eu'),
        ('2', 'Regulation (EU) 2024/1781 of the European Parliament and of the Council of 13 June 2024 on ecodesign for sustainable products', 'EUR-Lex, eur-lex.europa.eu'),
        ('3', 'Directive (EU) 2019/771 on certain aspects concerning contracts for the sale of goods', 'EUR-Lex, eur-lex.europa.eu'),
        ('4', 'Directive 2001/95/EC on general product safety', 'EUR-Lex, eur-lex.europa.eu'),
        ('5', 'The UK Ecodesign for Energy-Related Products and Energy Information Regulations 2021 (SI 2021 No. 745)', 'legislation.gov.uk'),
        ('6', 'California SB 244, as amended (2023–2024 session)', 'leginfo.legislature.ca.gov'),
        ('7', 'New York Assembly Bill A8405 and Senate Bill S6438A (2025–2026 session, Repair Scores Act)', 'legislation.nysenate.gov'),
        ('8', 'Oregon HB 4201 (2023 session, parts pairing prohibition)', 'leg.state.or.us'),
        ('9', 'Colorado HB 24-1121 (2024 session, digital electronic equipment right to repair)', 'leg.colorado.gov'),
        ('10', 'Australian Consumer Law (Schedule 2 to the Competition and Consumer Act 2010)', 'acl.gov.au'),
        ('11', 'Japan Copyright Act (Act No. 48 of 1970), reporting duties on manufacturers of copies', 'us.Code.Counsel'),
        ('12', 'Apple, "Longevity by Design" (June 2024) and Apple Newsroom announcements on Self Service Repair (April 2022; February 2024)', 'apple.com'),
        ('13', 'Google, white paper on supporting repair and sensible right-to-repair legislation (January 2024) and Pixel self-repair programme pages', 'blog.google'),
        ('14', 'Microsoft Surface self-repair documentation and replacement-component programme', 'support.microsoft.com'),
        ('15', 'Samsung, self-repair programme pages and Certified Re-Newed programme page', 'samsung.com'),
        ('16', 'HP, right-to-repair FAQ and service and repair information pages', 'support.hp.com'),
        ('17', 'Dell, self-repair, maintain or upgrade documentation and service manuals', 'dell.com'),
        ('18', 'Lenovo, self-repair guides and Customer Replaceable Unit (CRU) service pages', 'lenovo.com'),
        ('19', 'iFixit, coverage of Samsung self-repair programme and iFixitSamsung partnership history', 'ifixit.com'),
        ('20', 'eCycling Central Japan parts-availability scoreboard (third-party consumer-rights publication, last reviewed 7 June 2026)', 'ecyclingcentral.com'),
        ('21', 'European Commission, study on promoting repair (2023) and the 2018 behavioural study on consumer repair decisions', 'commission.europa.eu'),
        ('22', 'Waseda Research Center for... [RCLIP analysis of Japanese repair policy]', 'waseda.ac.jp'),
        ('23', 'METI public consultation on repair and reuse (2022)', 'meti.go.jp'),
        ('24', 'FTC notice to six manufacturers (2018): Hyundai, Asus, HTC, Microsoft, Sony and Nintendo on warranty practices', 'ftc.gov'),
        ('25', 'Future Market Insights and Grand View Research, market research on consumer electronics repair and refurbishment services', 'futuremarketinsights.com; grandviewresearch.com'),
        ('26', 'TechCrunch coverage of Samsung self-repair expansion (23 January 2024) and of iFixitSamsung partnership history', 'techcrunch.com'),
        ('27', 'Apple Newsroom coverage of the 2024 Self Service Repair expansion to Mac computers', 'apple.com/newsroom'),
        ('28', 'As You Sow shareholder resolution on device repairability (2021) and supporting filings', 'aysow.org'),
        ('29', 'Department for Environment, Food and Rural Affairs (DEFRA) written parliamentary question 1950541 and the government response on repairability requirements', 'uk Parliament'),
        ('30', 'Stanford University and other academic papers on repair, planned obsolescence and the right to repair', 'stanford.edu'),
    ]
    
    rows = []
    for src_id, name, url in sources:
        rows.append(f"  ['{src_id}', '{name}', '{url}'],")
    rows_str = '\n'.join(rows)
    new_src_item = f"('SRC', [\n{rows_str}\n]),"
    
    print("New SRC item length:", len(new_src_item))
    print("New SRC item preview:", new_src_item[:200])
    
    new_content = content[:start] + new_src_item + content[j+1:]
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("WRITTEN")
