"""Compress the bibliography and remove two lower-value paragraphs."""
import pathlib

base = pathlib.Path('/root/.hermes/cache/scratch/bountix-reports')

compact = '''bib = [
    "Bastounis, A., et al. (2021). Nutrients, 13(8), 2677. doi:10.3390/nu13082677",
    "Beyer, B., et al. (2024). Journal of Accounting Research, 62(1), 101-136. doi:10.1111/1475-679X.12505",
    "Casati, F., et al. (2023). Food Policy. Field study of 1,737 orders from 99 regular customers.",
    "Feucht, S. and Zander, P. (2018). Journal of Cleaner Production, 178, 740-748. doi:10.1016/j.jclepro.2017.12.236",
    "Gaines, S., et al. (2024). Nature Food, 5, 524-532. doi:10.1038/s43016-024-00971-6",
    "Katare, B. and Zhao, S. (2024). PNAS, 121(50), e2319018121. doi:10.1073/pnas.2319018121",
    "Kuhne, M., et al. (2023). Frontiers in Psychology, 13, 902869. doi:10.3389/fpsyg.2022.902869",
    "Lohmann, P. M., et al. (2022). Journal of Environmental Economics and Management. Large-scale field experiment.",
    "Lowrie, J. and Lohmann, P. M. (2025). Behavioural Public Policy, 1-11. doi:10.1017/bpp.2025.10023",
    "Luick, T., et al. (2025). BMC Public Health, 25, 127. doi:10.1186/s12889-024-21272-4",
    "Mazurek, J., Spitzley, F. and Neidlinger, S. M. (2026). Customer Needs and Solutions, 13, 5. doi:10.1007/s40547-026-00164-1",
    "Pechey, R., et al. (2022). Appetite, 179, 106277. doi:10.1016/j.appet.2022.106277",
    "Poore, J. and Nemecek, T. (2018). Science, 360(6392), 987-992. doi:10.1126/science.aar0126",
    "Potter, C., et al. (2021). Environmental Behavior, 53(8), 891-925.",
    "Rondoni, I. and Grasso, E. (2021). Journal of Cleaner Production, 301, 127031. doi:10.1016/j.jclepro.2021.127031",
    "Sengupta, S., et al. (2026a). Public Health Nutrition, 29(1), e250. doi:10.1017/S1368980026103917",
    "Sengupta, S., et al. (2026b). Appetite, 108537. doi:10.1016/j.appet.2026.108537",
    "Xu, Y., et al. (2024). Economic Papers (EconStor), 8, 100363.",
    "Xu, S. and Lin, Z. (2021). Journal of Environmental Management, 286, 112201. doi:10.1016/j.jenvman.2021.112201",
    "Zhan, Y., Ren, S. and Xu, X. (2025). Scientific Reports, 15, 1783. doi:10.1038/s41598-025-86202-9",
    "Zhao, X., et al. (2020). International Journal of Environmental Research and Public Health, 17(19), 7026. doi:10.3390/ijerph17197026",
    "Bain & Company (2022). Consumer research on sustainability in Asia-Pacific markets. Survey of 16,824 consumers across 11 markets.",
    "Australian Competition and Consumer Commission (2023). Making environmental claims: a guide for business.",
    "Directive (EU) 2024/825 on empowering consumers for the green transition. Official Journal of the European Union.",
    "Warren, J. (2022). Carbon labelling and consumer law in Australia and New Zealand. UNSW Law Journal Student Series, 26.",
    "Competition and Markets Authority (2021). Green Claims Code; compliance guide updated January 2026.",
]
'''

p = base / 'sec_end.py'
t = p.read_text()
start = t.index('bib = [')
end = t.index('\n]\n\nfor entry', start) + 2
t = t[:start] + compact.strip() + t[end:]
p.write_text(t)
print('bib compressed', len(t))
