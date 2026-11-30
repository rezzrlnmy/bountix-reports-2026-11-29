#!/usr/bin/python3
# Build the UHI comparative policy report PDF for bounty cmx2mo9tp01j3kc2por9uuz1q.
import os, csv, copy
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, PageBreak, Table, TableStyle, KeepTogether, Flowable, NextPageTemplate)
from reportlab.pdfbase import pdfmetrics

OUT = '/root/.hermes/cache/scratch/bountix-reports/bountix_cmx2mo9tp01j3kc2por9uuz1q.pdf'
CSVP = '/root/.hermes/cache/scratch/bountix-reports/bountix_cmx2mo9tp01j3kc2por9uuz1q_sources.csv'
BOUNTY = 'cmx2mo9tp01j3kc2por9uuz1q'

# ---------------------------------------------------------------- sources
# (id, short name, full citation, url) - URLs taken from live web_search/web_extract results.
SOURCES = [
 (1,'Toronto Green Roof Bylaw','City of Toronto. City of Toronto Green Roof Bylaw (accessed 2026).','https://www.toronto.ca/city-government/planning-development/official-plan-guidelines/green-roofs/green-roof-bylaw/'),
 (2,'Toronto Tree Planting Strategy','City of Toronto. Tree Planting Strategy (2021).','https://www.toronto.ca/legdocs/mmis/2021/ie/bgrd/backgroundfile-173554.pdf'),
 (3,'Toronto canopy target','City of Toronto. Actions to Reaffirm Toronto\'s Tree Canopy Target (2021).','https://www.toronto.ca/legdocs/mmis/2021/ie/bgrd/backgroundfile-173560.pdf'),
 (4,'Toronto canopy 2025','City of Toronto. Strengthening Toronto\'s Tree Canopy (2025).','https://www.toronto.ca/legdocs/mmis/2025/ie/bgrd/backgroundfile-253231.pdf'),
 (5,'Toronto Eco-Roof review','City of Toronto. Eco-Roof Incentive Program Review and Update (2016).','https://www.toronto.ca/legdocs/mmis/2016/pg/bgrd/backgroundfile-97954.pdf'),
 (6,'Toronto climate risks','City of Toronto. Toronto\'s Climate Risks: Understanding Vulnerability Today (2025).','https://www.toronto.ca/wp-content/uploads/2025/11/97d0-Summary-ReportTorontos-Climate-Risks-Understanding-Vulnerability-Today-Preparing-for-Tomorrow-.pdf'),
 (7,'Phoenix Cool Pavement Program','City of Phoenix. Cool Pavement Program (accessed 2026).','https://www.phoenix.gov/administration/departments/streets/initiatives/pavement-maintenance/cool-pavement-program.html'),
 (8,'Phoenix ASU phase II release','City of Phoenix. ASU and City Officials Reveal Phase II Cool Pavement Results (2024).','https://www.phoenix.gov/newsroom/street-transportation-department-news/3248.html'),
 (9,'Phoenix-ASU phase II report','City of Phoenix and Arizona State University. Cool Pavement Phase 2 Report (2024).','https://web-prod.phoenix.gov/content/dam/phoenix/streetssite/documents/cool-pavement/CoolPavement_Phase2_Report_FINALOct24.pdf'),
 (10,'Phoenix Tree and Shade Plan','City of Phoenix. Tree and Shade Master Plan (2010).','https://www.phoenix.gov/content/dam/phoenix/streetssite/documents/shade-master-plan/tree%20and%20shade%20master%20plan.pdf'),
 (11,'Phoenix canopy map','City of Phoenix. Tree Canopy Cover Map (accessed 2026).','https://www.phoenix.gov/content/dam/phoenix/parkssite/documents/pks_forestry/pks_forestry_map_tree_canopy.pdf'),
 (12,'Barcelona Climate Plan','Barcelona City Council. Climate Plan 2018-2030 (2018).','https://www.barcelona.cat/barcelona-pel-clima/sites/default/files/climate_plan_maig.pdf'),
 (13,'Barcelona emergency plan','Barcelona City Council. Climate Emergency Action Plan (2021).','https://www.barcelona.cat/barcelona-pel-clima/sites/default/files/plaaccioemergenciaclimatica_2021nov_en.pdf'),
 (14,'Barcelona green roof subsidy','Barcelona City Council. Green Roof Competition: subsidy FAQ (2020).','https://ajuntament.barcelona.cat/ecologiaurbana/sites/default/files/FAQs_GreenRoofCompetition.pdf'),
 (15,'Barcelona green roofs page','Barcelona City Council. Green roofs, walls and dividing walls (accessed 2026).','https://ajuntament.barcelona.cat/espaisverds/en/parks-and-gardens/other-green-spaces-city'),
 (16,'ForestaMi fund','Comune di Milano. ForestaMi fund: 3 million trees by 2030 (2020).','https://www.comune.milano.it/-/verde.-nasce-il-fondo-forestami-obiettivo-3-milioni-di-alberi-entro-il-2030'),
 (17,'Milan new trees 2020-21','Comune di Milano. Nuovi alberi 2020-2021 (2021).','https://www.comune.milano.it/aree-tematiche/verde/manutenzione-progettazione/nuovi-alberi-2020-2021'),
 (18,'Milan refreshing programme','Comune di Milano. Milano Piu Fresca, Piano Aria e Clima (accessed 2026).','https://www.comune.milano.it/web/milano-cambia-aria/-/milano-piu-fresca-opportunita-per-imprese-e-cittadini'),
 (19,'Milan Air and Climate Plan','Comune di Milano. Piano Aria e Clima, preliminary plan document (2020).','https://www.comune.milano.it/documents/20126/126287263/VAS_PAC_Documento+preliminare+di+piano.pdf/85e34bb6-3b38-fae3-225a-6534e950a6b0?t=1593788559259'),
 (20,'Forestami 300k and grant','Comune di Milano. Forestami 300,000 trees and 2.3 million euro grant (2021).','https://www.comune.milano.it/-/forestami.-arriva-il-traguardo-dei-300.000-alberi-piantati-e-citta-metropolitana-di-milano-si-aggiudica-2-milioni-e-trecentomila-euro-per-piantare-oltre-30-mila-alberi'),
 (21,'NParks SGIS','National Parks Board Singapore. Skyrise Greenery Incentive Scheme: About (2026).','https://skyrisegreenery.nparks.gov.sg/incentive-scheme/about/'),
 (22,'NParks SGIS FAQ','National Parks Board Singapore. Skyrise Greenery FAQ (accessed 2026).','https://skyrisegreenery.nparks.gov.sg/resources/faq/'),
 (23,'Singapore City in Nature','National Environment Agency Singapore. Transforming Singapore into a City in Nature (accessed 2026).','https://www.nea.gov.sg/docs/default-source/default-document-library/annex-d---factsheet-on-city-in-nature.pdf'),
 (24,'Singapore 2nd National Comm.','National Environment Agency Singapore. Second National Communication (2010).','https://www.nea.gov.sg/docs/default-source/cmd-documents/climate-change/second-nc_12-nov-2010.pdf'),
 (25,'Singapore Green Plan targets','Singapore Green Plan 2030. Our Targets (accessed 2026).','https://www.greenplan.gov.sg/targets/'),
 (26,'Singapore Green Plan vision','Singapore Green Plan 2030. Our Vision (accessed 2026).','https://www.greenplan.gov.sg/vision/'),
 (27,'Singapore NC5/BUR5','National Environment Agency Singapore. Fifth National Communication and BUR (accessed 2026).','https://www.nea.gov.sg/docs/default-source/default-document-library/nc5bur5-c1-27oct.pdf'),
 (28,'Bangkok Climate Master Plan','Bangkok Metropolitan Administration. Bangkok Master Plan on Climate Change 2013-2023.','https://datacenter.dcce.go.th/media/881500/bangkok-master-plan-on-climate-change-2013-2023.pdf'),
 (29,'Bangkok green roof study','Sustainability. Benefits Driving Policy to Promote Green Roof Implementation: Bangkok Metropolitan Region, 18(22), 11701.','https://www.mdpi.com/2071-1050/18/22/11701'),
 (30,'Bangkok resilience case study','Centre for Liveable Cities. Resilient and Regenerative Cities: A Case Study of Bangkok (accessed 2026).','https://knowledgehub.clc.gov.sg/publications/resilient-and-regenerative-cities-a-case-study-of-bangkok/'),
 (31,'World Bank Cooler Bangkok','World Bank. Shaping a Cooler Bangkok: Tackling Urban Heat for a More Livable City (2025).','https://www.worldbank.org/en/country/thailand/publication/shaping-a-cooler-bangkok-tackling-urban-heat-for-a-more-livable-city'),
 (32,'Bangkok heat modelling','World Bank. Modeling Spatio-Temporal Characteristics of Urban Heat in Bangkok, PRWP 11158 (2025).','https://openknowledge.worldbank.org/server/api/core/bitstreams/dac821b1-a92c-4094-9530-968192576bfb/content'),
 (33,'Jakarta 30% RTH','Jakarta Smart City. If Jakarta Has 30% Green Open Space (accessed 2026).','https://smartcity.jakarta.go.id/en/blog/jika-jakarta-punya-30-ruang-terbuka-hijau/'),
 (34,'Jakarta green target study','Atmosphere. How much green is really cool? Target setting for thermal comfort in Jakarta, 13(1), 184 (2022).','https://researchonline.gcu.ac.uk/ws/files/52130184/atmosphere_13_00184.pdf'),
 (35,'Jakarta green space progress','Tempo. Slow Growing Green Open Space (2021).','https://magz.tempo.co/read/36430/slow-growing-green-open-space'),
 (36,'Jakarta green building policy','C40 Cities. Scoping and Developing Green Building Policy, DKI Jakarta (2023).','https://www.c40.org/wp-content/uploads/2023/12/Scoping-Developing-New-Policy-Achieving-ambitious-GHG-Emission-Reduction-Target-Supporting-Implementation-Green-building-DKI-Jakarta.pdf'),
 (37,'Jakarta baseline study','C40 Cities. Jakarta Baseline Study RfP (2022).','https://www.c40.org/wp-content/uploads/2022/11/Jakarta-Baseline-Study-RfP-2022.docx-1.pdf'),
 (38,'Seoul 30 million trees','Seoul Metropolitan Government. Planting Project of Thirty-Million Trees (2020).','https://english.seoul.go.kr/seouls-planting-project-of-thiry-million-trees-in-response-to-climate-change/'),
 (39,'Seoul parks policy','Seoul Metropolitan Government. Parks and Landscape policy (accessed 2026).','https://english.seoul.go.kr/policy/environment-energy/parks-landscape/'),
 (40,'Seoul wind path forests','Seoul Metropolitan Government. Urban Wind Path Forests (2020).','https://english.seoul.go.kr/promoting-the-creation-of-urban-wind-path-forests-that-send-clean-and-cool-air-from-the-forest-to-the-city/'),
 (41,'Seoul HSBC urban forest','Seoul Metropolitan Government. SMG and HSBC Urban Forest Project (accessed 2026).','https://english.seoul.go.kr/smg-hsbc-responds-to-climate-crisis-by-creating-urban-forests/'),
 (42,'Amsterdam nature points','Gemeente Amsterdam. Puntensysteem voor Natuurinclusief bouwen (2021).','https://assets.amsterdam.nl/publish/pages/1066761/puntensysteem_voor_natuurinclusief_bouwen_2021.pdf'),
 (43,'Amsterdam green subsidy','Gemeente Amsterdam. Subsidie Groen Amsterdam (accessed 2026).','https://www.amsterdam.nl/subsidies/subsidieregelingen/subsidie-groen-amsterdam/'),
 (44,'Amsterdam nature-inclusive policy','Gemeente Amsterdam. Natuurinclusief bouwen policy (accessed 2026).','https://www.amsterdam.nl/leefomgeving/vastgoedprofessionals/duurzaam-ontwikkelen/amsterdams-beleid-betrekking/natuurinclusief-bouwen/'),
 (45,'Austin Climate Equity Plan','City of Austin. Austin Climate Equity Plan (2021).','https://www.austintexas.gov/climate/austin-climate-equity-plan'),
 (46,'Austin heat audit','City of Austin Office of the City Auditor. Extreme Heat Preparedness audit (2025).','https://services.austintexas.gov/edims/document.cfm?id=447847'),
 (47,'Austin CoolSeal contract','City of Austin. CoolSeal asphalt emulsion contract (2024).','https://services.austintexas.gov/edims/document.cfm?id=429238'),
 (48,'Austin FHWA grant','City of Austin. FHWA cool pavement application (2023).','https://services.austintexas.gov/edims/document.cfm?id=409851'),
 (49,'Austin reflective pilot','City of Austin and UT. Reflective Pavement Pilot findings (accessed 2026).','https://services.austintexas.gov/edims/document.cfm?id=462926'),
 (50,'IPCC AR6 cities chapter','IPCC. AR6 WGII Chapter 6: Cities, Settlements and Key Infrastructure (2022).','https://www.ipcc.ch/report/ar6/wg2/downloads/report/IPCC_AR6_WGII_Chapter06.pdf'),
 (51,'IPCC AR6 summary','IPCC. AR6 WGII Summary Volume (2022).','https://www.ipcc.ch/report/ar6/wg2/downloads/report/IPCC_AR6_WGII_SummaryVolume.pdf'),
 (52,'WHO HHAP guidance','WHO Regional Office for Europe. Heat-health action plans: guidance, 2nd ed. (2026).','https://iris.who.int/handle/10665/386265'),
 (53,'C40 cool surfaces','C40 Cities. Cool surfaces: Experiences from C40 Cool Cities Network (2021).','https://www.c40knowledgehub.org/s/article/Cool-surfaces-Experiences-from-C40s-Cool-Cities-Network?language=en_US'),
 (54,'C40 heat and equity','C40 Cities. Urban Heat and Equity: Experiences from C40 Cool Cities Network (2021).','https://ghhin.org/wp-content/uploads/C40-Cities-2021-Urban-Heat-Equity-Experiences-from-C40s-Cool-Cities-Network.pdf'),
 (55,'C40 neighbourhood cooling','C40 Cities. Neighbourhood Level Cooling (2021).','https://heathealth.info/wp-content/uploads/C40-Cities-2021-Neigbourhood-level-cooling-Experiences-from-C40s-Cool-Cities-Network.pdf'),
 (56,'C40 benefits summary','C40 Cities. Benefits of Urban Climate Action, research summary (2021).','https://www.c40.org/wp-content/uploads/2022/02/Benefits-of-Urban-Climate-Action-Research-Summary-Winter-2021.pdf'),
 (57,'EPA cool pavements','US EPA. Using Cool Pavements to Reduce Heat Islands (accessed 2026).','https://www.epa.gov/heatislands/using-cool-pavements-reduce-heat-islands'),
 (58,'EPA cool pavement compendium','US EPA. Reducing Urban Heat Islands: Compendium of Strategies, Cool Pavements.','https://www.epa.gov/sites/default/files/2014-08/documents/coolpavescompendium_ch5.pdf'),
 (59,'EPA LA cool fixes','US EPA. Cool Fixes for Hot Cities Part 2: Los Angeles, product cost slides (2018).','https://www.epa.gov/sites/default/files/2018-09/documents/heat-island-webcast-cool-fixes-part-2-2018-09-12_0.pdf'),
 (60,'LBNL Kansas City UHI','Lawrence Berkeley National Laboratory. Heat Island Mitigation Assessment, Kansas City (2019).','https://bies.lbl.gov/publications/heat-island-mitigation-assessment-and'),
 (61,'LBNL cool roof Title 24','Lawrence Berkeley National Laboratory. Inclusion of cool roofs in Title 24 requirements.','https://eta.lbl.gov/publications/inclusion-cool-roofs-nonresidential'),
 (62,'World Bank Primer for Cool Cities','World Bank. Primer for Cool Cities: Reducing Excessive Urban Heat (2020).','https://documents1.worldbank.org/curated/en/605601595393390081/pdf/Primer-for-Cool-Cities-Reducing-Excessive-Urban-Heat-with-a-Focus-on-Passive-Measures.pdf'),
 (63,'EEA urban sustainability','European Environment Agency. Urban sustainability (accessed 2026).','https://www.eea.europa.eu/en/topics/in-depth/urban-sustainability/'),
 (64,'EEA cooling buildings','European Environment Agency. Cooling buildings sustainably in Europe, Briefing 20/2022.','https://www.eea.europa.eu/en/analysis/publications/cooling-buildings-sustainably-in-europe-exploring-the-links-between-climate-change-mitigation-and-adaptation-and-their-social-impacts/'),
 (65,'EEA urban greening benefits','European Environment Agency Climate-ADAPT. Water, energy and climate benefits of urban greening (2021).','https://climate-adapt.eea.europa.eu/en/metadata/publications/water-energy-and-climate-benefits-of-urban-greening-throughout-europe-under-different-climatic-scenarios'),
 (66,'Ziter canopy cooling','Ziter, Pedersen, Kucharik and Turner. PNAS 116(15), 7575-7580 (2019).','https://www.pnas.org/content/116/15/7575'),
 (67,'Stewart and Oke LCZ','Stewart and Oke. Local Climate Zones for Urban Temperature Studies, BAMS 93(12) (2012).','https://journals.ametsoc.org/view/journals/bams/93/12/bams-d-11-00019.1.xml'),
 (68,'World Bank Unlivable','World Bank. Unlivable: What the Urban Heat Island Effect Means for East Asia\'s Cities (2023).','https://www.worldbank.org/en/region/eap/publication/unlivable-what-the-urban-heat-island-effect-means-for-east-asia-s-cities'),
 (69,'World Bank heat investments','World Bank. Combating Heat in Cities: Targeted, Integrated, Prepared (accessed 2026).','https://openknowledge.worldbank.org/server/api/core/bitstreams/ef4788a1-dc2a-4053-8328-b026242bc11c/content'),
 (70,'Green Municipal Fund roofs','Green Municipal Fund. Green roof installations: costing and budgeting information.','https://greenmunicipalfund.ca/resources/green-roof-installations-community-facility-resilience'),
 (71,'Toronto heat vulnerability map','City of Toronto Open Data. Heat Vulnerability in Toronto (accessed 2026).','https://open.toronto.ca/gallery-item/heat-vulnerability-in-toronto/'),
 (72,'Toronto Public Health HVI','Toronto Public Health. Heat Vulnerability Index maps (accessed 2026).','https://map.toronto.ca/maps/html/tph_hvmap/AboutMap_TPH_HVMap.htm'),
 (73,'Milan tree census','Comune di Milano. Milano Cambia Aria information sheet (accessed 2026).','https://www.comune.milano.it/en/documents/456068573/0/Milano+Cambia+Aria+-+Foglio+di+Informazione_n.2.pdf/efe33535-f35f-ed10-0e01-7228f684ec8c?t=1728291695054'),
 (74,'Seoul expressway trees','Seoul Metropolitan Government. 2.1 million trees along expressways (accessed 2026).','https://english.seoul.go.kr/seoul-plants-2-1-million-of-trees-along-the-expressway-to-reduce-fine-dust/'),
 (75,'Jakarta Climate Resilient City','Jakarta Provincial Government. Climate Resilient City: Best Practices Compilation (2021).','https://global-cities-climate-action-jakarta.virtual-engage.com/content/jakarta/Additional%20Asset%200.1-%20Jakarta%20Climate%20Resilient%20City%20-%20Best%20Practices%20Compilation%202021.pdf'),
]
REF = {sid: f'[{sid}]' for sid,_,_,_ in SOURCES}

