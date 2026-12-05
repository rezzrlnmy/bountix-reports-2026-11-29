"""Content for the Carbon Credit Verification Standards research report.

Sections are stored as a list of (kind, payload) tuples:
  'h1'  -> top-level section heading
  'h2'  -> subsection heading
  'p'   -> body paragraph
  'bullet'-> bullet list item
  'table'-> comparative table (payload = list of row lists)
  'quote'-> indented block quote (payload = (citation, text))
  'refs' -> reference entry list (payload = list of strings)
"""
SECTION_TITLES = {
    'exec_summary': 'Executive Summary',
    'intro': '1. Introduction',
    'bg': '2. Background and Context',
    'method': '3. Methodology',
    'frameworks': '4. Comparative Analysis of Verification Frameworks',
    'fs_verra': '4.1 Verified Carbon Standard (Verra)',
    'fs_gs': '4.2 Gold Standard',
    'fs_planvivo': '4.3 Plan Vivo',
    'fs_car': '4.4 Climate Action Reserve',
    'fs_ccer': '4.5 Chinese Certification of Carbon Emission Reduction (CCER)',
    'fs_cdm': '4.6 Joint Implementation and Clean Development Mechanism (JI/CDM)',
    'doublecount': '5. Double-Counting: Mechanisms, Risks, and Detection',
    'case_studies': '6. Case Study Evaluations',
    'assessment': '7. Comparative Assessment of Methodological Rigor',
    'recommendations': '8. Policy Recommendations for Purchasers',
    'conclusion': '9. Conclusion',
    'references': 'References',
    'appendix': 'Appendix: Glossary and Source Indexes',
}
