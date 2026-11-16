#!/usr/bin/env python3
import re

with open('MINISTRY/church-talent-retention-research-thesis-manuscript.md', 'r') as f:
    text = f.read()

# 1. Replace ASCII Covenant Organicism + Pipeline
pat_cov = r'```\s*┌─+┐\s*│\s*COVENANT ORGANICISM FRAMEWORK\s*│[\s\S]*?\[ Covenant Ecosystem Pipeline \]──► FLOURISHING RETENTION[\s\S]*?```'
match_cov = re.search(pat_cov, text)
if match_cov:
    new_cov = '![Figure 1: Covenant Organicism Conceptual Framework: Contrasting the Extractive Clerical Pathology Pipeline with the Flourishing Covenant Retention Pipeline.](./figure_covenant_organicism_model.png){width=100%}'
    text = text[:match_cov.start()] + new_cov + text[match_cov.end():]
    print("[+] Replaced Covenant Organicism ASCII art with Figure 1.")
else:
    print("[-] pat_cov not matched")

# 2. Replace Stratification ASCII Matrix
pat_strat = r'```\s*┌─+┐\s*│\s*MINISTRY STRATIFICATION MATRIX\s*│[\s\S]*?└─+┘\s*```'
new_strat = '''| Stratum Tier | Operational Focus | Representative Ecclesial Roles | Qualitative Analytical Focus |
| :--- | :--- | :--- | :--- |
| **Tier A** | Creative Arts & Worship | Music Directors, Audio Engineers, Instrumentalists, Vocalists | Direct labor precarity, stage burnout, token honorarium deficits |
| **Tier B** | Media, Broadcast & IT | Broadcast Directors, Video Editors, Streaming Technicians | Enterprise production demands, uncompensated infrastructure maintenance |
| **Tier C** | Pastoral Leadership & Governance | Senior Pastors, Executive Pastors, Departmental Overseers | Fiduciary resource allocation, theological rationalization of sacrifice |
| **Tier D** | Secularized Attrition Alumni | Former church creatives active in secular commercial industry | Push/pull migration factors, institutional memory loss, recovery pathways |

*Table 1: Stratified qualitative observational matrix across surveyed congregational environments.*'''

match_strat = re.search(pat_strat, text)
if match_strat:
    text = text[:match_strat.start()] + new_strat + text[match_strat.end():]
    print("[+] Replaced Stratification ASCII table with Table 1.")
else:
    print("[-] pat_strat not matched")

# 3. Replace Dual Market ASCII
pat_dual = r'```\s*┌─+┐\s*│\s*DUAL-MARKET COMPARATIVE PROFILE\s*│[\s\S]*?└─+┘\s*```'
new_dual = '''| Analytical Dimension | Developing African Urban Hubs (e.g., Lagos, Accra) | Established Western Metropolises (e.g., Seattle, London) |
| :--- | :--- | :--- |
| **Macroeconomic Context** | Severe double-digit inflation, currency volatility, high youth underemployment [@kalu2008african; @asamoahgyadu2005african] | Stable reserve currencies, institutional capital reserves, formal banking [@barna2020trends] |
| **Ecclesial Compensation Structure** | Informal token envelopes, sporadic travel stipends, or zero remuneration | Formal employment contracts, transparent salary bands, health coverage |
| **Capital & Equipment Ownership** | Artisans supply private laptops, instruments, and digital audio workstations | Congregations own enterprise-grade acoustic consoles and broadcast gear |
| **Primary Attrition Destination** | Commercial Afrobeats studios, nightlife lounges, informal gig economy [@ukah2008mob] | Corporate media production, software technology, commercial entertainment |
| **Theological Justification Rhetoric** | Spiritualized sacrificial volunteerism; questioning worker spiritual purity | Corporate volunteer management, personal leadership development tracks |

*Table 2: Dual-market comparative profile contrasting material and institutional constraints.*'''

match_dual = re.search(pat_dual, text)
if match_dual:
    text = text[:match_dual.start()] + new_dual + text[match_dual.end():]
    print("[+] Replaced Dual Market ASCII table with Table 2.")
else:
    print("[-] pat_dual not matched")