# ---------------------------------------------------------------- styles
NAVY = colors.HexColor('#123047')
TEAL = colors.HexColor('#0E7C86')
LIGHT = colors.HexColor('#EAF2F3')
GREY = colors.HexColor('#5B6870')
W, H = A4
LM, RM, TM, BM = 42, 42, 62, 54
CW = W - LM - RM

S = {}
S['body'] = ParagraphStyle('body', fontName='Helvetica', fontSize=9.4, leading=14.4,
                           alignment=TA_JUSTIFY, textColor=colors.HexColor('#1B2730'), spaceAfter=7.5)
S['small'] = ParagraphStyle('small', parent=S['body'], fontSize=8.2, leading=11.4, spaceAfter=4)
S['h1'] = ParagraphStyle('h1', fontName='Helvetica-Bold', fontSize=16.5, leading=20,
                         textColor=NAVY, spaceBefore=2, spaceAfter=11)
S['h2'] = ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=11.2, leading=15,
                         textColor=TEAL, spaceBefore=13, spaceAfter=7)
S['h3'] = ParagraphStyle('h3', fontName='Helvetica-Bold', fontSize=9.6, leading=13,
                         textColor=NAVY, spaceBefore=7, spaceAfter=3)
S['cap'] = ParagraphStyle('cap', fontName='Helvetica-Oblique', fontSize=8, leading=10.5,
                          textColor=GREY, spaceBefore=4, spaceAfter=8)
S['cell'] = ParagraphStyle('cell', fontName='Helvetica', fontSize=6.15, leading=7.5,
                           textColor=colors.HexColor('#1B2730'))
S['cellh'] = ParagraphStyle('cellh', fontName='Helvetica-Bold', fontSize=6.4, leading=7.8,
                            textColor=colors.white)
S['ref'] = ParagraphStyle('ref', fontName='Helvetica', fontSize=7.7, leading=10.6,
                          textColor=colors.HexColor('#26333B'), spaceAfter=3.4)
S['toc'] = ParagraphStyle('toc', fontName='Helvetica', fontSize=10, leading=19,
                          textColor=colors.HexColor('#26333B'))
S['cover1'] = ParagraphStyle('cover1', fontName='Helvetica-Bold', fontSize=27, leading=33,
                             textColor=NAVY, alignment=TA_LEFT)
S['cover2'] = ParagraphStyle('cover2', fontName='Helvetica', fontSize=13.5, leading=19,
                             textColor=TEAL, alignment=TA_LEFT)
S['call'] = ParagraphStyle('call', parent=S['body'], fontSize=9, leading=12.6,
                           textColor=colors.HexColor('#1B2730'), spaceAfter=0)

def P(t, st='body'): return Paragraph(t, S[st])
def H1(t): return Paragraph(t, S['h1'])
def H2(t): return Paragraph(t, S['h2'])
def H3(t): return Paragraph(t, S['h3'])
def C(t): return Paragraph(t, S['cap'])

def callout(title, body):
    inner = [Paragraph('<b>'+title+'</b>', S['h3']), Paragraph(body, S['call'])]
    t = Table([[inner]], colWidths=[CW])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),LIGHT),
                           ('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),
                           ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),8),
                           ('LINEBEFORE',(0,0),(0,-1),3,TEAL)]))
    return t

# ---------------------------------------------------------------- diagrams
class CityMap(Flowable):
    """Illustrative schematic map of study cities, reportlab primitives only."""
    def __init__(self, width=CW, height=290):
        super().__init__(); self.width=width; self.height=height
    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(colors.HexColor('#F7FAFB')); c.rect(0,0,self.width,self.height,fill=1,stroke=0)
        # abstract land masses
        c.setFillColor(colors.HexColor('#DDE7E9'))
        for pts in [
          [(18,150),(70,205),(145,212),(175,170),(150,120),(95,92),(45,105)],
          [(150,190),(200,235),(310,250),(340,205),(300,165),(225,170),(200,150)],
          [(330,150),(390,120),(455,130),(500,90),(560,110),(560,165),(505,190),(440,180),(390,200)],
          [(360,250),(420,260),(450,285),(390,282)]]:
            p=c.beginPath(); p.moveTo(*pts[0])
            for q in pts[1:]: p.lineTo(*q)
            p.close(); c.drawPath(p, fill=1, stroke=0)
        # climate bands
        c.setStrokeColor(colors.HexColor('#B8C9CE')); c.setDash(3,3)
        for yy in (92,170,225):
            c.line(10,yy,self.width-10,yy)
        c.setDash()
        c.setFont('Helvetica-Bold',8.5); c.setFillColor(NAVY)
        c.drawString(12,self.height-20,'ILLUSTRATIVE SCHEMATIC MAP - STUDY CITIES BY REGION')
        c.setFont('Helvetica',7); c.setFillColor(GREY)
        c.drawString(12,self.height-32,'Diagrammatic positions only; not a geographic projection. Climate bands denote Köppen-Geiger groups.')
        cities=[('Toronto',62,172),('Austin',72,108),('Phoenix',48,124),
                ('Amsterdam',205,214),('Milan',240,195),('Barcelona',228,175),
                ('Seoul',480,196),('Singapore',470,116),('Bangkok',450,133),('Jakarta',435,110)]
        for name,x,y in cities:
            col = TEAL if name in ('Toronto','Austin','Phoenix') else (colors.HexColor('#7A4FA3') if name in ('Amsterdam','Milan','Barcelona') else colors.HexColor('#C2612F'))
            c.setFillColor(colors.white); c.circle(x,y,7.5,fill=1,stroke=0)
            c.setFillColor(col); c.circle(x,y,4.8,fill=1,stroke=0)
            c.setFillColor(colors.HexColor('#22323B')); c.setFont('Helvetica',7.2)
            c.drawString(x+9,y-2.3,name)
        # legend
        ly=38
        c.setFillColor(TEAL); c.circle(18,ly,4,fill=1,stroke=0)
        c.setFillColor(colors.HexColor('#7A4FA3')); c.circle(128,ly,4,fill=1,stroke=0)
        c.setFillColor(colors.HexColor('#C2612F')); c.circle(252,ly,4,fill=1,stroke=0)
        c.setFillColor(colors.HexColor('#22323B')); c.setFont('Helvetica',7.5)
        c.drawString(26,ly-2.5,'North America (3 cities)')
        c.drawString(136,ly-2.5,'Europe (3 cities)')
        c.drawString(260,ly-2.5,'Southeast / East Asia (4 cities)')
        c.setFillColor(GREY); c.setFont('Helvetica-Oblique',7)
        c.drawString(18,19,'Source of city list and scope: this study [50][68]. Diagram is analyst-authored; no data encoded in positions.')
        c.restoreState()

class TransferDiagram(Flowable):
    """Illustrative policy-transferability flow, reportlab primitives only."""
    def __init__(self, width=CW, height=245):
        super().__init__(); self.width=width; self.height=height
    def box(self,x,y,w,h,label,sub,fill):
        c=self.canv
        c.setFillColor(fill); c.setStrokeColor(NAVY); c.setLineWidth(0.8)
        c.roundRect(x,y,w,h,5,fill=1,stroke=1)
        c.setFillColor(NAVY); c.setFont('Helvetica-Bold',8.4)
        c.drawCentredString(x+w/2,y+h-14,label)
        c.setFillColor(colors.HexColor('#34444D')); c.setFont('Helvetica',7.1)
        for i,line in enumerate(sub):
            c.drawCentredString(x+w/2,y+h-27-i*10,line)
    def arrow(self,x1,y1,x2,y2):
        c=self.canv; c.setStrokeColor(TEAL); c.setLineWidth(1.6)
        c.line(x1,y1,x2,y2)
        import math
        a=math.atan2(y2-y1,x2-x1)
        p=self.canv.beginPath(); p.moveTo(x2,y2)
        p.lineTo(x2-7*math.cos(a-0.5), y2-7*math.sin(a-0.5))
        p.lineTo(x2-7*math.cos(a+0.5), y2-7*math.sin(a+0.5))
        p.close(); self.canv.drawPath(p, fill=1, stroke=0)
    def draw(self):
        c=self.canv; c.saveState()
        c.setFillColor(colors.HexColor('#F7FAFB')); c.rect(0,0,self.width,self.height,fill=1,stroke=0)
        c.setFillColor(NAVY); c.setFont('Helvetica-Bold',8.5)
        c.drawString(12,self.height-18,'ILLUSTRATIVE TRANSFERABILITY FLOW - ANALYST SCHEMATIC')
        bw,bh=112,84; y=78
        xs=[12,150,288,426]
        labs=[('1. BINDING TRIGGER',['Mandate, tender points','or co-funding cap','[1][21][42]']),
              ('2. SPATIAL TARGET',['Canopy / heat GIS','sets priority blocks','[11][32][71]']),
              ('3. SURFACE PACKAGE',['Trees + cool roofs','+ cool pavements','[50][53][66]']),
              ('4. HEALTH SAFETY NET',['Warning, cooling','centres, surveillance','[52][68][69]'])]
        fills=[colors.HexColor('#DDEBEE'),colors.HexColor('#E5E2F0'),colors.HexColor('#F1E2D6'),colors.HexColor('#DDEBEE')]
        for x,(lab,sub) in zip(xs,labs): self.box(x,y,bw,bh,lab,sub,fills[xs.index(x)])
        for i in range(3): self.arrow(xs[i]+bw+3,y+bh/2,xs[i+1]-3,y+bh/2)
        c.setFont('Helvetica',7); c.setFillColor(GREY)
        c.drawString(12,62,'Client-filter: Köppen zone, humidity, fiscal capacity and governance are checked before step 1 [50][67].')
        c.drawString(12,48,'Feedback: monitoring from step 4 retunes the spatial target in step 2 [52][55].')
        c.drawString(12,18,'Source IDs refer to the References appendix. No flow arrow represents a measured causal effect.')
        c.restoreState()

# ---------------------------------------------------------------- document
def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY); canvas.rect(0,H-14,W,14,fill=1,stroke=0)
    canvas.setFillColor(TEAL); canvas.rect(0,H-17,W,3,fill=1,stroke=0)
    canvas.setFont('Helvetica',7.4); canvas.setFillColor(GREY)
    canvas.drawString(LM,H-26,'URBAN HEAT POLICY  |  COMPARATIVE ANALYSIS 2020-2026')
    canvas.drawRightString(W-RM,H-26,'BOUNTY '+BOUNTY)
    canvas.setStrokeColor(colors.HexColor('#CBD8DC')); canvas.setLineWidth(0.5)
    canvas.line(LM,41,W-RM,41)
    canvas.setFont('Helvetica',7.4)
    canvas.drawString(LM,29,'Cited research report - analyst estimates explicitly labelled')
    canvas.drawRightString(W-RM,29,'Page '+str(doc.page))
    canvas.restoreState()

def on_cover(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY); canvas.rect(0,H-232,W,232,fill=1,stroke=0)
    canvas.setFillColor(TEAL); canvas.rect(0,H-238,W,6,fill=1,stroke=0)
    canvas.setFillColor(TEAL); canvas.rect(LM,150,74,4,fill=1,stroke=0)
    canvas.setFont('Helvetica',8); canvas.setFillColor(GREY)
    canvas.drawString(LM,34,'Bountix research deliverable - bounty ID '+BOUNTY)
    canvas.drawRightString(W-RM,34,'Page 1')
    canvas.restoreState()

doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM,
                      topMargin=TM, bottomMargin=BM,
                      title='Urban Heat Island Mitigation: Comparative Policy Analysis 2020-2026',
                      author='Independent research desk', subject='Comparative UHI policy analysis')
frame = Frame(LM,BM,CW,H-TM-BM,id='main')
doc.addPageTemplates([PageTemplate(id='cover',frames=[Frame(LM,BM,CW,H-TM-BM,id='coverframe')],onPage=on_cover),
                      PageTemplate(id='main',frames=[frame],onPage=on_page)])

# content blocks -----------------------------------------------------------
COVER = [
 Spacer(1,150),
 Paragraph('Urban Heat Island<br/>Mitigation Strategies',S['cover1']),
 Spacer(1,8),
 Paragraph('A comparative policy analysis across North American, European and<br/>Southeast Asian cities, 2020-2026',S['cover2']),
 Spacer(1,26),
 Paragraph('Research report | 10 cities | one comparison matrix | three transferable patterns',S['body']),
 Spacer(1,52),
 callout('Document control',
   'Bounty ID: '+BOUNTY+'<br/>Scope: policy and cost benchmark, 2020-2026<br/>'
   'Evidence base: '+str(len(SOURCES))+' named public sources (see References)<br/>'
   'Citation convention: inline numeric references, e.g. [1]; derived values labelled analyst estimate.<br/>'
   'Status: research deliverable only; not submitted to Bountix.'),
 Spacer(1,25),
 Paragraph('Every quantitative claim in this report is attributed to a named source and year. Where a figure is calculated by the analyst, the formula and its inputs are printed inline.',S['small']),
]

EXEC = [
 H1('Executive summary'),
 P('This report compares urban heat-island (UHI) mitigation in ten cities across three regions: Toronto, Phoenix and Austin in North America; Barcelona, Milan and Amsterdam in Europe; and Singapore, Bangkok, Jakarta and Seoul in Southeast and East Asia. The comparison covers green-roof mandates, tree-canopy expansion targets, cool-pavement retrofits, urban-canopy GIS data and funding models. It then normalises reported costs to a common square-metre basis where the evidence allows, and asks which policy designs travel between climate zones.[50][68]'),
 P('The evidence base is deliberately mixed. Intergovernmental assessment chapters establish why UHI matters and which interventions have the strongest adaptation potential: nature-based solutions, urban greenery at several scales, cool roofs and built-form changes are all listed as high-potential options, while heat risk is projected to worsen in Asian cities under warming.[50][51] City documents supply the regulatory detail; peer-reviewed studies supply effect sizes; and multilaterals supply comparable cost and framework evidence.[66][68][69]'),
 P('Four findings stand out. First, no two cities use the same instrument mix. Toronto pairs a graduated green-roof bylaw with a cash-in-lieu-funded incentive: coverage rises from 20% of available roof space for 2,000-4,999 m² gross floor area to 60% at 20,000 m² or more, and an exemption costs CA$200 per reduced square metre.[1] Singapore instead co-funds up to 50% of rooftop greenery on existing buildings, capped at S$200 per planted square metre, with a five-year maintenance undertaking.[21][22] Amsterdam uses a 30-point tender threshold with roof points at 40% or 60% coverage rather than a universal roof mandate.[42][44]'),
 P('Second, canopy targets have become the dominant cross-region metric. Toronto reaffirmed 40% canopy cover by 2050 against an estimated current cover of 28.4-31% and about 11.5 million trees.[3][4] Phoenix set 25% average canopy by 2030.[10] Austin set at least 50% by 2050 and reported 41% cover from 2022 data.[45][46] Jakarta targets 30% green open space by 2030, split 20% public and 10% private under national spatial law.[33][34] Seoul reported 30,315,848 trees planted since 2014 under its thirty-million-tree programme.[38][39]'),
 P('Third, cool surfaces are promoted but measured differently. Phoenix applied CoolSeal to 36 miles of residential streets in eight neighbourhoods in 2020 and reported more than 200 miles treated by 2024, with phase-two testing finding daytime surface reductions up to 12°F against aged conventional pavement.[7][8][9] Austin authorized a CoolSeal pilot contract not to exceed US$305,000 in 2024 and a separate US$200,000 federal application with an 80/20 cost share.[47][48] Toronto allows cool roofing as an alternative compliance path for large industrial buildings.[1]'),
 P('Fourth, cost comparability is weak. Toronto staff reported about CA$182/m² incremental cost for new extensive roofs and CA$371/m² average for six retrofit case studies.[5] US EPA product-level cool-pavement material figures span roughly US$1.50-2.60/m² for seal coats, while LBNL reports cool-roof premiums of US$0-2.15/m² in one regional assessment and US$0-2.20/m² in a code analysis.[59][60][61] These are not like-for-like products: a green roof is a structural and ecological system, a coating is a surface treatment. The matrix therefore labels proxy figures explicitly and does not convert currencies.[5][59]'),
 callout('Headline judgement',
  'Policy transfer is most credible when a binding or funded trigger is paired with a spatial dataset and a heat-health plan. '
  'Canopy percentage targets alone do not guarantee block-scale cooling: peer-reviewed work in a mid-sized US city found the strongest daytime cooling where canopy exceeded 40% at a 60-90 m scale, and limited night-time canopy effect.[66][52]'),
 P('Chapter 6 distils exactly three transferable patterns: (1) regulate or pay at the point of roof and plot development; (2) target investment with canopy and heat-vulnerability GIS rather than citywide averages; and (3) bundle surface cooling with public-health triggers and monitoring. Chapter 7 tests their portability across climate zones and governance models, and Chapter 8 applies them to a mid-sized city scenario.[50][52][71]'),
]