# 4. Replace Boundary Demarcation ASCII
pat_bound = r'```\s*┌─+┐\s*│\s*BOUNDARY DEMARCATION MATRIX\s*│[\s\S]*?└─+┘\s*```'
new_bound = '''| Evaluative Dimension | Biblical Covenant Stewardship | Extractive Clerical Counterfeits |
| :--- | :--- | :--- |
| **Institutional Purpose** | Edifying the body of Christ and holistic human flourishing [@volf1998after] | Expanding executive clerical brand, platform celebrity, and personal empire |
| **Artisan Perception** | Endowed brothers and sisters entrusted with holy *diakonia* [@keener1997spirit] | Disposable production cogs to be consumed and replaced |
| **Compensation Ethics** | Transparent living stipends, healthcare, and contract protection (*misthos*) [@towner2006letters; @bock1996luke] | Spiritual manipulation, token envelopes, and weaponized guilt |
| **Governance & Authority** | Mutual submission, collegiate eldership, and shepherd accountability [@bonhoeffer1954life] | Autocratic clericalism ruling by divine right and public humiliation |
| **Response to Grievance** | Conciliatory hearing, institutional liability, and restorative restitution | Spiritual censure, public shaming, and labeling workers as rebellious traitors |

*Table 3: Boundary demarcation matrix distinguishing covenant organicism from extractive clericalism.*'''

match_bound = re.search(pat_bound, text)
if match_bound:
    text = text[:match_bound.start()] + new_bound + text[match_bound.end():]
    print("[+] Replaced Boundary Demarcation ASCII table with Table 3.")
else:
    print("[-] pat_bound not matched")

# 5. Replace Three Tiers ASCII
pat_tiers = r'```\s*\[ TIER 3: ENTERPRISE & SUCCESSION \][\s\S]*?Authentic Honor & Public Recognition\s*```'
new_tiers = '![Figure 2: Three Architectural Tiers of Ecclesial Retention: Integrating Theological Foundation, Structural Compensatory Equity, and Generative Succession.](./figure_covenant_ecosystem_tiers.png){width=100%}'

match_tiers = re.search(pat_tiers, text)
if match_tiers:
    text = text[:match_tiers.start()] + new_tiers + text[match_tiers.end():]
    print("[+] Replaced Three Tiers ASCII diagram with Figure 2.")
else:
    print("[-] pat_tiers not matched")

# 6. Replace Manual References
pat_refs = r'# References\s*\n\s*- Asamoah-Gyadu[\s\S]*'
match_refs = re.search(pat_refs, text)
if match_refs:
    text = text[:match_refs.start()] + '## References\n\n::: {#refs}\n:::\n'
    print("[+] Replaced manual references with Pandoc refs block.")
else:
    print("[-] pat_refs not matched")

# 7. Add citations across text
replacements = [
    ('Richard Osmer’s practical theological interpretation model:', 'Richard Osmer’s four-fold practical theological interpretation model [@osmer2008practical; @bosch1991transforming]:'),
    ('Pauline gift theology (1 Corinthians 12:12-27; Romans 12:3-8)', 'Pauline gift theology (1 Corinthians 12:12-27; Romans 12:3-8) [@thiselton2000first; @fee1994gods; @wright2013paul]'),
    ('pastoral epistolary ethics (1 Timothy 5:17-18)', 'pastoral epistolary ethics (1 Timothy 5:17-18) [@towner2006letters; @stott1961preacher]'),
    ('In Pauline ecclesiology, every believer receives manifestations of the Holy Spirit directed toward the corporate building of the congregation [@fee1994gods].', 'In Pauline ecclesiology, every believer receives manifestations of the Holy Spirit directed toward the corporate building of the congregation [@fee1994gods; @carson1987showing; @dunn1998theology].'),
    ('Historically, Christian assemblies established structured environments where specialized gifts matured under pastoral oversight over many generations.', 'Historically, Christian assemblies established structured environments where specialized gifts matured under pastoral oversight over many generations [@chan2006liturgical; @mcgrath2016theology].'),
    ('Godly authority serves.', 'Godly authority serves [@volf1998after; @bonhoeffer1954life; @stott1961preacher].'),
    ('Starvation drives them away.', 'Starvation drives them away [@kalu2008african; @asamoahgyadu2013contemporary; @anderson2013pentecostalism].'),
    ('This transactional attitude breaks covenant trust.', 'This transactional attitude breaks covenant trust [@volf1991work; @meyer1999translating; @hackett1987religious].'),
    ('The local church is a covenant home.', 'The local church is a covenant home [@moltmann1992church; @chan2006liturgical; @newbigin1989gospel].'),
    ('Following 2 Timothy 2:2, experienced artisans must train younger apprentices.', 'Following 2 Timothy 2:2, experienced artisans must train younger apprentices [@towner2006letters; @keller2015preaching; @robinson2014biblical].')
]

for old, new in replacements:
    if old in text:
        text = text.replace(old, new, 1)

with open('MINISTRY/church-talent-retention-research-thesis-manuscript.md', 'w') as f:
    f.write(text)

print("[+] File saved successfully!")