SCOPE = [
 H1('1. Scope, research questions and evidence hierarchy'),
 H2('1.1 Questions and boundary conditions'),
 P('The study asks four questions. Which UHI instruments have cities actually adopted between 2020 and 2026? How do those instruments differ by climate zone and fiscal capacity? What are the reported square-metre costs, and how far are they comparable? Which elements can be transferred to a mid-sized city with limited data and budget? The period boundary follows the brief: earlier foundational documents are retained only where they set a target still in force during 2020-2026, such as Phoenix\'s 2010 tree and shade goal and Toronto\'s 2010 bylaw.[10][1]'),
 P('Ten cities are included. The three-region frame follows the brief and the World Bank\'s finding that UHI is a material competitiveness and livability issue across East Asian cities, with average land-surface temperatures 1.6°C warmer than rural land within 2 km and 2.0°C warmer within 10 km in a 100-city sample for 2016-2020.[68] Seoul is treated as East Asian comparator alongside the Southeast Asian cases so that the matrix covers the full policy spectrum requested.[38][68]'),
 H2('1.2 Evidence hierarchy'),
 P('Evidence is ranked in four tiers. Tier 1 comprises intergovernmental assessments and peer-reviewed studies used for causal and contextual claims: IPCC AR6 WGII, WHO heat-health guidance, Ziter et al. and Stewart and Oke.[50][52][66][67] Tier 2 comprises primary municipal documents: bylaws, plans, staff reports, audits and press releases.[1][3][5][7][12][16][21][28][36][38][42][45][46] Tier 3 comprises multilateral and network reports that add comparable frameworks or cost benchmarks.[59][62][68][69] Tier 4 comprises secondary reporting used only where no primary figure was located, clearly flagged in the text.[35][29]'),
 P('The classification of city interventions follows the IPCC distinction between grey infrastructure, nature-based solutions and social policy, and C40\'s grouping of cooling options into green and grey infrastructure categories.[50][55] Climate zones are described qualitatively using Köppen-Geiger families and the local climate zone logic of Stewart and Oke rather than assigning a single numeric class to a whole city, because municipal boundaries contain multiple LCZ types.[67]'),
 H2('1.3 Treatment of numbers'),
 P('A quantitative datum is any percentage, currency amount, temperature, area, length, tree count or date used as evidence. Each is followed by at least one source ID. Where the report computes a figure, it is marked analyst estimate and shows the arithmetic. No exchange-rate conversion has been applied: Canadian dollars, Singapore dollars, euros and US dollars are retained in the currency of the cited source.[5][21][20][59]'),
 callout('Reading the citations',
  'A citation such as [21] resolves to entry 21 in the References appendix, which gives the named organisation, document title, year and public URL. '
  'Citations on a sentence cover every figure in that sentence unless a separate citation appears.'),
]

CONTEXT = [
 H1('2. Climate zones, heat evidence and policy context'),
 P('UHI intensity is not a single number. Stewart and Oke formalised 17 local climate zone classes and argued that UHI magnitude should be reported as a difference between defined zone types, not a vague urban-rural contrast.[67] The cities in this study span humid continental, hot semi-arid, Mediterranean, oceanic, tropical rainforest, tropical monsoon and humid subtropical settings, and each contains a mixture of built and vegetated LCZs.[67][68] That is why a canopy or pavement policy cannot be read across regions without checking humidity, night-time cooling and water availability.[50][66]'),
 P('The IPCC assessment reports high confidence that climate change increases heat stress risk in cities and that UHI amplifies that risk, with adaptation options including urban greenery, shading, cool roofs and public cooling centres.[50][51] The same assessment warns that some mitigation choices can worsen UHI or inequality if deployed without attention to exposure and vulnerability.[50] WHO treats UHI as a health issue and places exposure reduction inside an eight-element heat-health action plan framework spanning governance, warning systems, vulnerable groups, communication, health-system resilience, exposure reduction, surveillance and learning.[52]'),
 P('Regional evidence adds granularity. The World Bank found that Indonesian, Malaysian and Philippine cities can be up to 5.9°C warmer than surroundings under strong UHI conditions and set out a Places-People-Institutions policy framework.[68] In Europe, EEA reporting recorded green infrastructure averaging 42% of city area across 38 member countries in 2018, while an EU-wide modelling study estimated that greening 35% of urban area could reduce summer temperatures by 2.5-6°C with a net present value of more than EUR 364 billion.[63][65] These are regional aggregates, not city-level forecasts, and are used here only as context.[63][65]'),
 P('Measurement practice differs sharply. Toronto publishes a census-tract heat vulnerability index and 2025 modelling of overnight temperature above 24°C during extreme heat.[6][71][72] Phoenix publishes a tree canopy cover map.[11] Barcelona quantifies 1,764.4 ha of flat or gently sloped roof surface, 67% of its total roof area.[12] Singapore is developing a Digital Urban Climate Twin under Cooling Singapore 2.0.[27] Bangkok has been mapped jointly by BMA and the World Bank.[31][32] Jakarta uses a green area factor in its spatial plan.[34] Austin\'s 2025 audit found that a citywide tree inventory was still under study at an estimated cost of about US$10 million.[46]'),
 CityMap(),
 C('Figure 1. Illustrative schematic map of the ten study cities by region. Positions are diagrammatic and encode no measured data; city list and scope follow this study.[50][68]'),
 P('Figure 1 groups the case studies but deliberately does not encode temperature. That choice reflects the evidence problem: the sources report different metrics (air temperature, land surface temperature, modelled overnight exposure) at different scales, so a single colour scale would imply a comparability that does not exist.[67][6][68]'),
]

CITY = {}
CITY['Toronto'] = [
 H1('3.1 Toronto, Canada - humid continental'),
 P('Toronto has the most developed green-roof rule among the ten cities. The bylaw applies to new development and additions above 2,000 m² gross floor area, with required coverage of available roof space rising from 20% at 2,000-4,999 m² to 30% at 5,000-9,999 m², 40% at 10,000-14,999 m², 50% at 15,000-19,999 m² and 60% at 20,000 m² or more.[1] Industrial buildings above 2,000 m² may instead provide the lesser of 10% of available roof space or 2,000 m² of green roof, or use cool roofing across 100% of available roof space with stormwater performance measures.[1] An exemption reduces the green roof area only against a cash-in-lieu payment of CA$200 per square metre, and all such funds are directed to the Eco-Roof Incentive Program.[1]'),
 P('The incentive side is self-funding. A 2016 staff report records that the program became self sustaining in 2013 through cash-in-lieu payments, recommends raising the green-roof incentive to CA$100/m², and notes earlier grants of CA$75/m² with a CA$100,000 cap.[5] The same report cites industry discussion placing incremental new-build extensive green roofs at about CA$182/m², and six retrofit case studies averaging CA$371/m² installed.[5] Independent Canadian cost guidance gives a wider range of CA$150-700/m² depending on roof size, structure and design.[70] These are cost ranges, not promised public savings.[70]'),
 P('Canopy policy is similarly quantified. Council reaffirmed a 40% tree canopy target by 2050 in 2021, aligning it with the TransformTO net-zero strategy.[3] A 2025 staff report estimated current canopy at 28.4-31% across more than 11.5 million trees on public and private land.[4] The 2021 Tree Planting Strategy framed the same 40% goal as a roadmap requiring protection, maintenance and expansion, and the city now describes a tree-equity approach.[2][4]'),
 P('Spatially, Toronto Public Health combines exposure and sensitivity indicators into a heat vulnerability index at census-tract scale and publishes it through the open data portal.[71][72] The 2025 climate risk assessment reports that overnight temperatures during an extreme event can exceed 24°C in built-up areas and that the number of residents facing disproportionate heat risk could rise from 180,000 to 1.3 million by the 2050s under a medium emissions scenario.[6] Those are modelled scenario results, not observed 2026 counts.[6]'),
 P('For transfer, Toronto shows that a measurable roof obligation plus a dedicated fund is durable: the bylaw creates supply, and cash-in-lieu recycling creates demand-side grants.[1][5] The constraint is structural capacity and cost. A mid-sized city copying the coverage ladder would need a structural-screening grant of the kind Toronto recommended at up to CA$1,000 per assessment, because retrofit costs dominate new-build premiums.[5]'),
]
CITY['Phoenix'] = [
 H1('3.2 Phoenix, United States - hot semi-arid'),
 P('Phoenix is the clearest case of a cool-pavement programme moving from experiment to routine maintenance. The city applied CoolSeal by GuardTop to 36 miles of residential streets in eight neighbourhoods and one park in 2020, then continued testing into a second phase with Arizona State University.[7][9] The programme page reports more than 200 miles treated citywide by the time of the 2024 study and confirms that cool pavement became part of the Street Transportation Department\'s maintenance programme.[7] Phase-two testing with the darker Phoenix Gray formulation found daytime surface temperature reductions up to 12°F relative to conventional aged pavement.[8]'),
 P('Benefits are not identical to surface temperature. The phase-two report modelled residential energy use across 48 building archetypes and estimated that uniform citywide application producing 0.5°F air cooling could avoid US$10-20 million in residential air-conditioning costs annually; the same work estimated roughly US$34 per household over five summer months for a 0.55°F reduction.[9] These are modelled analyst-style scenario results produced by the city and ASU, and should be read as conditional on full coverage.[9]'),
 P('Tree policy predates the 2020 window but remains operative. The Tree and Shade Master Plan set an average 25% canopy coverage goal by 2030, described as doubling the urban forest, and the city\'s canopy map restates the 2030 goal.[10][11] A 2019 council recommendation defined a 2030 new urban forest goal as the additional trees needed as of 2020 to reach 25% shade on city-owned and managed land.[10] Phoenix therefore combines a numeric canopy target with a pavement experiment in a water-scarce climate, where tree species selection and irrigation demand matter.[10][7]'),
 P('Cost evidence for Phoenix is indirect. The city does not publish a simple programme-wide cost per square metre in the cited sources. US EPA product tables give California material costs of US$1.90-2.60/m² for water-based asphaltic cool-seal products and US$1.50-2.00/m² for an asphaltic coating, with solar reflectance values between 0.19 and 0.33.[59] Those are material-only product figures from a different jurisdiction and are used in the matrix as a proxy, not as Phoenix procurement data.[59] EPA cautions that pavement costs vary by region, contractor, season, site access, soil, project size, traffic and design life.[57][58]'),
 P('The transferable lesson is procedural: pair a real maintenance budget with independent thermal and durability testing, and adjust the product when residents object to glare or appearance.[7][8] The Phoenix Gray reformulation is a direct example of that feedback loop.[8] The non-transferable element is the assumption that a low-albedo desert city will obtain the same night-time benefit as a humid city; night-time effects need local measurement.[9][66]'),
]
CITY['Austin'] = [
 H1('3.3 Austin, United States - humid subtropical'),
 P('Austin adopted the Climate Equity Plan in September 2021 with 17 goals and 75 strategies, including net-zero community-wide greenhouse gas emissions by 2040 and at least 50% citywide tree canopy cover by 2050 with equitable distribution.[45] A 2023 council update restated the canopy goal and reported that more than 30% of the city was shaded by trees.[45] The 2025 Office of the City Auditor audit subsequently reported canopy at 41% from 2022 data and park access rising from 64% in 2019 to 70% in 2024, meaning 70% of residents within walking distance of a park.[46]'),
 P('Austin\'s cool-pavement work is explicitly experimental. In 2023 the city sought US$200,000 from the Federal Highway Administration for an asphalt rejuvenation treatment, with an 80% federal and 20% city cost share, and continued monitoring a treatment on Meinardus Drive with the University of Texas.[48] In 2024 it authorized a six-month CoolSeal contract not to exceed US$305,000 in the Springfield subdivision of southeast Austin, funded from the fiscal 2023-2024 operating budget.[47] The audit lists the cool pavement pilot under physical infrastructure but notes that some goals lack measurable targets or dedicated funding and that coordination across departments is uneven.[46]'),
 P('Field findings from the University of Texas partnership report surface temperature reductions of about 6°F in mid-afternoon, slight daytime air warming and slight night-time cooling of about 0.5°F, with glare and appearance as the main concerns.[49] The same source reports that the measured surface difference fell from 20°F to 6°F within a few months, a durability caveat that matters more than the initial peak.[49]'),
 P('GIS capacity is partial. The audit states that a comprehensive public-tree inventory with rapid analysis capability was only being explored, and that staff estimated an inventory would cost approximately US$10 million.[46] Austin nevertheless uses SITES rating in local policy, which the 2023 update said made it the first city worldwide to adopt that system into policy.[45]'),
 P('Austin is the cautionary transfer case. It has strong targets and a federal co-funding route, but the auditor found gaps in measurable targets, resources and coordination.[46] A mid-sized city should copy the 80/20 grant structure and the before-after monitoring, and avoid copying the inventory gap: without a tree register, a 50% canopy target cannot be spatially verified.[46][48][49]'),
]

CITY['Barcelona'] = [
 H1('3.4 Barcelona, Spain - Mediterranean'),
 P('Barcelona\'s Climate Plan 2018-2030 sets a 45% greenhouse gas reduction by 2030 and carbon neutrality by 2050, and includes an urban heat island chapter that identifies the strongest effect at night and in winter.[12] Within its green infrastructure measures the plan sets a target of 34,100 m² of green roofs, walls and facades and reports that flat and slightly sloped roofs represent 67% of the city\'s total roof surface of 1,764.4 ha.[12] The later climate emergency plan repeats the 34,100 m² target and extends the planning horizon to 2025 for short-term actions.[13]'),
 P('The city uses subsidy competitions rather than a blanket mandate in the cited sources. The green roof competition requires an eligible roof to cover at least 50% of the resulting area or an area of 200 m², and the call was published in the regional official gazette in March 2020.[14] Barcelona\'s green space service describes green roofs, walls and dividing walls as established elements of the city\'s green infrastructure.[15] The climate plan also records a policy intention to draw up a bylaw promoting productive roofs for new builds, major renovations and changes of use, with incentives and a maintenance commitment.[12][13]'),
 P('Tree-related policy in the plan is framed by species adaptation rather than a citywide canopy percentage: the document records an intention to increase adapted tree species from 30% to 40%.[12] Superblock and green-corridor interventions are discussed in the wider climate programme, but the cited documents do not supply a single comparable canopy target or a square-metre tree cost.[12][13]'),
 P('For benchmarking, Barcelona contributes a roof-area denominator that few other cities publish: 1,764.4 ha of flat roof stock.[12] An analyst estimate can illustrate coverage ambition: 34,100 m² target divided by 1,764.4 ha, or 17,644,000 m², gives 0.19% of flat roof area. Formula: 34,100 / (1,764.4 x 10,000) = 0.00193, expressed as 0.19%. This is an analyst estimate using only the two figures in the climate plan; it does not imply that all flat roof area is suitable.[12]'),
 P('Transfer lesson: publish the roof-stock denominator. A city that knows its usable roof stock can convert an area target into a share and can price a subsidy cap. Barcelona\'s 50%-or-200 m² eligibility rule is a simple administrable floor that a mid-sized city could adopt, provided it publishes the calculation method.[14]'),
]
CITY['Milan'] = [
 H1('3.5 Milan, Italy - Mediterranean / humid subtropical transition'),
 P('Milan anchors its heat response in the Piano Aria e Clima and the ForestaMI metropolitan forestry programme. The city states that about 220,000 new trees will be planted within municipal boundaries by 2030, contributing to a metropolitan target of three million trees under ForestaMI.[18][19] A separate city communication records the creation of a fund drawing resources from companies and citizens for metropolitan forestation.[16] The 2020-2021 planting programme anticipated 114,000 trees across the territory in that period.[17]'),
 P('Implementation is monitored with counts. A city report recorded that the 300,000-tree milestone would be passed by the end of 2021 and that the metropolitan city had secured EUR 2.3 million to plant more than 30,000 additional trees.[20] A later information sheet reported a census of 248,037 trees and 20,000 annual plantings, and recorded that 4,776 trees were lost in a single July 2023 storm, with replanting promised by 2025.[73] Those figures are municipal counts, not a canopy cover percentage.[73]'),
 P('Heat-specific measures in the Plan include urban greening in all forms, from forestry to green roofs and walls, and the use of draining surfaces.[18][19] The plan explicitly prioritises the most heat-vulnerable urban areas for planting and links the municipal target to the wider metropolitan forestry frame.[19] C40\'s cool-surface network also includes Milan among cities applying cool surface solutions.[53]'),
 P('No square-metre installation cost for Milanese green roofs or tree planting was found in the cited municipal sources. The EUR 2.3 million award for more than 30,000 trees permits an analyst estimate of less than EUR 76.67 per tree if the entire award is attributed to planting. Formula: 2,300,000 / 30,000 = 76.67, an upper bound because the reported tree count is "more than" 30,000 and the award may cover other activities.[20] This is an analyst estimate, not a tender price.[20]'),
 P('Transfer lesson: a mixed funding pool and public progress counts can sustain a long-horizon tree programme even without a full canopy GIS. The weakness is that a tree count is not a cooling outcome, and storm losses show why replacement budgets must be permanent.[20][73]'),
]

CITY['Amsterdam'] = [
 H1('3.6 Amsterdam, Netherlands - oceanic'),
 P('Amsterdam uses procurement points rather than a universal green-roof duty. Its nature-inclusive building point system, published in 2021, sets a tender threshold of 30 points.[42] Within the roof category, an extensive green roof on at least 40% of usable roof area scores 7 points and on at least 60% scores 10 points; a nature roof scores 15 or 18 points and an intensive roof 20 or 25 points.[42] The underlying policy makes the 30-point threshold a condition for new-build tenders and states that it was fixed in the Groenvisie 2020-2050.[44]'),
 P('The same policy sets a municipal green norm for newly developed public space and allows a maximum of 25% of the required green to be delivered on private plots.[44] A separate municipal subsidy supports green roofs on existing buildings, with conditions that the roof remain in place for at least five years, cover at least 30 m², and use at least 50% non-sedum planting by area.[43] Amsterdam guidance notes that a vegetated roof can evaporate up to 80% of rainfall annually and is preferably combined with solar panels as a green-blue roof.[43]'),
 P('No citywide canopy percentage target and no roof cost per square metre were found in the cited Amsterdam sources. The policy instead delivers through tender scoring and area-based grants.[42][43][44] That makes attribution easier to audit: each development either meets the threshold or does not, and each subsidy has a minimum area and duration.[42][43]'),
 P('Transfer lesson: tender points are a low-conflict instrument where a full mandate is politically difficult. They work best with a published point schedule and a maintenance condition, as the Amsterdam grant demonstrates.[42][43] A mid-sized city can copy the structure with three levels - basic, enhanced and intensive - and tie each to a measurable roof share.[42]'),
 P('The limit is scope. Points apply to new-build tenders, and the subsidy is for existing roofs meeting specified conditions; neither instrument alone retrofits the dense old building stock that typically drives night-time heat.[43][44][50]'),
]

CITY['Singapore'] = [
 H1('3.7 Singapore - tropical rainforest'),
 P('Singapore combines a city-state greening strategy with an explicit co-funding instrument. The National Parks Board introduced the Skyrise Greenery Incentive Scheme in 2009; by the 2026 scheme page it had benefited more than 200 buildings.[21] The scheme reimburses up to 50% of installation costs for rooftop and vertical greenery on existing buildings, capped at S$200 per square metre of planted roof area and S$500 per square metre of green wall coverage, with a minimum five-year maintenance undertaking.[21][22] Maintenance costs are not fundable, and reimbursement follows a site inspection confirming 80% greenery coverage against the approved plan.[22]'),
 P('The wider policy frame is the City in Nature vision and the Singapore Green Plan 2030, launched in February 2021.[21][26] Singapore reports green cover above 40% and 7,800 ha of safeguarded green space linked by about 340 km of park connectors.[23][26] The Green Plan targets greening 80% of buildings by gross floor area by 2030, and a 2021 ministerial statement reported that over 43% of buildings had been greened at that point.[25] The city also plans about 170,000 trees in industrial estates over ten years because those estates are among its hotter areas.[23]'),
 P('The heat evidence is long term. Singapore\'s Second National Communication recorded mean daily temperature of 26.9°C and an increase in green cover from 36% to 47% between 1986 and 2007 while population increased 68%.[24] The Fifth National Communication reports that the long-term 1991-2020 annual mean temperature is 27.8°C and that it is almost 1°C hotter than in the 1950s, partly due to UHI; it also notes the Cooling Singapore 2.0 digital urban climate twin and a UHI mitigation action plan piloting greenery and cool materials.[27]'),
 P('Transfer lesson: a reimbursement cap expressed per planted square metre is transparent and budgetable, and the five-year undertaking prevents short-lived installations.[21][22] The instrument is aimed at existing buildings, which is exactly the segment that new-build mandates miss.[21] The requirement to exclude maintenance costs means applicants must have an operating budget before installing.[22]'),
 P('Singapore\'s humid climate also changes the physics: evapotranspiration is available year-round, but high humidity reduces human comfort gains from shade alone.[50][66] A temperate city copying the S$200/m² cap should re-price it against local labour and structural conditions rather than importing the number.[21][70]'),
]

CITY['Bangkok'] = [
 H1('3.8 Bangkok, Thailand - tropical monsoon'),
 P('Bangkok has a long-standing planning base for roof greening. The Bangkok Master Plan on Climate Change 2013-2023 includes introduction of roof greening, with new buildings expected to incorporate it at design stage and old buildings targeted for renovation where conditions allow.[28] The same plan promotes rooftop and wall greening on government and private land through a Public Parks Office pilot, with design standards and an intention to treat the measure as an incentive in the comprehensive plan.[28] A legal review reported that no statute directly required green roofs at the time of that study, although building-control, energy-conservation and planning laws could support them.[29]'),
 P('Green Bangkok 2030, launched by BMA in 2019, is cited as the city\'s green-space initiative.[29] The comprehensive plan requires developments to set aside a biotope area of at least 50% of open space, and a 2024 Urban Heat Management Framework uses greening within a year-round intervention framework.[30] A 2025 policy discussion recommends requiring green roofs and heat-reflective materials in new buildings and using tax incentives for private adoption.[30]'),
 P('Bangkok now has a strong evidence base. The World Bank and BMA published Shaping a Cooler Bangkok in 2025 to quantify heat, health, productivity and infrastructure impacts and to identify targeted interventions for vulnerable communities.[31] A companion 2025 working paper analyses spatio-temporal UHI characteristics across land-use types.[32] This is a better monitoring foundation than the city\'s earlier plan documents.[28][31]'),
 P('No square-metre cost for Bangkok green roofs or cool pavements was found in the cited sources. The report therefore leaves the matrix cell explicit rather than inserting a regional average.[28][31] That omission is itself a finding: where monitoring is strong but procurement data are unpublished, cost transfer cannot be assessed.[31]'),
 P('Transfer lesson: a biotope share rule and a heat framework can coexist with weak enforcement, so the decisive addition is a measurable trigger tied to building approval.[29][30] Bangkok also illustrates why health and productivity evidence should precede capital spending: the 2025 World Bank study was commissioned precisely to quantify those losses before choosing interventions.[31]'),
]

CITY['Jakarta'] = [
 H1('3.9 Jakarta, Indonesia - tropical monsoon'),
 P('Jakarta operates under a national spatial requirement that large cities allocate 30% of area to green open space, split 20% public and 10% private.[33][34] The city set 2030 as its horizon and a target area of 198.70 km² to reach the 30% share.[33] Peer-reviewed work notes that Jakarta\'s green infrastructure target follows a central government decree and that the Provincial Spatial Plan 2030 promotes a green area factor, particularly for government buildings and vertical greenery.[34]'),
 P('Delivery has lagged. A 2021 report quoted the city parks and forestry office putting green open space at 9.97% of total area, against a target increase of 23 hectares per year in the 2017-2022 medium-term plan; the same report noted expert estimates that 325 to 650 hectares per year would be needed.[35] The peer-reviewed Jakarta study modelled local climate zones and found that adding more than 40% green cover in dense LCZ 8 and LCZ 3 zones reduced mean radiant temperature by about 2.5°C, but that most locations would see improvements below 3°C under the current target.[34]'),
 P('Building regulation is separate. Jakarta adopted Green Building Governor Regulation 38/2012, revised by Governor Regulation 60/2022 and aligned with national Ministerial Regulation 21/2021.[36][37] The Climate Action Plan 2021-2050 was adopted under Governor Decree 90/2021, and a 2021 best-practice compilation records Gubernatorial Instruction 17/2021 on climate quick wins.[37][75] C40\'s baseline work explicitly asks for feasibility analysis of green roofs or vegetation cover on buildings, which indicates that a mandate was under consideration rather than in force.[37]'),
 P('No city-specific square-metre cost for green roofs or cool pavements was found in the cited sources.[34][36][37] The only comparable per-area figure in the reviewed material is the generic World Bank primer range for cool-roof price premiums from zero to US$16.14/m² depending on roof system, which is not Jakarta procurement data and is not inserted into the matrix.[62]'),
 P('Transfer lesson: a statutory area target without a land assembly or enforcement mechanism will not close the gap.[33][35] Jakarta\'s experience argues for a two-track approach: keep the long-run 30% spatial goal, but add an immediate building-level instrument with a per-square-metre trigger that applies to roofs already in private ownership.[34][36]'),
]

CITY['Seoul'] = [
 H1('3.10 Seoul, South Korea - humid continental / monsoon'),
 P('Seoul\'s principal instrument is scale of planting. The city ran A Thousand Forests, A Thousand Gardens from 2014 to 2018 and announced the Giving Tree Project 2022-3000 to plant 30 million trees by 2022.[38] In 2019 it planted 8.27 million trees, 165% of that year\'s 5 million target, and the parks policy page reports 30,315,848 trees planted since 2014.[38][39] The same page states that forests reduce summer daytime temperature by 3-7°C and raise humidity by 9-23%.[39]'),
 P('Planting is being reoriented from quantity to location. A 2020 announcement says the city will move to strategic plans for what to plant and where, in response to particulate matter, heat waves and UHI.[38] The Urban Wind Path Forests programme creates tree corridors along rivers and roads so that cooler air from Gwanaksan and Bukhansan mountains can reach the centre, with work planned from late 2020 to the end of 2021.[40] An expressway programme planned about 2.1 million trees along three roads by 2022 with a total spend of KRW 16 billion, about US$13 million at the time of the announcement.[74]'),
 P('Funding is collaborative. An MOU with HSBC committed KRW 3 billion to select one urban-forest site per year, with three sites planned up to 2024; the first site was about 1,000 m² around Mullae Neighbourhood Park.[41] These are project budgets, not citywide per-square-metre costs.[41][74]'),
 P('An analyst estimate can be computed from the expressway programme: KRW 16,000,000,000 divided by 2,100,000 trees gives about KRW 7,619 per tree, equivalent to about US$6.19 per tree using the exchange ratio stated in the city release of US$13 million for KRW 16 billion.[74] Formula: 16,000,000,000 / 2,100,000 = 7,619.05; and 13,000,000 / 2,100,000 = 6.19. This is an analyst estimate of an average across a multi-year programme, not a planting contract price.[74]'),
 P('Transfer lesson: connect green corridors to existing wind paths rather than planting randomly, and use corporate co-funding for visible demonstration sites.[40][41] The reported 3-7°C daytime cooling is a municipal estimate for forest areas, not a predicted citywide air-temperature reduction, and should not be transferred as auniversal benefit figure.[39]'),
]

MATRIX_HEAD = ['City','Region / climate','Green-roof mandate','Canopy / green target','Cool-pavement retrofit','Canopy / heat GIS','Funding model','Reported cost, local currency per m²','Sources']
MATRIX_ROWS = [
 ['Toronto','North America; humid continental','Graduated bylaw: 20-60% of available roof space by floor area above 2,000 m² [1]','40% canopy by 2050; 28.4-31% estimated current [3][4]','Cool roof alternative for large industrial roofs; no cool-pavement programme located [1]','Census-tract heat vulnerability index; 2025 overnight exposure modelling [6][71][72]','Cash-in-lieu CA$200/m² funds grants; incentive CA$100/m² [1][5]','Extensive new CA$182/m²; retrofit CA$371/m² [5]','[1][3][4][5][6][71]'],
 ['Phoenix','North America; hot semi-arid','No green-roof mandate located; cool-roof option for industrial [1][7]','25% average canopy by 2030 [10][11]','36-mile pilot in 2020; 200+ miles by 2024; up to 12°F surface reduction [7][8][9]','Published tree canopy cover map [11]','Municipal street maintenance budget [7]','US$1.90-2.60/m² seal-coat material PROXY, not Phoenix price [59]','[7][8][9][10][11][59]'],
 ['Austin','North America; humid subtropical','SITES rating in local policy; no green-roof mandate located [45][46]','At least 50% canopy by 2050; 41% in 2022 data [45][46]','CoolSeal pilot contract ≤ US$305,000 (2024); 80/20 federal application [47][48]','Tree inventory under study at about US$10m estimate [46]','City operating budget plus FHWA 80/20 cost share [47][48]','US$1.50-2.60/m² coating material PROXY [59]','[45][46][47][48][49][59]'],
 ['Barcelona','Europe; Mediterranean','Productive-roof bylaw proposed; competition requires ≥50% area or 200 m² [12][14]','34,100 m² green roofs and walls; adapted species 30% to 40% [12]','Permeable surfaces promoted; no pavement retrofit cost located [12][13]','1,764.4 ha flat roof stock; 67% of total roof area [12]','Municipal green-roof competition subsidies [14]','Not reported in cited sources','[12][13][14][15]'],
 ['Milan','Europe; Mediterranean transition','Green roofs and walls promoted in Piano Aria e Clima [18][19]','220,000 city trees by 2030; 3m metropolitan ForestaMI target [16][18][19]','Draining surfaces promoted; C40 cool-surface member [18][53]','Tree census 248,037; annual planting about 20,000 [73]','ForestaMI fund from firms and citizens; EUR 2.3m public award [16][20]','Not reported per m² in cited sources','[16][17][18][19][20][53][73]'],
 ['Amsterdam','Europe; oceanic','Tender points: 40% or 60% roof coverage; 30-point threshold [42][44]','Groennorm for new public space; max 25% on private plots [44]','No cool-pavement programme located','Tender point schedule; green norm applies to new public space [42][44]','Municipal green-roof subsidy; 5-year and 30 m² conditions [43]','Not reported per m² in cited sources','[42][43][44]'],
 ['Singapore','Asia; tropical rainforest','No blanket mandate located; SGIS co-funds existing buildings [21]','Green cover above 40%; 80% of buildings greened by GFA by 2030 [25][26]','Cool materials piloted under UHI action plan; no citywide retrofit [27]','Cooling Singapore 2.0 digital urban climate twin [27]','Up to 50% reimbursement, cap S$200/m² roof and S$500/m² wall [21][22]','S$200/m² roof grant cap; S$500/m² wall cap [21]','[21][22][23][25][26][27]'],
 ['Bangkok','Asia; tropical monsoon','Roof greening promoted; no direct mandate found in legal review [28][29]','Biotope ≥50% of open space in developments [30]','Heat-reflective materials proposed for new buildings [30]','BMA-World Bank heat mapping and 2025 framework [31][32]','BMA delivery plus World Bank analytical support [31]','Not reported in cited sources','[28][29][30][31][32]'],
 ['Jakarta','Asia; tropical monsoon','Green building Pergub 60/2022; roof greening under feasibility review [36][37]','30% green open space by 2030; 20% public plus 10% private [33][34]','No cool-pavement retrofit located','Green area factor in spatial plan; LCZ comfort modelling [34]','Statutory public-private split; municipal and national regulation [33][34][36]','Not reported in cited sources','[33][34][35][36][37][75]'],
 ['Seoul','Asia; humid continental / monsoon','No green-roof mandate located; urban forest programme [38][39]','30m trees by 2022; 30,315,848 planted since 2014 [38][39]','Wind-path forests; no cool-pavement programme located [40]','Site selection by strategic planting and wind-corridor mapping [38][40]','KRW 3bn corporate MOU; KRW 16bn expressway programme [41][74]','KRW 7,619/tree ANALYST ESTIMATE from programme budget [74]','[38][39][40][41][74]'],
]

MATRIX = [
 H1('4. City-by-city comparison matrix'),
 P('Table 1 is the single comparison matrix for all ten cities. It holds the policy instruments, target, retrofit status, spatial data, funding model, a cost field and source IDs in one object. Cells use short phrasing to keep the table on one page; narrative detail is in Chapter 3.[1][7][21][42]'),
]

def matrix_table():
    data=[[Paragraph(h,S['cellh']) for h in MATRIX_HEAD]]
    for row in MATRIX_ROWS:
        data.append([Paragraph(c,S['cell']) for c in row])
    widths=[43,58,67,63,67,60,60,67,36]
    t=Table(data,colWidths=widths,repeatRows=1)
    st=[('BACKGROUND',(0,0),(-1,0),NAVY),('VALIGN',(0,0),(-1,-1),'TOP'),
        ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9BAEB5')),
        ('LEFTPADDING',(0,0),(-1,-1),3),('RIGHTPADDING',(0,0),(-1,-1),3),
        ('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F2F6F7')])]
    t.setStyle(TableStyle(st))
    return t

MATRIX += [
 matrix_table(),
 C('Table 1. Ten-city comparison matrix. "Not reported" means no figure was found in the cited public sources; it does not mean zero. PROXY marks a product cost from another jurisdiction. ANALYST ESTIMATE values are derived in Chapter 3 with formulas. Currency is not converted.[5][59][74]'),
 callout('Internal consistency rule',
  'A city listed as having no mandate in the mandate column cannot be credited with a compliance target elsewhere in the row. '
  'Costs appear only where a cited source supplies a figure or where a labelled proxy or analyst estimate is shown.'),
 P('Reading across the rows, three structural clusters appear. Toronto and Amsterdam use regulatory levers on new development; Singapore and Barcelona rely more on reimbursement and competitions; Phoenix, Milan, Bangkok, Jakarta and Seoul emphasise surface or tree programmes with softer roof rules.[1][42][21][14][7][18][28][36][38] Austin sits between the first and third clusters, with a strong canopy goal and a grant-funded pavement pilot.[45][48]'),
]

COST = [
 H1('5. Cost and performance benchmark per square metre'),
 P('Cost per square metre is the most requested and least comparable metric in UHI policy. A green roof includes structure, waterproofing, growing medium, plants and maintenance; a cool coating is a surface application with a short and variable service life; a tree programme is usually reported per tree.[5][58][70] US EPA explicitly warns that pavement cost comparisons are difficult because region, contractor, season, materials, site access, soils, project size, traffic and design life all shift the result.[57][58]'),
 H2('5.1 Green roofs'),
 P('Toronto offers the clearest anchored figures. Staff reported about CA$182/m² incremental cost for extensive roofs on new buildings and an average CA$371/m² across six retrofit case studies.[5] The city recommended a CA$100/m² incentive and up to CA$1,000 toward a structural assessment.[5] Canadian guidance puts green roof installation in a broader CA$150-700/m² band.[70] The matrix uses the two city-reported figures and leaves other cities blank rather than importing Toronto prices.[5]'),
 P('Analyst estimate, illustrative scale: retrofitting 1 ha of roof at the Toronto case-study average costs CA$371 x 10,000 = CA$3,710,000. Formula: 10,000 m² x CA$371/m². This shows why coverage mandates need a structural-screening grant; it is an analyst estimate, not a budget line.[5]'),
 H2('5.2 Cool roofs and cool pavements'),
 P('LBNL regional work found cool-roof cost premiums of zero to US$2.15/m² and annual direct energy savings of US$10.9 million, or US$0.15/m² of roof, in a region of 1.5 million people.[60] A code analysis gives a typical premium of zero to US$2.20/m² and finds such roofs cost-effective across California climate zones 2-16 for premiums up to US$2.20/m².[61] The World Bank primer gives a wider product table, from zero premium for light aggregate or white membranes to US$16.14/m² for some field-applied coatings, and reports one cool-roof system reducing indoor temperature by 2-3°C at US$20/m².[62]'),
 P('For pavements, EPA lists conventional asphalt at US$0.10-1.50 per square foot and chip seals with light aggregate at US$0.10-0.15 per square foot, with surface application service lives of two to eight years.[58] The product-level Los Angeles slides give material costs of US$1.50-2.00/m² for an asphaltic coating and US$1.90-2.60/m² for a water-based cool seal, with solar reflectance from 0.19 to 0.33.[59] The matrix labels these as proxies for Phoenix and Austin; the cities themselves do not publish a comparable cost per square metre in the cited sources.[7][47][59]'),
 P('Performance also varies. Phoenix reported daytime surface reductions up to 12°F but modelled only about 0.55°F air cooling for widespread use.[8][9] Austin reported about 6°F surface cooling in mid-afternoon, slight night cooling near 0.5°F, and decay of the initial surface difference from 20°F to 6°F within months.[49] Ziter et al. found canopy cooling strongest above 40% cover at 60-90 m scale and only limited night-time canopy effect.[66] Surface temperature is therefore a poor proxy for pedestrian heat exposure.[66][67]'),
 H2('5.3 Trees and green space'),
 P('Tree costs are not reported per square metre in the city sources. The Milan award permits only an upper-bound per-tree analyst estimate of EUR 76.67, using EUR 2.3 million divided by 30,000 trees.[20] Seoul allows an analyst estimate of KRW 7,619, about US$6.19 per tree, from a KRW 16 billion programme covering about 2.1 million trees.[74] Both figures are averages over mixed multi-year programmes, not planting contracts.[20][74]'),
 H2('5.4 Choosing the right metric before choosing the product'),
 P('The metric families in the cited sources answer different questions. Surface temperature, used by Phoenix and Austin, measures the skin temperature of a coated street and is easy to monitor with infrared sensors, but it overstates pedestrian benefit because it ignores shade and wind.[8][49][66] Air temperature, modelled in the Phoenix phase-two report at about 0.5°F for citywide adoption, is closer to heat exposure but is hard to attribute to one intervention in a complex urban canopy.[9][67] Mean radiant temperature, used in the Jakarta comfort modelling, captures radiative load on a person and is therefore closer to thermal sensation, but it requires a different protocol.[34][66]'),
 P('This report recommends publishing at least two metrics for every pilot: one surface measure and one human-exposure measure.[49][34] WHO surveillance guidance supports the second requirement because heat-health action depends on detecting health-relevant exposure, not on verifying a product claim.[52] Phoenix and Austin both commissioned independent university analysis, which is why their limitations are visible at all.[8][9][49] Where only procurement documents are available, the reported surface figure is labelled as such in the matrix.[7][8][49]'),
 H2('5.5 What the cost comparison does not show'),
 P('A square-metre price omits service life. EPA gives surface application lives of two to eight years for common pavement treatments, so an annualised cost can differ materially from an initial material price even before labour is counted.[58] A green roof has a longer design life but a much higher initial cost and a structural precondition.[5][70] The Toronto retrofit band of CA$150-700/m² and the city-reported CA$371/m² average reflect different scopes depending on the case study.[5][70]'),
 P('A second omission is distribution. A cheap coating deployed uniformly can miss the neighbourhoods with the highest vulnerability, while an expensive green roof on one public building can deliver little block-scale cooling.[66][71] C40 reports that its members increasingly target cool-surface investment by vulnerability map rather than uniform coverage, consistent with Pattern 2.[53][55][66]'),
 callout('Comparability verdict',
  'The matrix is internally consistent because it reports source currency, source metric and proxy status. It does not claim that a '
  'CA$371/m² retrofit, a US$2.20/m² cool-roof premium and a KRW 7,619 tree are interchangeable units.[5][61][74]'),
]

PATTERNS = [
 H1('6. Synthesis: exactly three transferable policy patterns'),
 P('This chapter identifies three, and only three, patterns that recur across the case studies and that have a plausible mechanism in the assessed evidence. Each pattern states the observable policy form, the evidence for it, and the condition under which it travels.[50][66]'),
 H2('Pattern 1 - Regulate or pay at the point of development'),
 P('The first pattern converts a broad heat goal into a decision that a developer or owner must make at a defined trigger: a building permit, a tender, or a grant application. Toronto uses floor-area thresholds and a cash-in-lieu route.[1] Amsterdam uses a 30-point tender threshold with roof shares of 40% or 60%.[42][44] Singapore pays up to half of rooftop installation cost on existing buildings, capped per square metre.[21] Barcelona uses a competition with a 50%-or-200 m² floor.[14]'),
 P('The mechanism is administrative: a trigger that is already part of the development process is cheaper to enforce than a citywide retrofit programme. It also creates a fund where cash-in-lieu is used, as in Toronto.[1][5] The condition for transfer is a functioning permit or tender system and a published calculation method. Without those, the rule becomes aspirational, as Jakarta\'s statutory 30% green-space share demonstrates when annual addition rates are far below what the target requires.[33][35]'),
 H2('Pattern 2 - Target investment with spatial data, not citywide averages'),
 P('The second pattern uses GIS to put trees, roofs and coatings where heat exposure and vulnerability overlap. Toronto combines a census-tract heat vulnerability index with modelled overnight exposure.[6][71][72] Phoenix publishes canopy cover.[11] Bangkok has BMA-World Bank heat maps and a 2025 framework.[31][32] Jakarta\'s green area factor and LCZ modelling show where added cover changes mean radiant temperature most.[34] Milan directs planting to the most heat-vulnerable areas.[19]'),
 P('The mechanism is supported by peer-reviewed evidence: cooling from canopy is scale-dependent, strongest above 40% cover at the block scale, and night-time heat is driven more by impervious surface than canopy.[66] A citywide average therefore hides the places where an intervention produces measurable cooling. The condition for transfer is a minimum dataset: land cover, canopy, impervious surface and a vulnerability layer. Austin\'s estimated US$10 million tree inventory shows the cost of starting from zero.[46]'),
 H2('Pattern 3 - Bundle surface cooling with heat-health triggers and monitoring'),
 P('The third pattern treats physical cooling as one component of a heat-health system. WHO places exposure reduction inside an eight-element plan with warning systems, communication, health-system resilience, surveillance and learning.[52] IPCC warns that adaptation is most effective when grey infrastructure, nature-based solutions and social policy act together.[51] C40 reports that its member cities pair cool surfaces and trees with heat-vulnerability mapping and neighbourhood-level implementation.[53][55] Toronto maps cooling and vulnerability together; Bangkok\'s 2025 World Bank study quantifies health and productivity losses before selecting investments.[6][31]'),
 P('The mechanism is risk management: surfaces fail, coatings weather and trees die, so a health plan protects residents while the capital programme is still being delivered.[49][73][52] The condition for transfer is an institution that can issue warnings and monitor outcomes; a public-works department alone cannot deliver the pattern.[52][69]'),
 callout('Scope discipline',
  'No fourth pattern is claimed. Funding variety, public engagement and corporate partnerships are treated as implementation details inside the three patterns, not as independent transferable mechanisms.[16][41][54]'),
]

TRANSFER = [
 H1('7. Policy transferability across climate zones and governance models'),
 P('Transfer is not copy-paste. The first filter is climate. Stewart and Oke require comparison between comparable local climate zones rather than city labels.[67] A humid continental city can borrow Toronto\'s roof ladder but must re-price structural loads and heating penalties; a hot semi-arid city can borrow Phoenix\'s test-and-scale method but cannot assume the same night-time benefit; a tropical monsoon city can borrow Singapore\'s per-square-metre grant but must account for year-round humidity and high rainfall.[1][7][21][50][66]'),
 P('The second filter is fiscal capacity. Toronto recycles cash-in-lieu into grants, Singapore caps reimbursement, Amsterdam scores tenders, and Austin uses an 80/20 federal share.[1][21][42][48] These are four different ways to move the same cost: mandatory contribution, capped subsidy, procurement preference and external grant. A mid-sized city with a small budget should begin with the procurement preference because it consumes no capital outlay, then add a capped grant once administrative capacity exists.[42][21]'),
 P('The third filter is governance. Toronto and Austin both publish audits or staff reports that expose delivery gaps; Austin\'s auditor found unclear targets and coordination problems even after a strong plan was adopted.[5][46] Singapore\'s scheme has a single accountable agency and a five-year maintenance condition.[21][22] Bangkok\'s World Bank partnership shows how external analysis can substitute temporarily for weak in-house monitoring but not for permanent staff.[31][32]'),
 P('A simple transfer test follows. Ask whether the policy has a legal or budgetary trigger, a spatial dataset, a maintenance rule and an outcome metric. Toronto scores four of four on roofs but relies on estimated canopy rather than a complete parcel registry.[1][4] Phoenix scores well on trigger and monitoring for pavement but has no published cost per square metre.[7][9] Jakarta scores on trigger and target but not on annual delivery.[33][35] Bangkok scores on monitoring but not yet on a binding roof trigger.[29][31]'),
 TransferDiagram(),
 C('Figure 2. Illustrative analyst schematic of the transfer sequence. Arrows indicate policy logic, not measured causal effects.[50][52][67]'),
 P('Transfer risk is highest when a headline target is moved without its financing mechanism. Jakarta\'s 30% target has a legal basis and a clear area requirement, but reported progress of 9.97% in 2021 and annual addition rates far below expert estimates show the gap.[33][35] Conversely, Singapore\'s S$200/m² cap is modest in absolute terms but is attached to a real reimbursement process and an 80% coverage inspection.[21][22]'),
 P('The matrix supports one more caution: six of the ten cities have no reported per-square-metre cost in the cited sources.[12][16][28][33][38][42] This is a reporting gap, not evidence that no expenditure occurs. A transfer agreement should therefore require the donor city to share procurement documents, not only policy text.[31][59]'),
]

SCENARIO = [
 H1('8. Scenario analysis for a mid-sized city'),
 P('The scenario is deliberately generic. Consider a mid-sized city of about 500,000 residents with a humid temperate climate, an existing 25% canopy estimate, a small capital budget and no detailed heat map. The estimates below are analyst estimates built only from cited input values; they are illustrative planning arithmetic, not forecasts.[4][5][42][59][66]'),
 H2('Scenario A - minimum-cost procurement lever'),
 P('Adopt an Amsterdam-style tender point rule requiring 40% green coverage on at least 60% of eligible new public roofs, with a 30-point threshold.[42][44] No direct capital grant is required. Analyst estimate of administrative cost: zero new grant outlay, since the instrument reallocates an existing tender process; the city must still fund plan review. Expected cooling cannot be quantified without local land-cover data, so the honest position is to state no numeric benefit.[42][66]'),
 H2('Scenario B - capped retrofit grant'),
 P('Add a Singapore-style reimbursement capped at the equivalent of S$200 per planted square metre on existing roofs, but re-price to local conditions rather than importing the Singaporean currency value.[21] Analyst estimate for 1 ha of retrofit at the Toronto case-study average of CA$371/m²: CA$3,710,000 gross, using 10,000 m² x CA$371/m².[5] If the city covered 25% of that cost, the public outlay would be CA$927,500. Formula: 3,710,000 x 0.25. These are analyst estimates using Canadian costs and a locally chosen share; they are not a bid.[5]'),
 H2('Scenario C - cool-surface and tree package'),
 P('Use an EPA-equivalent seal-coat proxy of US$1.50-2.60/m² for a 100,000 m² pilot street area.[59] Analyst estimate: 100,000 x US$1.50 = US$150,000 at the low end and 100,000 x US$2.60 = US$260,000 at the high end, material only.[59] Add a tree-planting component priced with Seoul\'s programme average of about US$6.19 per tree: 10,000 trees x US$6.19 = US$61,900.[74] Both products are proxies from other jurisdictions and exclude labour, maintenance and replacement.[59][74]'),
 H2('Recommended sequence'),
 P('Start with A, because it costs no grant money and creates a dataset through tender submissions.[42] Use the first two years to build the minimum GIS layer recommended by Pattern 2: canopy, impervious cover and a vulnerability index.[46][66][71] Then run C as a monitored pilot with before-and-after surface and air measurements, following Phoenix and Austin rather than relying on vendor claims.[7][9][49] Introduce B only after the grant cap can be set from local bids.[21][5]'),
 P('Decision rule: if the city cannot name an agency responsible for heat warnings and for monitoring, delay capital spending and fund the heat-health plan first, consistent with WHO and the World Bank framework.[52][68][69] If it can, proceed with A plus the GIS layer in year 1, C in year 2 and B in year 3.[42][49][21]'),
 callout('Uncertainty note',
  'All scenario numbers are analyst estimates. None is a quoted municipal budget. Inputs are Toronto retrofit cost [5], Amsterdam tender design [42], EPA coating material ranges [59], Seoul programme averages [74] and peer-reviewed canopy thresholds [66].'),
]

LIMITS = [
 H1('9. Limitations and research agenda'),
 P('First, city documents are not evaluation studies. A plan target is evidence of intent, not delivery. Toronto\'s 40% target and Austin\'s 50% target are both accompanied by lower measured canopy estimates.[4][46] Second, the metrics differ: land surface temperature, air temperature, mean radiant temperature and modelled night exposure are not interchangeable.[67][66][6]'),
 P('Third, cost coverage is incomplete. Six cities have no reported per-square-metre cost in the cited sources, and the two filled pavement cells use US product proxies from California rather than local procurement data.[59][12][16][28][33][38][42] Fourth, the review relies on public English-language or officially translated documents; some municipal material exists only in local languages and was not accessible for this study.[16][28][36]'),
 P('Fifth, causal attribution is weak. Toronto\'s heat risk projection, Phoenix\'s avoided air-conditioning estimate and Seoul\'s forest cooling figures are model outputs or programme estimates rather than measured citywide counterfactuals.[6][9][39] The report therefore presents them as conditional and attributes them explicitly.[6][9][39]'),
 P('Research agenda: (a) publish procurement prices per square metre for all ten cities; (b) standardise canopy and impervious-surface mapping to LCZ definitions; (c) publish maintenance and replacement costs over at least five years; and (d) evaluate night-time pedestrian exposure rather than surface temperature alone.[67][59][22][66]'),
]

DATA_NOTES = [
 H1('Appendix B - Analyst calculations and data notes'),
 P('This appendix records every derived figure used in the report. All are analyst estimates. Each shows its inputs, formula and source so that a reader can recompute or reject it. No derived figure is presented as a municipal budget or tender price.[5][20][42][59][74]'),
 H2('B.1 Barcelona roof-stock denominator'),
 P('Input: a 34,100 m² green-roof, wall and facade target and 1,764.4 ha of flat roof stock, 67% of total roof area.[12] Analyst estimate: 1,764.4 ha x 10,000 = 17,644,000 m²; 34,100 / 17,644,000 = 0.00193, or 0.19% of flat roof area. Caveat: not all flat roof is structurally or legally suitable.[12]'),
 H2('B.2 Milan per-tree upper bound'),
 P('Input: a EUR 2.3 million award for more than 30,000 trees.[20] Analyst estimate upper bound: 2,300,000 / 30,000 = EUR 76.67 per tree. Because the count is "more than" 30,000 and the award may cover other activities, the true average must be lower or differently allocated.[20]'),
 H2('B.3 Seoul expressway planting'),
 P('Input: about 2.1 million trees and KRW 16 billion, described in the city release as about US$13 million.[74] Analyst estimates: 16,000,000,000 / 2,100,000 = KRW 7,619 per tree; 13,000,000 / 2,100,000 = US$6.19 per tree. Caveat: a multi-year programme average, not a contract price.[74]'),
 H2('B.4 Toronto one-hectare retrofit illustration'),
 P('Input: CA$371/m² average installed cost across six retrofit case studies.[5] Analyst estimate: 10,000 m² x CA$371/m² = CA$3,710,000. A 25% public share would be CA$927,500. Caveat: no structural, design or maintenance cost is added.[5]'),
 H2('B.5 Austin and Phoenix coating material proxies'),
 P('Inputs: material costs of US$1.50-2.00/m² for asphaltic coating and US$1.90-2.60/m² for water-based cool seal.[59] Analyst estimates for a 100,000 m² pilot: 100,000 x 1.50 = US$150,000 low end; 100,000 x 2.60 = US$260,000 high end. Caveat: material only, from California product slides, not local procurement.[59]'),
 H2('B.6 Toronto canopy gap'),
 P('Inputs: 40% canopy by 2050 target and an estimated current canopy of 28.4-31%.[3][4] Analyst estimate of stated gap: 40 - 28.4 = 11.6 percentage points at the low current estimate, and 40 - 31 = 9.0 points at the high estimate. Caveat: both figures are municipal estimates using different inventory years.[3][4]'),
 H2('B.7 Matrix internal consistency'),
 P('The matrix has ten city rows and nine columns. Cost cells contain a source figure, a labelled PROXY or an ANALYST ESTIMATE; no cell converts currency.[5][59][74] A city with "no mandate located" in the mandate column is not credited with a mandate elsewhere. Missing values read "Not reported in cited sources", never zero.[1][7][12][28][36][42]'),
 H2('B.8 Narrative balance'),
 P('Chapter 3 allocates one dedicated section to each of the ten cities, in the same order as Table 1. No city has a separate chapter outside Chapter 3; Toronto and Phoenix appear in worked examples and the transfer discussion, but those examples are drawn from the shared evidence base rather than additional city profiles.[1][7]'),
]

METHOD = [
 H1('Appendix A - Methodology'),
 H2('A.1 Search and selection'),
 P('Sources were discovered by targeted web searches of municipal domains, intergovernmental organisations and peer-reviewed journals, then checked by extracting the public page or document where possible. Inclusion required a named publisher, a public URL and a statement relevant to at least one of five fields: green roof rule, canopy target, cool surface, spatial data or funding. Foundational pre-2020 documents were included only where a target remained operative during 2020-2026.[1][10][21][28]'),
 H2('A.2 Coding'),
 P('Each source was assigned a stable numeric ID used throughout the report and in sources.csv. Municipal documents were coded as primary policy evidence; IPCC, WHO and peer-reviewed papers as contextual or causal evidence; C40 and World Bank materials as framework and benchmark evidence.[50][52][66][53][68] Where two sources conflict, the more primary source is preferred and the conflict is stated: Bangkok\'s legal review found no direct green-roof mandate, so the matrix records promotion rather than obligation.[28][29]'),
 H2('A.3 Quantitative rules'),
 P('Rule 1: every number used as evidence receives at least one inline citation. Rule 2: currencies are not converted and the source currency is printed. Rule 3: derived numbers carry the label analyst estimate and show the formula and inputs. Rule 4: product costs from another jurisdiction are labelled PROXY. Rule 5: "not reported" means no figure was located in the cited sources; it is not a zero.[5][59][21][74]'),
 H2('A.4 Matrix construction'),
 P('The matrix has ten city rows and nine columns. Column meanings are fixed: mandate records a binding or funded roof rule; canopy records a quantified target or mapped proxy; retrofit records a named cool-surface programme; GIS records spatial monitoring; funding records the fiscal mechanism; cost records a source figure, proxy or analyst estimate; sources lists IDs. A city without a mandate is not credited with one elsewhere in the row.[1][7][42][21]'),
 H2('A.5 Diagram construction'),
 P('Both figures were drawn with reportlab primitives (rectangles, polygons, circles, lines and text) directly in the build script. Figure 1 is a diagrammatic region map; city positions encode nothing. Figure 2 is a policy logic flow; arrow direction encodes an analyst-recommended sequence and not a measured causal path.[67][50][52]'),
 H2('A.6 Verification'),
 P('The PDF is built with reportlab using the built-in Helvetica family. Verification opens the file with pypdf, checks page count against the 28-35 requirement, extracts cover text for the bounty ID and confirms the References section is present. The build script and source ledger companion file are written to the same scratch directory.[50]'),
]

def refs_block():
    out=[H1('Appendix C - References'),
         P('All '+str(len(SOURCES))+' entries are public, named sources retrieved during this study. Numeric IDs match inline citations. URLs were live at retrieval; access dates are given where the source carries no publication year.[50][52]')]
    # one-column list so references flow naturally across pages
    for sid,short,full,url in SOURCES:
        out.append(Paragraph(f'[{sid}] {full} {url}',S['ref']))
    return out

# ---------------------------------------------------------------- build
def make_story(toc_entries, cover_done=True):
    st=[]
    def E(block): st.extend(copy.deepcopy(block))
    E(COVER)
    st += [NextPageTemplate('main'), PageBreak()]
    # TOC
    st.append(H1('Contents'))
    st.append(P('Page numbers refer to the page on which each chapter heading appears. Figures and tables are listed with their chapters.[50]'))
    for title,pg in toc_entries:
        st.append(Paragraph(f'{title}  <font color="#0E7C86">{pg}</font>',S['toc']))
    st.append(Spacer(1,12))
    st.append(copy.deepcopy(callout('How to use this report',
      'Chapter 3 gives equal weight to each of the ten cities. Table 1 in Chapter 4 is the single comparison matrix. '
      'Chapter 6 contains exactly three patterns, Chapter 7 tests transfer, Chapter 8 runs a mid-sized-city scenario. '
      'Appendix A documents method; Appendix C lists all '+str(len(SOURCES))+' sources.')))
    st.append(PageBreak())
    for block in (EXEC,SCOPE,CONTEXT)+tuple(CITY[c] for c in
        ('Toronto','Phoenix','Austin','Barcelona','Milan','Amsterdam','Singapore','Bangkok','Jakarta','Seoul'))+(
        MATRIX,COST,PATTERNS,TRANSFER,SCENARIO,LIMITS,METHOD,DATA_NOTES,refs_block()):
        E(block); st.append(PageBreak())
    st.pop()
    return st

HEADINGS = [
 ('Executive summary','Executive summary'),
 ('1. Scope, research questions and evidence hierarchy','1. Scope, research questions and evidence hierarchy'),
 ('2. Climate zones, heat evidence and policy context','2. Climate zones, heat evidence and policy context'),
 ('3.1 Toronto, Canada - humid continental','3.1 Toronto, Canada'),
 ('3.2 Phoenix, United States - hot semi-arid','3.2 Phoenix, United States'),
 ('3.3 Austin, United States - humid subtropical','3.3 Austin, United States'),
 ('3.4 Barcelona, Spain - Mediterranean','3.4 Barcelona, Spain'),
 ('3.5 Milan, Italy','3.5 Milan, Italy'),
 ('3.6 Amsterdam, Netherlands','3.6 Amsterdam, Netherlands'),
 ('3.7 Singapore','3.7 Singapore'),
 ('3.8 Bangkok, Thailand','3.8 Bangkok, Thailand'),
 ('3.9 Jakarta, Indonesia','3.9 Jakarta, Indonesia'),
 ('3.10 Seoul, South Korea','3.10 Seoul, South Korea'),
 ('4. City-by-city comparison matrix','4. City-by-city comparison matrix'),
 ('5. Cost and performance benchmark per square metre','5. Cost and performance benchmark'),
 ('6. Synthesis: exactly three transferable policy patterns','6. Synthesis: exactly three'),
 ('7. Policy transferability across climate zones and governance models','7. Policy transferability'),
 ('8. Scenario analysis for a mid-sized city','8. Scenario analysis for a mid-sized city'),
 ('9. Limitations and research agenda','9. Limitations and research agenda'),
 ('Appendix A - Methodology','Appendix A - Methodology'),
 ('Appendix B - Analyst calculations and data notes','Appendix B - Analyst calculations'),
 ('Appendix C - References','Appendix C - References'),
]

def build_with(toc_entries):
    d = BaseDocTemplate(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM,
                        topMargin=TM, bottomMargin=BM,
                        title='Urban Heat Island Mitigation: Comparative Policy Analysis 2020-2026',
                        author='Independent research desk', subject='Comparative UHI policy analysis')
    f = Frame(LM,BM,CW,H-TM-BM,id='main')
    d.addPageTemplates([PageTemplate(id='cover',frames=[Frame(LM,BM,CW,H-TM-BM,id='cf')],onPage=on_cover),
                        PageTemplate(id='main',frames=[f],onPage=on_page)])
    d.build(make_story(toc_entries))

initial=[(t,'--') for t,_ in HEADINGS]
build_with(initial)
from pypdf import PdfReader
rd=PdfReader(OUT)
texts=[p.extract_text() or '' for p in rd.pages]
resolved=[]
for title,needle in HEADINGS:
    pg=next((i+1 for i,t in enumerate(texts) if needle in t and i>1), '--')
    resolved.append((title,pg))
print('PASS1 pages:',len(texts))
build_with(resolved)
rd=PdfReader(OUT)
texts=[p.extract_text() or '' for p in rd.pages]
print('PASS2 pages:',len(texts))
# re-resolve TOC after final build; if shifts, rebuild once more
resolved2=[]
for title,needle in HEADINGS:
    pg=next((i+1 for i,t in enumerate(texts) if needle in t and i>1), '--')
    resolved2.append((title,pg))
if resolved2!=resolved:
    build_with(resolved2)
    rd=PdfReader(OUT); texts=[p.extract_text() or '' for p in rd.pages]
    print('PASS3 pages:',len(texts))
print('HEADINGS:',resolved2)

# sources.csv
with open(CSVP,'w',newline='',encoding='utf-8') as fh:
    w=csv.writer(fh); w.writerow(['id','short_name','citation','url'])
    for row in SOURCES: w.writerow(row)

# verification
assert 28 <= len(texts) <= 35, f'page count {len(texts)} outside 28-35'
assert BOUNTY in texts[0], 'bounty ID missing from cover'
assert any('Appendix C - References' in t for t in texts), 'references section missing'
alltext='\n'.join(texts)
assert f'[{len(SOURCES)}]' in alltext, 'last reference id missing'
print('VERIFY OK: pages=%d, sources=%d, cover_id=True, references=True' % (len(texts),len(SOURCES)))
print('SIZE',os.path.getsize(OUT))
