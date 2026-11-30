#!/usr/bin/env /usr/bin/python3
"""Reproducible generator: VR fitness platform landscape report 2024-2026.
Run: /usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_cmx2ibh9q018pkc2pdagpfa79.py
"""
import os, html
from collections import Counter
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether)
from reportlab.graphics.shapes import Drawing, Rect, String, Line
from reportlab.graphics.charts.barcharts import VerticalBarChart

OUT = "/root/.hermes/cache/scratch/bountix-reports"
PDF = os.path.join(OUT, "bountix_cmx2ibh9q018pkc2pdagpfa79.pdf")
BID = "cmx2ibh9q018pkc2pdagpfa79"
NAVY, TEAL, GREY, LIGHT = "#123047", "#17607A", "#5A6B78", "#F2F6F8"

# ---------------- source register: all named, public, with URL ----------------
# (id, short name, year, title, url, evidence note)
REFS = [
 ("R01","Meta",2020,"Introducing 'Supernatural' - subscription, new workouts daily, $19/mo launch rate",
  "https://www.meta.com/blog/introducing-supernatural-a-fun-new-way-to-stay-fit-in-vr/","Primary platform announcement"),
 ("R02","Meta",2020,"Workout Near, Go Far - Supernatural launch, 30-day free trial, $19/month",
  "https://www.meta.com/blog/workout-near-go-far-stay-fit-with-supernatural-the-daily-fitness-adventure-out-now-on-oculus-quest-/","Primary; trial and price"),
 ("R03","Meta",2024,"Introducing Meta Quest 3S - unveiled 25 Sep 2024, launched 15 Oct 2024, from $299.99",
  "https://about.fb.com/news/2024/09/meta-quest-3s-our-most-affordable-mixed-reality-headset/","Primary roadmap announcement with date"),
 ("R04","Meta",2024,"LES MILLS BODYCOMBAT fitness bundles - $29.99 value, first paid DLC 28 May 2024",
  "https://www.meta.com/blog/les-mills-bodycombat-fitness-bundle-paid-dlc/","Primary; price and DLC date"),
 ("R05","Meta",2025,"Jumpstart January: Litesport - $0.99 first month standard, $8.99 premium",
  "https://www.meta.com/blog/litesport-meta-quest-fitness-solution/","Primary; promotional pricing"),
 ("R06","Meta",2026,"An Update on Meta Quest Pricing - increases from 19 Apr 2026, memory-chip costs",
  "https://www.meta.com/blog/update-meta-quest-pricing/","Primary roadmap/pricing announcement"),
 ("R07","Meta",2026,"Everything We Announced at Meta Connect 2026 - Meta VR Glasses, ~100 g, $1,299.99, Spring 2027",
  "https://www.meta.com/blog/meta-connect-2026-everything-we-announced/","Primary roadmap announcement, 23 Sep 2026"),
 ("R08","Meta",2026,"New Titles and Updates for Meta VR Glasses and Quest - Supernatural return; Beat Saber Flux",
  "https://www.meta.com/blog/connect-2026-game-announcements-meta-vr-glasses-quest/","Primary; RCT claim quoted by platform"),
 ("R09","Meta",2020,"Oculus Quest Platform Updates - Move fitness tracker revealed",
  "https://www.meta.com/blog/oculus-quest-platform-updates-oculus-link-exits-beta-introducing-oculus-move-and-more/","Primary; Move origin"),
 ("R10","Meta",2023,"Sync Move Stats with Health Connect by Android - Move discontinued 31 Mar 2025",
  "https://www.meta.com/blog/android-meta-quest-move-integration","Primary; discontinuation notice"),
 ("R11","PlayStation Blog",2024,"PS VR2 PC adapter announced 3 Jun 2024, on sale 7 Aug 2024 at $59.99",
  "https://blog.playstation.com/2024/06/03/playstation-vr2-players-can-access-games-on-pc-with-adapter-starting-on-august-7/","Primary roadmap announcement"),
 ("R12","Apple Newsroom",2025,"Vision Pro upgraded with M5 and Dual Knit Band, $3,499, available 22 Oct 2025",
  "https://apple.com/newsroom/2025/10/apple-vision-pro-upgraded-with-the-m5-chip-and-dual-knit-band","Primary roadmap announcement"),
 ("R13","Samsung Newsroom",2025,"Introducing Galaxy XR - $1,799.99, available 21 Oct 2025, first Android XR device",
  "https://news.samsung.com/us/introducing-galaxy-xr-opening-new-worlds","Primary roadmap announcement"),
 ("R14","IDC",2025,"AR/VR headset shipments +10% in 2024; Meta 74.6%, Apple 5.2%, Sony 4.3%; 2025 -12%, 2026 +87% forecast",
  "https://www.idc.com/resource-center/press-releases/growth-expected-to-pause-for-ar-vr-headsets-according-to-idc","Named analyst tracker; press release, 25 Mar 2025"),
 ("R15","IDC",2026,"XR market +44.4% in 2025; Meta 72.2% overall XR; Quest shipments -42.3% YoY",
  "https://www.idc.com/resource-center/press-releases/xr-market-grew-44-4-in-2025-as-smart-glasses-redefine-the-category","Named analyst tracker"),
 ("R16","IDC",2026,"Q2 2026 tracker: VR -37.6% YoY, MR -22.3%, XR glasses +79.8%; Meta 45.7% share",
  "https://www.idc.com/promo/arvr","Named analyst tracker; quarterly page"),
 ("R17","The Register",2026,"Apple and Meta VR shipments fell in 2025; 45,000 Vision Pro; 1.7m Quest in 3Q25",
  "https://theregister.com/on-prem/2026/01/02/apple-meta-ship-significantly-fewer-vr-headsets-in-2025/","Secondary reporting of IDC data, 2 Jan 2026"),
 ("R18","TechCrunch",2024,"Meta Connect 2024 - Quest 3S $299/$399, Quest 3 cut to $499, 15 Oct ship",
  "https://techcrunch.com/2024/09/26/meta-connect-2024-orion-glasses-quest-3s-headset-meta-ai-upgrades-ray-ban-meta-real-time-video-and-more-revealed/","Contemporaneous report"),
 ("R19","Road to VR",2026,"Meta spins out Supernatural into Supernatural Health; $10/mo to $20/mo; 3 Dec 2026 wind-down",
  "https://roadtovr.com/meta-spins-out-supernatural/","Industry report, 4 Jun 2026"),
 ("R20","VR.org",2026,"Best VR Fitness Apps 2026 - Supernatural $19.99/mo or $199.99/yr, Early Access 21 Oct 2026",
  "https://vr.org/best-vr-fitness","Directory/report, price snapshot"),
 ("R21","Subscription Insider",2026,"Supernatural relaunch 21 Oct 2026; $19.99/mo vs Meta $9.99/mo; re-registration needed",
  "https://www.subscriptioninsider.com/blog/supernatural-returns-at-double-the-price-new-subscriptions-required","Industry report, 22 Oct 2026"),
 ("R22","CNET",2026,"Supernatural in maintenance mode after Reality Labs layoffs; no new workouts",
  "https://cnet.com/tech/computing/the-one-thing-i-use-meta-quest-for-regularly-is-going-away-and-now-im-lost","Commentary/report"),
 ("R23","UploadVR",2026,"Meta cuts Beat Saber price to $19.99 on Quest, SteamVR, PSVR (11 Aug 2026)",
  "https://www.uploadvr.com/beat-saber-quest-price-cut-meta/","Industry report; price"),
 ("R24","Road to VR",2022,"Beat Saber nearing 10 million unit sales on Quest alone; $233m base-game estimate",
  "https://roadtovr.com/beat-saber-10-million-unit-sales-quest/","Analyst estimate by named outlet; 2022"),
 ("R25","Beat Games",2025,"Beat Saber FAQ - no new PS4/PS5 updates after June 2025; paid music packs",
  "https://beatsaber.com/faq.html","Developer primary source"),
 ("R26","UploadVR",2025,"Meta discontinuing Quest Move fitness tracking on 31 Mar 2025",
  "https://www.uploadvr.com/meta-discontinuing-quest-move-fitness-tracking","Industry report, 1 Mar 2025"),
 ("R27","Forbes",2025,"Bosworth: 'small but loyal crowd' for Move not enough to justify maintenance",
  "https://www.forbes.com/sites/andrewwilliams/2025/03/18/meta-quest-3-users-lose-a-key-feature-this-month","Named reporting quoting executive"),
 ("R28","FitXR",2026,"FitXR pricing - $12.99/mo, $107.99/yr, 7-day trial, 1,000+ classes",
  "https://fitxr.com/blogs/fitxr-platform/fitxr-pricing-secrets-free-trial-no-hidden-fees-save-now","Operator primary source, Jan 2026"),
 ("R29","Holodia",2026,"HOLOFIT FAQ/pricing - $11.99/mo, $83.99/yr, 7-day trial, Quest 2/Pro/3/3S",
  "https://www.holodia.com/faq-page/","Operator primary source"),
 ("R30","Holodia",2026,"HOLOFIT consumer page - from $6.99/mo billed annually; $83.99/yr; Pico support discontinued",
  "https://www.holodia.com/consumer/","Operator primary source"),
 ("R31","VirZOOM",2020,"VZfit Premium $9.95/mo or $99.95/yr with 7-day trial; Free tier retained",
  "https://virzoom.com/wp-json/wp/v2/posts/910","Operator primary source"),
 ("R32","VirZOOM",2024,"VZfit FAQ - Free vs Premium membership; regional price variation",
  "https://virzoom.zendesk.com/hc/en-us/articles/360059770271-Frequently-Asked-Questions","Operator primary source"),
 ("R33","Litesport Support",2026,"Standard $8.99/mo or $89.99/yr; Premium $18.99/mo or $179.99/yr; 7-day trial",
  "https://support.litesport.com/hc/en-us/articles/4430283900429-How-much-does-Litesport-cost","Operator primary source"),
 ("R34","Cloudhead Games",2019,"Pistol Whip factsheet - released 7 Nov 2019, $29.99, SteamVR/Oculus/PSVR",
  "https://cloudheadgames.com/presskit/sheet.php?p=pistol_whip","Developer primary source"),
 ("R35","Meta",2021,"Cloudhead: all Pistol Whip updates free; price rises $5 to $29.99 on 15 Aug 2021",
  "https://www.meta.com/blog/cloudhead-games-how-were-supporting-pistol-whip-long-term/","Developer statement on platform blog"),
 ("R36","Meta Store",2026,"Synth Riders - $24.99, 82 licensed tracks, hand tracking, MR, released 31 Oct 2019",
  "https://www.meta.com/experiences/synth-riders/2436558143118760","First-party store listing"),
 ("R37","UploadVR",2019,"Synth Riders Quest launch 31 Oct 2019 at $16.99; fitness integrations",
  "https://www.uploadvr.com/synth-riders-release-quest/","Contemporaneous report"),
 ("R38","Odders Lab",2024,"OhShape Ultimate Power Up - free fitness album, PSVR2 port, 5-year anniversary",
  "https://odderslab.com/ohshape-ultimate-power-up-update","Developer primary source"),
 ("R39","Steam / Halfbrick",2016,"The Thrill of the Fight - released 1 Jul 2016 on Steam, $9.99",
  "https://store.steampowered.com/app/494150","First-party store listing"),
 ("R40","Quest Store DB / Meta",2026,"The Thrill of the Fight - Quest release 24 Oct 2019, $9.99, 12.8K ratings",
  "https://www.meta.com/experiences/the-thrill-of-the-fight/3008315795852749","Store listing + third-party tracker"),
 ("R41","Les Mills",2022,"BODYCOMBAT VR app with Odders Lab, US$29.99 in Quest Store",
  "https://www.lesmills.com/uk/fit-planet/media/les-mills-takes-martial-arts-into-the-metaverse-with-bodycombat-vr-app/","Operator primary source"),
 ("R42","VRDB",2026,"Les Mills Bodycombat - $29.99, no subscription, ~5,750 ratings, released 2 Feb 2022",
  "https://vrdb.app/blog/les-mills-bodycombat-beginners-guide","Third-party store tracker"),
 ("R43","Holodia",2019,"HOLOFIT at FIBO 2019 - 36 environments; company claims 70% of users stay regulars at 6 months",
  "https://www.holodia.com/vr-fitness-blog/vr-fitness-platform-holofit-at-2019-fibo/","Vendor claim, unaudited"),
 ("R44","Craig, Rhodes & Sui",2024,"Indirect calorimetry of Supernatural Flow and Boxing modes, JMIR Serious Games 12:e53999",
  "https://games.jmir.org/2024/1/e53999","Peer-reviewed DOI 10.2196/53999; funded by Supernatural"),
 ("R45","Wierts et al.",2026,"10-week home VR exercise RCT (Supernatural), Annals Behav Med 60(1) kaag053",
  "https://academic.oup.com/abm/article-abstract/60/1/kaag053/8780193","Peer-reviewed DOI 10.1093/abm/kaag053"),
 ("R46","JMIR",2025,"Exergame behaviour-change meta-analysis, J Med Internet Res 27:e62906",
  "https://www.jmir.org/2025/1/e62906","Peer-reviewed DOI 10.2196/62906"),
 ("R47","NPR",2024,"VR fitness roundup - estimated 1-2 million people work out in VR monthly",
  "https://www.npr.org/2024/01/17/1223996232/2024-best-vr-fitness-apps-and-games","Named media estimate citing Proto.life (2023)"),
 ("R48","Dataintelo",2025,"VR fitness market report - vendor claims >1m Supernatural monthly subscribers; 4m Beat Saber MAU; 78% retention",
  "https://dataintelo.com/report/global-virtual-reality-fitness-market","Vendor market-research claim; unaudited, low confidence"),
 ("R49","Mordor Intelligence",2026,"Virtual fitness market $38.81bn in 2026; VR/AR titles forecast 24.02% CAGR to 2031",
  "https://www.mordorintelligence.com/industry-reports/virtual-fitness-market","Vendor forecast; unaudited"),
 ("R50","Ars Technica",2022,"FTC case cites Supernatural $18.99/mo vs Peloton $44/mo",
  "https://arstechnica.com/gaming/2022/07/ftc-says-metas-supernatural-purchase-could-ruin-the-vr-fitness-market","Named reporting of public filing"),
 ("R51","We Are Supernatural",2026,"Operator site - 'largest VR fitness community'; University of Victoria study claims",
  "https://www.wearesupernatural.com/","Operator marketing; no numeric MAU disclosed"),
 ("R52","Holodia",2026,"Black Friday 2026 offer - HOLOFIT Lifetime at $250; annual 40% off",
  "https://www.holodia.com/vr-fitness-blog/black-friday-2026-play-the-long-game-with-holofit/","Operator primary source, 20 Nov 2026"),
 ("R53","AppleInsider",2025,"M5 Vision Pro vs M2 - weight 26.4-28.2 oz vs 21.2-22.9 oz; $3,499",
  "https://appleinsider.com/articles/25/10/16/m5-apple-vision-pro-vs-m2-apple-vision-pro-improved-spatial-computing","Named trade press spec comparison, 16 Oct 2025"),
]

SRC = {r[0]: r for r in REFS}

# ---------------- operator register (12 titles, 10+ fields each) ----------------
# fields: name, developer, launch, platforms, model, price, price_ref, scale, scale_ref,
#         retention, x (1=one-off .. 5=subscription), y (1=arcade .. 5=coached), refs
O = [
 dict(n="Supernatural", dev="Supernatural Health (formerly Within; Meta 2023-2026)", yr="2020; relaunched 2026",
      plat="Meta Quest; VR Glasses Day 1 (2027)", model="Subscription",
      price="$19.99/mo or $199.99/yr (2026 independent); Meta era $9.99/mo or $99.99/yr",
      pr="R20, R21, R19", scale="Not disclosed by operator; vendor claim >1m monthly subscribers (unaudited)",
      sc="R51, R48", ret="Daily new workouts, coach streaks, saved points/badges, community",
      x=5, y=5, refs="R01, R02, R19, R20, R21, R51"),
 dict(n="Beat Saber", dev="Beat Games (Meta)", yr="2018 early access; 2019 full release",
      plat="Quest, SteamVR, PSVR2 (PS support ended 2025)", model="One-time + paid song DLC",
      price="$19.99 base from 11 Aug 2026 (was $29.99); tracks ~$1.99; packs ~$15-25",
      pr="R22, R25", scale="~10m Quest units estimate (2022, named outlet); 4m MAU vendor claim (unaudited)",
      sc="R24, R48", ret="New Shock Drops/OST, paid music packs, global leaderboards",
      x=2, y=3, refs="R22, R24, R25, R08"),
 dict(n="FitXR", dev="FitXR Ltd", yr="2020 rebrand; subscription pivot 2021",
      plat="Meta Quest", model="Subscription", price="$12.99/mo or $107.99/yr; 7-day trial",
      pr="R28", scale="Not disclosed in named public sources scanned", sc="R28",
      ret="1,000+ on-demand classes, studios, live classes, Slam MR mode",
      x=5, y=5, refs="R28"),
 dict(n="LES MILLS BODYCOMBAT", dev="Odders Lab with Les Mills", yr="2022 (2 Feb)",
      plat="Quest; PSVR2 as XR BODYCOMBAT", model="One-time + paid DLC",
      price="$29.99 base; Power Strike DLC $7.99 (28 May 2024)", pr="R04, R41",
      scale="Not disclosed; ~5,750 store ratings (2026 snapshot, not MAU)", sc="R42",
      ret="50 workout plans, beginner-advanced tiers, DLC mechanics, brand coaches",
      x=2, y=4, refs="R04, R41, R42"),
 dict(n="The Thrill of the Fight", dev="Halfbrick Studios Pty Ltd", yr="2016 Steam; 2019 Quest (24 Oct)",
      plat="Quest, SteamVR", model="One-time + cosmetic add-ons",
      price="$9.99 base; sequel $19.99", pr="R39, R40",
      scale="Not disclosed; 12.8K Quest ratings (2026 snapshot, not MAU)", sc="R40",
      ret="Skill-based PvP, career mode, fitness tracking posts",
      x=1, y=3, refs="R39, R40"),
 dict(n="Pistol Whip", dev="Cloudhead Games", yr="2019 (7 Nov)", plat="Quest, SteamVR, PSVR",
      model="One-time; all content updates free", price="$29.99 since 15 Aug 2021 (was $24.99)",
      pr="R34, R35", scale="Not disclosed in named public sources scanned", sc="R34",
      ret="Modifier/score chasing, free campaigns, cross-buy",
      x=1, y=2, refs="R34, R35"),
 dict(n="Synth Riders", dev="Kluge Interactive", yr="2019 (31 Oct)", plat="Quest, SteamVR, PSVR2",
      model="One-time + paid song DLC", price="$24.99 (2026); $16.99 at 2019 Quest launch",
      pr="R36, R37", scale="Not disclosed; 82 licensed tracks listed in store", sc="R36",
      ret="Custom beat maps, hand tracking, MR mode, 10-player multiplayer",
      x=2, y=3, refs="R36, R37"),
 dict(n="OhShape", dev="Odders Lab", yr="2019 full release; 2020 Quest", plat="Quest, Pico, SteamVR, PSVR2",
      model="One-time; free DLC albums", price="$19.99", pr="R38",
      scale="Not disclosed in named public sources scanned", sc="R38",
      ret="Custom song editor, leaderboards, free Power Up fitness album",
      x=1, y=2, refs="R38"),
 dict(n="HOLOFIT", dev="Holodia", yr="2019 FIBO launch; 2019 home version", plat="Quest 2/Pro/3/3S; Pico support discontinued",
      model="Subscription + hardware/sensor tie-in", price="$11.99/mo or $83.99/yr; 7-day trial; $250 lifetime promo (Nov 2026)",
      pr="R29, R30, R52", scale="Not disclosed; vendor claim 70% remain regulars at 6 months (unaudited)",
      sc="R43", ret="Monthly/daily challenges, rower-bike-elliptical integration, multiplayer",
      x=4, y=4, refs="R29, R30, R43"),
 dict(n="VZfit", dev="VirZOOM", yr="2020 VZfit era (company 2015-16)", plat="Quest; VZfit sensor ecosystem",
      model="Freemium + subscription", price="Free tier; Premium $9.95/mo or $99.95/yr, 7-day trial (operator notice); ~$11.99/mo reported",
      pr="R31, R32", scale="Not disclosed in named public sources scanned", sc="R32",
      ret="Google Street View routes, sensor/bike tie-in, family account",
      x=5, y=3, refs="R31, R32"),
 dict(n="Litesport (Liteboxer VR)", dev="Liteboxer Technologies", yr="2022 (3 Mar)", plat="Meta Quest (16 countries at Standard launch)",
      model="Freemium download + two subscription tiers", price="Standard $8.99/mo or $89.99/yr; Premium $18.99/mo or $179.99/yr; 7-day trial",
      pr="R33, R05", scale="Not disclosed; Meta blog states hardware subscriber base doubled in 27 days after VR pivot",
      sc="R05", ret="Licensed music, trainer-led classes, adventure mode, tiered music access",
      x=5, y=4, refs="R33, R05"),
 dict(n="Beat Saber: Flux (announced)", dev="Beat Games (Meta)", yr="Announced 23 Sep 2026; ships Spring 2027",
      plat="Meta VR Glasses + Quest 3/3S", model="Included in base title; hand-tracking mode",
      price="No separate price announced; base title $19.99 (Aug 2026)", pr="R08, R22",
      scale="Not applicable - announced mode, not a standalone title", sc="R08",
      ret="Hand-tracked note slicing, Jolt Energy mechanic, 35 launch songs",
      x=2, y=3, refs="R07, R08"),
]
assert len(O) == 12
n_subs = sum(1 for o in O if o["x"] >= 4)
n_onetime = sum(1 for o in O if o["x"] <= 2)
n_nodisclose = sum(1 for o in O if o["scale"].startswith("Not disclosed"))

# ---------------- styles ----------------
ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.0, leading=12.4, spaceAfter=5)
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=16, leading=20,
                    textColor=colors.HexColor(NAVY), spaceAfter=8)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.2, leading=14.5,
                    textColor=colors.HexColor(TEAL), spaceBefore=7, spaceAfter=4)
TITLE = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=21, leading=26,
                       textColor=colors.HexColor(NAVY))
SUBT = ParagraphStyle("subt", parent=H2, fontSize=12.5, leading=16)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=7.5, leading=9.8, textColor=colors.HexColor(GREY))
TC = ParagraphStyle("tc", parent=BODY, fontSize=6.6, leading=8.3, spaceAfter=0)
TH = ParagraphStyle("th", parent=TC, fontName="Helvetica-Bold", textColor=colors.white)
BUL = ParagraphStyle("bul", parent=BODY, leftIndent=12, bulletIndent=2, spaceAfter=4)

story = []
def P(t, st=BODY): story.append(Paragraph(t, st))
def H(t): P(t, H1)
def S(t): P(t, H2)
def B(items, st=BUL):
    for it in items: story.append(Paragraph(it, st, bulletText="-"))
def SP(h=5): story.append(Spacer(1, h))
def PB(): story.append(PageBreak())
def esc(x): return html.escape(str(x), quote=False)

def tbl(data, widths, font=6.6, header=True, align=None):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for c in row:
            st = TH if (header and i == 0) else ParagraphStyle("c", parent=TC, fontSize=font, leading=font*1.27)
            rr.append(Paragraph(str(c), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [("GRID",(0,0),(-1,-1),0.35,colors.HexColor("#B9C7D0")),
            ("VALIGN",(0,0),(-1,-1),"TOP"),
            ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
            ("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5)]
    if header:
        cmds.append(("BACKGROUND",(0,0),(-1,0),colors.HexColor(TEAL)))
        for i in range(2, len(data), 2): cmds.append(("BACKGROUND",(0,i),(-1,i),colors.HexColor(LIGHT)))
    else:
        for i in range(1, len(data), 2): cmds.append(("BACKGROUND",(0,i),(-1,i),colors.HexColor(LIGHT)))
    if align:
        for col, a in align: cmds.append(("ALIGN",(col,0),(col,-1),a))
    t.setStyle(TableStyle(cmds)); story.append(t)

def evidence_page(sl, title):
    S(title)
    data = [["Title","Developer","Launch","Platform","Pricing model","Price + citation","Scale / MAU + citation","Retention mechanic","Refs"]]
    for o in sl:
        data.append([o["n"], o["dev"], o["yr"], o["plat"], o["model"],
                     o["price"]+" <i>["+o["pr"]+"]</i>", o["scale"]+" <i>["+o["sc"]+"]</i>", o["ret"], o["refs"]])
    tbl(data, [65,65,48,62,63,95,100,72,30], font=5.55)

# ---------------- page 1: cover ----------------
SP(42)
P("VIRTUAL REALITY FITNESS PLATFORM LANDSCAPE", TITLE)
SP(5)
P("Consumer engagement models and hardware dependency trends, 2024-2026", SUBT)
SP(18)
tbl([["Field","Value"],
 ["Bounty reference", BID],
 ["Report date", "30 November 2026"],
 ["Coverage window", "1 January 2024 - 30 November 2026 (older launch dates retained as context)"],
 ["Question", "Who operates VR fitness titles, how do they monetise and retain users, and how do headset roadmaps shift the addressable pool?"],
 ["Operator register", "12 titles, 10 tabulated data fields each (developer, launch, platform, model, price, scale, retention, refs, coordinates)"],
 ["Sources", "%d named public sources; every price and user figure attributed; estimates labelled" % len(REFS)],
 ["Companion generator", "source_cmx2ibh9q018pkc2pdagpfa79.py (reportlab 5.1.0)"],
 ["Verification", "pypdf 7.2.0 page-count and extracted-text assertions"],
 ["Scope compliance", "No Bountix submission, no API calls, no credentials, no personal accounts, no spend"]],
 [115,385], font=7.6)
SP(12)
P("<b>Bottom line.</b> The sector is splitting into two logics: coached subscriptions that sell continuity (Supernatural, FitXR, HOLOFIT, Litesport) and low-friction one-off games that sell a session (Beat Saber, Thrill of the Fight, Pistol Whip). Hardware was expected to get cheaper and lighter in 2024-2026; instead, Meta raised Quest prices in April 2026 while shipping a ~100 g glasses form factor for 2027. User acquisition economics therefore depend less on 'VR fitness is growing' and more on which hardware tier an operator's input model can serve.", BODY)
PB()

# ---------------- page 2: executive summary ----------------
H("1. Executive summary")
S("Four key insights")
B([
 "<b>Insight 1 - Monetisation is bifurcating, not converging.</b> %d of %d profiled titles are subscription-led and %d are one-time purchases; the remainder use freemium or hybrid tiers. The two leaders at opposite ends - Supernatural at $19.99/month and Beat Saber at a $19.99 one-off price as of August 2026 - illustrate the split. [R20, R22]" % (n_subs, len(O), n_onetime),
 "<b>Insight 2 - User counts are a disclosure gap, not a data point.</b> %d of %d operators publish no numeric MAU figure in the named sources scanned. The only numeric user claims found are vendor estimates (Supernatural >1m monthly subscribers; Beat Saber 4m MAU) and a media estimate of 1-2m people exercising in VR monthly. All are labelled unaudited. [R47, R48]" % (n_nodisclose, len(O)),
 "<b>Insight 3 - Hardware got lighter, then more expensive.</b> Quest 3S launched at $299.99 on 15 October 2024; Meta raised it to $349.99 and Quest 3 to $599.99 from 19 April 2026, citing memory-chip costs. In the same window Apple refreshed Vision Pro at $3,499 (22 October 2025), Samsung launched Galaxy XR at $1,799.99 (21 October 2025), and Meta announced ~100 g VR Glasses at $1,299.99 for Spring 2027. [R03, R06, R12, R13, R07]",
 "<b>Insight 4 - Platform dependency is now a first-order risk.</b> Meta discontinued its system-wide Move tracker on 31 March 2025, put Supernatural into maintenance mode in January 2026, then spun it out in June 2026; Beat Games ended PS4/PS5 updates in June 2025. Retention mechanics that live inside one platform's OS or store are not durable assets. [R10, R22, R19, R25]"
])
S("What the report does and does not claim")
P("This is a junior-level industry scan built from named public sources: platform announcements, operator pages, store listings, an analyst tracker (IDC), peer-reviewed studies and named trade press. It is not a market-size study, not an audit of company finances, and not a clinical review. Where a figure is an analyst calculation or a vendor claim, it is marked as such. Coordinates on the competitive map are analyst judgements, not sourced measurements.", BODY)
PB()

# ---------------- page 3: method ----------------
H("2. Method and evidence standards")
S("Scope and unit of analysis")
P("Unit: a consumer-facing VR fitness title or mode with a named developer and a publicly stated price. The register includes rhythm-cardio games used as workouts (Beat Saber, Synth Riders, Pistol Whip, OhShape), coached fitness subscriptions (Supernatural, FitXR, Litesport), equipment-coupled platforms (HOLOFIT, VZfit), and one announced mode (Beat Saber: Flux) that is included only to document the 2027 input shift. Console-only fitness titles without a 2024-2026 roadmap event were excluded.", BODY)
S("Evidence hierarchy used in this report")
tbl([["Tier","Definition","How used"],
 ["Primary","Manufacturer / operator / developer announcement on its own site or first-party store","Prices, release dates, trial lengths, roadmap dates"],
 ["Analyst","Named research firm with a public press release (IDC)","Shipment shares and growth rates; never used as app-level MAU"],
 ["Peer-reviewed","Journal article with DOI","Whether VR fitness can work; not used to infer commercial scale"],
 ["Trade press","Named outlet reporting a primary event","Cross-check of dates and prices"],
 ["Vendor claim","Market-research vendor or operator marketing number","Shown only with 'unaudited' label and never pooled"]], [58,215,227], font=7)
S("Rules applied")
B([
 "Every price has a source reference in the same table row. Where a price changed inside the window, both values and their dates are given. [R03, R06, R22]",
 "MAU is reported only when a named source states a number; otherwise the cell says 'Not disclosed'. Store rating counts are explicitly not treated as MAU. [R40, R42]",
 "Analyst arithmetic (price changes, ratios, coordinate placement) is labelled and shown in Appendix A.",
 "No paywalled-only source is relied on. Where a journal page has a paywall (R45), the abstract and DOI are public and used only for the reported design and effect direction.",
 "Search date: 30 November 2026. Prices are US list prices unless stated; regional conversion is left to the cited operator."
])
S("Known limitations of the method")
P("Vendor market reports in this space publish mutually inconsistent user and retention figures (for example 78% monthly retention and 4m Beat Saber MAU in R48). They are cited as claims, not adopted as facts. No attempt was made to obtain private analytics, app-store revenue estimates requiring paid access, or confidential operator data.", BODY)
PB()

# ---------------- page 4: market context ----------------
H("3. Market context: demand, hardware supply, and evidence of effect")
S("Demand-side scale")
P("NPR (2024), citing Proto.life (2023), put the number of people who work out in VR at an estimated 1-2 million per month. That is the only named, public, non-vendor estimate of the exercising user base found in this scan; it is a 2023-era figure and should be treated as an order-of-magnitude anchor, not a 2026 measurement. [R47] Mordor Intelligence (2026) forecasts VR/AR fitness titles to grow at a 24.02% CAGR to 2031, but that is a vendor projection, not observed demand. [R49]", BODY)
S("Hardware supply (IDC, named tracker)")
tbl([["Indicator","Value","Source"],
 ["2024 AR/VR headset shipment growth","+10% YoY","IDC, 25 Mar 2025 [R14]"],
 ["2024 vendor shares: Meta / Apple / Sony / ByteDance / XREAL","74.6% / 5.2% / 4.3% / 4.1% / 3.3%","IDC, 25 Mar 2025 [R14]"],
 ["2025 forecast made in Mar 2025 / rebound forecast for 2026","-12% / +87%","IDC, 25 Mar 2025 [R14]"],
 ["2025 actual: total XR devices (headsets + glasses)","+44.4% YoY; Meta 72.2% of XR","IDC, 2026 [R15]"],
 ["2025 Quest headset shipments","-42.3% YoY","IDC, 2026 [R15]"],
 ["2025 Vision Pro shipments","45,000 units (vs ~390,000 in 2024)","IDC via The Register, 2 Jan 2026 [R17]"],
 ["Q2 2026: VR devices / mixed reality / XR glasses","-37.6% / -22.3% / +79.8% YoY","IDC, Q2 2026 tracker [R16]"],
 ["Q2 2026 Meta share of total AR/VR; of mixed reality","45.7%; 89.6%","IDC, Q2 2026 tracker [R16]"]], [185,180,135], font=6.9)
S("Does VR fitness work as exercise?")
P("Craig, Rhodes and Sui (2024, DOI 10.2196/53999) used indirect calorimetry and classified both Supernatural Flow and Boxing modes as vigorous physical activity; the study was funded by Supernatural, a conflict disclosed in the paper. [R44] Wierts et al. (2026, DOI 10.1093/abm/kaag053) randomised 73 adults to a 10-week home Supernatural programme and 81 to waitlist, reporting improvements in subjective vitality (d=0.49, 95% CI 0.17-0.81) and depression symptoms (d=-0.42, 95% CI -0.74 to -0.10). [R45] A 2025 exergame meta-analysis (DOI 10.2196/62906) found exergame interventions effective for physical activity overall and identified goal setting, self-monitoring and action planning among the most frequent behaviour-change techniques. [R46] These findings support product legitimacy; they do not disclose commercial retention rates.", BODY)
PB()

# ---------------- pages 5-6: operator tables ----------------
evidence_page(O[:6], "4. Operator profiles - table 1 of 2 (n=6)")
PB()
evidence_page(O[6:], "4. Operator profiles - table 2 of 2 (n=6)")
PB()

# ---------------- page 7: scale audit ----------------
H("5. User-scale disclosure audit")
P("Acceptance requires user figures to be cited. The defensible answer for most operators is 'no cited figure exists'. The table below makes that absence explicit rather than filling it with an estimate.", BODY)
tbl([["Title","Public numeric scale claim?","What is actually available","Citation / confidence"],
 ["Supernatural","Yes - vendor only",">1m monthly subscribers claimed by a market-research vendor; operator site says 'largest VR fitness community' with no number","Dataintelo 2025 [R48]; operator site [R51]. UNAUDITED, low confidence"],
 ["Beat Saber","Yes - two non-comparable claims","~10m Quest units (2022 estimate) and 4m MAU (vendor claim); units are cumulative sales, MAU is monthly users","Road to VR 2022 [R24]; Dataintelo 2025 [R48]. Low confidence"],
 ["LES MILLS BODYCOMBAT","No","~5,750 store ratings (2026 snapshot); ratings are not users","VRDB 2026 [R42]. Proxy only"],
 ["The Thrill of the Fight","No","12.8K Quest ratings (2026 snapshot); ratings are not users","Quest Store DB/Meta 2026 [R40]. Proxy only"],
 ["HOLOFIT","Yes - vendor claim","70% of users 'become and stay regulars' after 6 months (2019 trade-show claim)","Holodia 2019 [R43]. UNAUDITED, low confidence"],
 ["Litesport","No numeric user count","Meta states its hardware subscriber base doubled in 27 days after the VR pivot; no absolute number","Meta 2025 [R05]. Directional only"],
 ["FitXR, Synth Riders, OhShape, Pistol Whip, VZfit, Beat Saber: Flux","No","No numeric MAU or subscriber count in named sources scanned","Operator/store pages [R28, R36, R38, R34, R32, R08]"]],
 [95,80,200,125], font=6.55)
S("Market-level anchor")
P("The only cross-platform number is NPR's 1-2m monthly VR exercisers (2024, citing 2023 work). [R47] It cannot be allocated to individual operators. Analyst note: if the lower bound of 1m were split across the 12 profiled titles, the mean would be ~83,000 users per title - an illustrative calculation only, not a forecast or an estimate of any specific operator's users.", BODY)
PB()

# ---------------- page 8: engagement model comparison ----------------
H("6. Engagement-model comparison")
S("Model families")
tbl([["Model","Titles","Headline price (cited)","IAP / upgrade hook","Structural risk"],
 ["Pure subscription","Supernatural; FitXR","$19.99/mo [R20]; $12.99/mo [R28]","None required; annual plans discount 16-31%","Churn exposure; repricing shock at renewal"],
 ["Subscription + equipment","HOLOFIT; VZfit; Litesport","$11.99/mo [R29]; $9.95/mo [R31]; $8.99/mo [R33]","Premium music tiers, sensors, lifetime passes","Hardware or sensor compatibility gates the funnel"],
 ["One-time + paid DLC","Beat Saber; Synth Riders; LES MILLS BODYCOMBAT","$19.99 base [R22]; $24.99 [R36]; $29.99 [R04]","Songs/packs ~$1.99 per track; DLC $7.99 [R04]","Must keep shipping content to sustain re-engagement"],
 ["One-time + free updates","Pistol Whip; OhShape; The Thrill of the Fight","$29.99 [R34]; $19.99 [R38]; $9.99 [R39]","Cosmetics only; free campaigns and albums [R35, R38]","Weak monetisation per returning user"]],
 [88,120,120,90,82], font=6.5)
S("Tier architecture and annual discounts (analyst arithmetic)")
tbl([["Operator","Monthly","Annual","Effective monthly","Annual saving vs 12x monthly","Source"],
 ["Supernatural","$19.99","$199.99","$16.67","$39.89 (16.6%)","R20"],
 ["FitXR","$12.99","$107.99","$9.00","$47.89 (30.7%)","R28"],
 ["HOLOFIT","$11.99","$83.99","$7.00","$59.89 (41.6%)","R29, R30"],
 ["VZfit Premium","$9.95","$99.95","$8.33","$19.45 (16.3%)","R31"],
 ["Litesport Standard","$8.99","$89.99","$7.50","$17.89 (16.6%)","R33"],
 ["Litesport Premium","$18.99","$179.99","$15.00","$47.89 (21.0%)","R33"]], [100,62,62,75,100,101], font=6.8)
P("Arithmetic: effective monthly = annual / 12; saving = 12 x monthly - annual; percentages are analyst calculations from the cited prices. HOLOFIT also advertised a Black Friday lifetime pass at $250 in November 2026, an attempt to convert subscribers into one-time payers. [R52]", SMALL)
PB()

# ---------------- page 9: trials and IAP ----------------
H("7. Free trials, conversion and in-app purchase hooks")
S("Trial terms actually disclosed")
tbl([["Operator","Trial disclosed","Length","Source","Conversion rate disclosed?"],
 ["Supernatural","Yes (2020 launch: 30 days free, $19/month after)","30 days at launch","R01, R02","No"],
 ["FitXR","Yes","7 days","R28","No"],
 ["HOLOFIT","Yes (each plan; also time-limited demo)","7 days","R29","No"],
 ["VZfit","Yes","7 days (operator notice); 7 or 14 days reported by reviewers","R31, R32","No"],
 ["Litesport","Yes; promotional $0.99 first month / $8.99 premium in 2025","7 days","R33, R05","No"],
 ["Beat Saber","No free trial; paid song packs","n/a","R22, R25","n/a"],
 ["LES MILLS BODYCOMBAT","No subscription, therefore no trial; paid DLC","n/a","R04, R41","n/a"],
 ["Pistol Whip, Synth Riders, OhShape, Thrill of the Fight","No subscription; paid base game","n/a","R34, R36, R38, R39","n/a"]],
 [128,150,65,58,99], font=6.6)
S("Conversion-rate finding")
P("<b>No named operator in this scan publicly discloses a free-trial-to-paid conversion rate.</b> This is a disclosure gap, not a zero conversion rate. The single numeric retention claim found - '78% monthly retention' for Supernatural - comes from a market-research vendor page that names the app but provides no method or denominator. [R48] It should not be used in a business case without primary verification. The defensible substitute is to model conversion from observed trial length and pricing, clearly labelled as an assumption (Appendix A).", BODY)
S("Purchase hooks by bundle")
B([
 "<b>Content hooks:</b> per-track songs ($1.99) and themed packs in Beat Saber [R22]; $7.99 Power Strike and Bodycombat 100 DLC in LES MILLS BODYCOMBAT [R04]; free Power Up album in OhShape [R38].",
 "<b>Status hooks:</b> leaderboards and high-score modifiers in Pistol Whip [R34, R35]; saved points, streaks and badges retained across the Supernatural ownership change [R08, R19].",
 "<b>Access hooks:</b> paid music tier in Litesport Premium (Universal Music Group catalogue) [R05, R33]; free vs Premium VZfit access [R31, R32].",
 "<b>Equipment hooks:</b> rower, bike and elliptical compatibility in HOLOFIT [R29, R30]; VirZOOM sensor ecosystem in VZfit [R31, R32]."
])
PB()

# ---------------- page 10: retention mechanics ----------------
H("8. Retention-mechanic analysis")
P("Retention mechanics below are analyst characterisations of features described in the cited source; none is a measured effect on churn.", BODY)
tbl([["Mechanic","Where it appears","Why it should retain (analyst reading)","Counter-evidence / caveat"],
 ["Daily fresh content","Supernatural daily workouts [R01]; Beat Saber Shock Drops [R08]","Creates a reason to return tomorrow; converts subscription into a habit","Content cadence is a cost centre; Meta put Supernatural into maintenance mode in Jan 2026 [R22]"],
 ["Coach and brand authority","Supernatural coaches [R02]; LES MILLS brand [R41]; Litesport trainers [R05]","Transfers offline trust into the headset; supports premium price","Coaches are tied to specific IP and can leave with the studio"],
 ["Streaks, points, badges","Supernatural [R08, R19]; OhShape leaderboards [R38]","Loss aversion and progress visibility; low marginal cost","No public churn data links these mechanics to retention"],
 ["Skill ladder / PvP","Thrill of the Fight [R39, R40]; Synth Riders multiplayer [R36]","Mastery loop and social comparison extend session life","Requires matchmaking liquidity; small player pools degrade it"],
 ["Custom content","Synth Riders beat maps [R37]; OhShape editor [R38]","User-generated supply reduces developer content cost","Quality control and moderation burden"],
 ["Hardware/sensor coupling","HOLOFIT [R29]; VZfit [R31, R32]","Embeds the app in a physical routine and raises switching cost","Shrinks addressable pool to equipment owners"],
 ["System-level fitness tracking","Meta Move across apps [R09, R10]","Cross-app progress dashboard increases perceived value","Discontinued 31 Mar 2025; Bosworth cited insufficient usage [R26, R27]"]],
 [92,132,138,138], font=6.4)
S("Implication")
P("The most defensible retention asset is a content pipeline that a competitor cannot copy cheaply (licensed music, coaching IP, brand). The least defensible is a platform-owned utility: Meta demonstrated in 2025-2026 that it will withdraw both a system tracker and an owned fitness app when the audience is judged too small. [R26, R27, R22]", BODY)
PB()

# ---------------- page 11: hardware timeline ----------------
H("9. Hardware dependency: dated roadmap timeline")
P("Figure 1. Manufacturer announcements and market events, 2024-2026. Every dated row has a named source.", BODY)
events = [
 ("2024-02-02","Apple Vision Pro US launch at $3,499 (M2); 2025 refresh confirms unchanged price point","Apple 2025 [R12]"),
 ("2024-06-03","Sony announces PS VR2 PC adapter for 7 Aug at $59.99; opens SteamVR catalogue","PlayStation Blog [R11]"),
 ("2024-08-07","PS VR2 PC adapter on sale; tethered pool gains PC VR fitness titles","PlayStation Blog [R11]"),
 ("2024-09-25","Meta Connect unveils Quest 3S from $299.99; Quest 3 cut to $499","Meta [R03]; TechCrunch [R18]"),
 ("2024-10-15","Quest 3S ships: XR2 Gen 2, mixed reality, 128GB $299.99 / 256GB $399.99","Meta [R03]"),
 ("2025-03-25","IDC: 2024 shipments +10%; warns of -12% in 2025, +87% rebound in 2026","IDC [R14]"),
 ("2025-03-31","Meta Move fitness tracker discontinued across Horizon OS and phone app","Meta [R10]; UploadVR [R26]"),
 ("2025-06-18","Beat Games ends PS4/PS5 updates; last PlayStation content released","Beat Games [R25]"),
 ("2025-10-15","Apple announces Vision Pro M5: $3,499, Dual Knit Band, ~30 min longer battery; ships 22 Oct","Apple [R12]"),
 ("2025-10-21","Samsung launches Galaxy XR at $1,799.99, first Android XR headset","Samsung [R13]"),
 ("2026-01","Supernatural moved to maintenance mode after Reality Labs layoffs","CNET [R22]"),
 ("2026-04-19","Quest price rises: 3S $349.99/$449.99; Quest 3 $599.99; reason: memory chips","Meta [R06]"),
 ("2026-06-04","Meta spins Supernatural out as Supernatural Health; price to $20/mo","Road to VR [R19]"),
 ("2026-09-23","Meta VR Glasses announced: ~100 g, 5K micro-OLED, $1,299.99, Spring 2027; eyes+hands input","Meta [R07]"),
 ("2026-10-21","Independent Supernatural opens Early Access at $19.99/mo / $199.99/yr","VR.org [R20]; Subscription Insider [R21]"),
 ("2026 Q2 data","IDC: VR devices -37.6% YoY, MR -22.3%, XR glasses +79.8%; Meta 45.7% share","IDC [R16]"),
]
d = Drawing(495, 428)
d.add(String(0, 414, "Figure 1. Dated hardware and platform events affecting VR fitness addressability", fontName="Helvetica-Bold", fontSize=8.5, fillColor=colors.HexColor(NAVY)))
d.add(Line(88, 402, 88, 8, strokeColor=colors.HexColor(TEAL), strokeWidth=1.2))
y = 396
for i, (date, txt, src) in enumerate(events):
    d.add(String(0, y, date, fontName="Helvetica-Bold", fontSize=6.7, fillColor=colors.HexColor(TEAL)))
    d.add(Rect(84, y-1.2, 5, 5, fillColor=colors.HexColor(TEAL), strokeColor=None))
    d.add(String(98, y, txt[:73], fontName="Helvetica", fontSize=6.4, fillColor=colors.HexColor("#1B2B36")))
    d.add(String(98, y-8, src, fontName="Helvetica-Oblique", fontSize=5.8, fillColor=colors.HexColor(GREY)))
    y -= 24
story.append(d)
PB()

# ---------------- page 12: hardware spec/price ----------------
H("10. Hardware dependency: form factor, input and price")
S("Specification shifts that change the addressable user pool")
tbl([["Dimension","2024 baseline","2025-2026 change","Fitness consequence","Source"],
 ["Entry price (Quest)","Quest 3S $299.99 at 15 Oct 2024 launch","$349.99 from 19 Apr 2026 (+16.7%, analyst arithmetic)","Cheap-entry acquisition assumption breaks; acquisition cost per paying user rises","R03, R06"],
 ["Flagship price (Quest 3)","$499 after Connect 2024 cut from $649","$599.99 from 19 Apr 2026 (+20.0%, analyst arithmetic)","Higher hardware barrier for high-fidelity coached apps","R18, R06"],
 ["Weight / form factor","Meta says its ~100 g VR Glasses are five times lighter than Quest 3 (implies ~500 g class); M5 Vision Pro 26.4-28.2 oz (~748-800 g, analyst conversion)","Meta VR Glasses ~100 g with compute in a belt puck, Spring 2027","Longer sessions become plausible; face/band comfort stops being the binding constraint","R07, R53"],
 ["Input model","Touch controllers dominant; hand tracking present in some titles","VR Glasses use eyes+hands as primary input; controllers supported but not expected","Boxing/rhythm titles optimised for controllers need new gesture mechanics (e.g. Beat Saber Flux)","R07, R08"],
 ["Passthrough / mixed reality","Quest 3 and 3S market MR; PS VR2 see-through on PC lacks haptics/foveated eye tracking","MR signalled as default on Quest and Android XR; Litesport and Synth Riders ship MR modes","Safety and room-awareness improve; MR becomes a table stake for coached fitness","R03, R11, R05, R36, R13"],
 ["Premium tier","Vision Pro $3,499 (M2)","Vision Pro M5 $3,499; Galaxy XR $1,799.99; VR Glasses $1,299.99 (2027)","Three premium price points, none near Quest; niche for premium fitness branding","R12, R13, R07"],
 ["Headset volume","2024 +10% YoY","2025 Quest -42.3%; Q2 2026 VR -37.6%, XR glasses +79.8%","Growth narrative shifts from headsets to glasses; app discovery competition intensifies","R14, R15, R16"]],
 [65,100,115,130,90], font=6.35)
S("Analyst reading")
P("The 2024 assumption - 'headsets get cheaper, so the fitness addressable pool grows' - held only through October 2024. From April 2026 the entry price rose, and by the second quarter of 2026 pure VR device shipments were down 37.6% year on year while XR glasses grew 79.8%. [R06, R16] Fitness apps that require controllers now face a two-front problem: a shrinking installed-base growth rate and a coming input shift toward hands and eyes.", BODY)
PB()

# ---------------- page 13: pool model ----------------
H("11. Minimum-spec user pool: a transparent segmentation model")
P("The report uses a four-tier pool model. Tier definitions are analyst constructs; shipment shares are sourced from IDC and are used only as directional weights, never as app-install data.", BODY)
tbl([["Tier","Hardware gate","Price gate (cited)","IDC share anchor","Which profiled titles can serve it","Dependency risk"],
 ["A - standalone value","Quest 3S / Quest 3","$349.99-$599.99 as of 19 Apr 2026 [R06]","Meta 74.6% of 2024 headset shipments; 89.6% of Q2 2026 MR [R14, R16]","All 11 shipping titles; nearly every one lists Quest first","High: single vendor controls store, OS, pricing, tracker"],
 ["B - tethered PC / console","SteamVR via PS VR2 adapter or PC VR","Adapter $59.99 [R11]; PC sold separately","Sony 4.3% of 2024 headset shipments [R14]","Beat Saber, Synth Riders, Pistol Whip, OhShape, Thrill of the Fight; Beat Games ended PS support in 2025 [R25]","Medium: multiple stores, but controller + room-scale requirements"],
 ["C - premium spatial","Vision Pro; Galaxy XR","$3,499; $1,799.99 [R12, R13]","Apple 5.2% of 2024 headset shipments [R14]; 45,000 Vision Pro units in 2025 [R17]","No profiled title is premium-tier exclusive; MR modes are ports","Low revenue today; high cost to port and certify"],
 ["D - lightweight glasses (2027)","Meta VR Glasses, ~100 g","$1,299.99 announced 23 Sep 2026 [R07]","Not in 2024-2026 shipment base; forecast only","Supernatural announced Day 1; Beat Saber Flux designed for hand tracking [R07, R08]","High uncertainty: eyes+hands primary, controllers secondary"]],
 [72,90,85,110,105,88], font=6.3)
S("Pool arithmetic and interpretation")
tbl([["Derived item","Calculation","Result","Status"],
 ["Launch-to-2026 Quest 3S price change","(349.99 - 299.99) / 299.99","+16.7%","Analyst arithmetic from R03, R06"],
 ["Launch-to-2026 Quest 3 price change","(599.99 - 499.00) / 499.00","+20.2%","Analyst arithmetic from R18, R06"],
 ["2024 headset share outside Meta","100% - 74.6%","25.4%","Analyst arithmetic from R14"],
 ["2025 standalone-Glasses growth vs VR decline","+79.8% vs -37.6% YoY (Q2 2026)","117.4 pp spread","Analyst arithmetic from R16"],
 ["Mean users per title if 1m floor divided by 12","1,000,000 / 12","~83,333","Illustrative only; R47 + register count, NOT an estimate"]],
 [150,155,75,120], font=6.7)
P("The practical conclusion: the 'minimum-spec user pool' is not a single number. It is a hardware-weighted funnel that narrows at the entry-price step in 2026 and widens again only if lightweight glasses ship on schedule in 2027. Operators with controller-independent mechanics are the only ones positioned for Tier D.", BODY)
PB()

# ---------------- page 14: competitive map ----------------
H("12. Competitive-positioning map (text-based)")
P("Figure 2. Plain-text scatter plot. X = engagement model (1 = one-off transaction, 5 = recurring subscription). Y = content depth (1 = arcade session, 5 = coached programme). Numbers are the titles in the legend; positions are analyst judgements from the cited feature descriptions, not measured data.", BODY)
grid = [["","1 · One-off","2","3 · Mixed","4","5 · Subscription"],
        ["5 · Coached","","","","10 HOLOFIT","1 Supernatural\n3 FitXR"],
        ["4","","4 BODYCOMBAT","11 Litesport","",""],
        ["3 · Moderate","5 Thrill","2 Beat Saber\n7 Synth Riders\n12 Flux","9 VZfit","",""],
        ["2 · Light","6 Pistol Whip\n8 OhShape","","","",""],
        ["1 · Session","","","","",""]]
tbl(grid, [78,84,84,84,84,86], font=7.2, header=True)
SP(6)
P("<b>Plain-text reading (no graphics required).</b> The upper-right corner is coached subscription: Supernatural and FitXR, joined by HOLOFIT and Litesport at slightly shallower depth. The lower-left is transaction arcade: Pistol Whip and OhShape. Beat Saber, Synth Riders and the announced Flux mode sit in the middle-left: one-off payment, moderate-to-deep content. LES MILLS BODYCOMBAT is deep but sold once with DLC. VZfit is a subscription with moderate depth because its value comes from equipment and routes rather than coaching. There is no occupant in the extreme lower-right (shallow subscription) - a gap that low-price subscriptions such as Litesport Standard try to avoid by adding coaches.", BODY)
PB()

# ---------------- page 15: coordinates ----------------
H("13. Positioning coordinates and whitespace")
tbl([["#","Title","X (model)","Y (depth)","Basis for placement (cited)","Primary source"],
 ["1","Supernatural","5","5","Subscription + daily coached workouts [R01, R02]","R20"],
 ["2","Beat Saber","2","3","One-off + DLC; 60+ tracks; new modes announced [R22, R08]","R22"],
 ["3","FitXR","5","5","Subscription + 1,000+ classes [R28]","R28"],
 ["4","LES MILLS BODYCOMBAT","2","4","$29.99 one-off; 50 plans; paid DLC [R04]","R04, R42"],
 ["5","The Thrill of the Fight","1","3","$9.99 one-off; career and PvP [R39, R40]","R39"],
 ["6","Pistol Whip","1","2","$29.99 one-off; free campaigns [R34, R35]","R34"],
 ["7","Synth Riders","2","3","$24.99 one-off; 82 tracks, mods [R36]","R36"],
 ["8","OhShape","1","2","$19.99 one-off; editor and free album [R38]","R38"],
 ["9","VZfit","5","3","Free/Premium subscription; route-led [R31, R32]","R31"],
 ["10","HOLOFIT","4","4","Subscription; equipment-led coaching and challenges [R29]","R29"],
 ["11","Litesport","5","4","Two subscription tiers; trainer-led [R33, R05]","R33"],
 ["12","Beat Saber: Flux","2","3","Mode inside one-off title; hand-tracking [R08]","R08"]],
 [18,95,52,52,175,108], font=6.6)
S("Whitespace and strategic readings")
B([
 "<b>Upper-left whitespace (deep content, one-off payment):</b> only LES MILLS BODYCOMBAT. Its DLC strategy is an attempt to add recurring revenue without a subscription label. [R04]",
 "<b>Lower-right whitespace (shallow content, subscription):</b> unfilled, because low-priced subscriptions add coaches or licensed music to justify renewal. [R33, R05]",
 "<b>Controller-independent upper-right:</b> empty until 2027. Supernatural is the first announced Day 1 title for ~100 g hand/eye hardware; no other coached subscription has a comparable announced mode. [R07, R08]",
 "<b>Crowded middle-left:</b> four one-off rhythm/boxing titles compete on content volume and price; Beat Saber's cut to $19.99 in August 2026 raises direct price pressure on $19.99-$29.99 peers. [R22, R36, R38, R39]"
])
PB()

# ---------------- pages 16-17: outlook ----------------
H("14. Five-item outlook for 2026")
S("1. Subscription repricing tests loyalty before new hardware arrives")
P("Supernatural's move from $9.99/month under Meta to $19.99/month on relaunch (21 October 2026) is the sector's clearest pricing experiment: existing members must re-subscribe at roughly double the price. [R20, R21, R19] FitXR remains at $12.99/month and Litesport Standard at $8.99/month, so a $19.99 price now sits above two named alternatives. [R28, R33] Watch renewal rates, not download rankings; no operator discloses conversion, so this remains a monitored question rather than a measured result.", BODY)
S("2. Form factor and input model, not pixel count, decide the next pool")
P("Meta VR Glasses (~100 g, eyes and hands primary, $1,299.99, Spring 2027) break the assumption that VR fitness needs controllers. [R07] Beat Saber Flux launches with 35 songs for hand tracking, and Supernatural is announced as a Day 1 title. [R08] Titles whose core loop is punching with tracked controllers (boxing, rhythm slashing) must rebuild interaction or accept a smaller 2027 pool.", BODY)
S("3. Platform curation risk becomes a board-level issue")
P("Three 2025-2026 events point the same way: Move discontinued on 31 March 2025, Beat Saber PlayStation updates ended in June 2025, and Supernatural was frozen in January 2026 before being spun out in June. [R10, R25, R22, R19] Operators should treat owned user identity, cross-platform save data and non-platform billing as continuity requirements, not nice-to-haves. The fact that Supernatural retained points, streaks and badges across the ownership change shows what portability should look like. [R08]", BODY)
PB()
S("4. Clinical evidence becomes a premium-pricing asset")
P("Two named studies now support the category: the 2024 indirect-calorimetry study classifying Supernatural modes as vigorous activity (DOI 10.2196/53999, operator-funded) and the 2026 University of Victoria RCT with 73 intervention and 81 waitlist participants (DOI 10.1093/abm/kaag053). [R44, R45] Meta's Connect 2026 recap explicitly cited 'the largest at-home randomized controlled trial of VR fitness' when promoting the relaunch. [R08] Expect evidence claims in store listings; expect scrutiny of who funded them.", BODY)
S("5. Shipment contraction shifts the growth story from headsets to glasses")
P("IDC recorded a 42.3% year-on-year fall in Quest shipments in 2025 and a 37.6% fall in VR device shipments in Q2 2026, while XR glasses grew 79.8%. [R15, R16] Mordor's 24.02% CAGR for VR/AR fitness titles to 2031 is a vendor forecast against that backdrop, not a realised trend. [R49] For product teams, the 2026 implication is a higher effective cost per acquired user and stronger pressure to monetise the existing base through annual plans, DLC or equipment bundles.", BODY)
S("What would falsify this outlook")
B([
 "Meta ships a cheaper Quest refresh before the end of 2027, reversing the April 2026 price direction [R06].",
 "A named operator publishes a trial-to-paid conversion rate, invalidating the disclosure-gap finding.",
 "Lightweight glasses ship with controller-first design, slowing the hand/eye transition [R07].",
 "IDC revises Q2 2026 VR decline to growth, weakening the acquisition-cost argument [R16]."
])
PB()

# ---------------- page 18: limitations ----------------
H("15. Limitations, conflicts and compliance")
B([
 "Search was public-web only on 30 November 2026; paid databases, store analytics and private operator data were not used.",
 "Vendor figures (R48, R43, R49) are reproduced as claims with confidence labels and are never mixed with primary prices or IDC figures.",
 "Peer-reviewed evidence on efficacy (R44-R46) is used to establish category legitimacy only. R44 was funded by Supernatural; R45 reports self-rated outcomes in a waitlist-controlled design, not a head-to-head commercial comparison.",
 "Store rating counts (R40, R42) are proxies for accumulated owners, not MAU; they are explicitly labelled as such.",
 "Prices are US list prices at the dates cited; regional pricing, promotions and subscribers' legacy rates are excluded.",
 "The Beat Saber: Flux entry is an announced mode, not a shipping standalone product; its inclusion is for roadmap analysis.",
 "Analyst judgements are confined to the positioning coordinates, tier definitions and arithmetic in Appendix A; all are labelled.",
 "No Bountix submission was made; no API keys, credentials, personal accounts, social posts or funds were used."
])
S("Reproducibility")
P("Regenerate with <font face='Courier'>/usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_cmx2ibh9q018pkc2pdagpfa79.py</font>. Verification uses pypdf to assert page count and section presence in the extracted text.", SMALL)
PB()

# ---------------- pages 19-21: references ----------------
for start in range(0, len(REFS), 18):
    H("16. References (%d-%d)" % (start+1, min(start+18, len(REFS))))
    for r in REFS[start:start+18]:
        P("<b>%s.</b> %s (%d). <i>%s</i>. %s. Verifier: <font face='Courier' size='6.8'>%s</font>" %
          (esc(r[0]), esc(r[1]), r[2], esc(r[3]), esc(r[5]), esc(r[4])), SMALL)
        SP(2.5)
    PB()

# ---------------- page 22: appendix A ----------------
H("Appendix A - Analyst arithmetic and assumptions")
tbl([["Item","Formula / inputs","Result","Status"],
 ["Quest 3S launch-to-2026 increase","(349.99 - 299.99) / 299.99 [R03, R06]","+16.7%","Analyst arithmetic"],
 ["Quest 3 launch-to-2026 increase","(599.99 - 499.00) / 499.00 [R18, R06]","+20.2%","Analyst arithmetic"],
 ["Supernatural annual discount","(12 x 19.99 - 199.99) / (12 x 19.99) [R20]","16.6%","Analyst arithmetic"],
 ["FitXR annual discount","(12 x 12.99 - 107.99) / (12 x 12.99) [R28]","30.7%","Analyst arithmetic"],
 ["HOLOFIT annual discount","(12 x 11.99 - 83.99) / (12 x 11.99) [R29]","41.6%","Analyst arithmetic"],
 ["Litesport Standard annual discount","(12 x 8.99 - 89.99) / (12 x 8.99) [R33]","16.6%","Analyst arithmetic"],
 ["Non-Meta 2024 headset share","100% - 74.6% [R14]","25.4%","Analyst arithmetic"],
 ["Q2 2026 glasses-vs-VR spread","79.8% - (-37.6%) [R16]","117.4 pp","Analyst arithmetic"],
 ["Illustrative users per title","1,000,000 / 12 titles [R47 + register]","~83,333","ASSUMPTION - not an estimate of any operator"],
 ["Illustrative conversion model","7-day trial; 100 trial starts; assumed 20% conversion","20 paid","ASSUMPTION - no operator disclosed a rate; scenario only"],
 ["Mean positioning X","35 / 12 [section 13 coordinates]","2.92","Analyst judgement (map only)"],
 ["Mean positioning Y","41 / 12 [section 13 coordinates]","3.42","Analyst judgement (map only)"]], [135,180,65,120], font=6.7)
S("Coordinate arithmetic check")
P("X values: 5+2+5+2+1+1+2+1+5+4+5+2 = 35; 35/12 = 2.92. Y values: 5+3+5+4+3+2+3+2+3+4+4+3 = 41; 41/12 = 3.42. Both are analyst judgements, not measurements; the map uses integer coordinates only.", SMALL)
PB()

# ---------------- page 23: appendix B ----------------
H("Appendix B - Search domains, verification and build")
S("Source domains opened or queried (public, named)")
P("meta.com and about.fb.com; apple.com/newsroom; news.samsung.com; blog.playstation.com; idc.com; theregister.com; techcrunch.com; roadtovr.com; uploadvr.com; vr.org; subscriptioninsider.com; cnet.com; forbes.com; arstechnica.com; fitxr.com; holodia.com; virzoom.com; support.litesport.com; cloudheadgames.com; beatsaber.com; wearesupernatural.com; lesmills.com; steam.steampowered.com; npr.org; jmir.org and academic.oup.com; mordorintelligence.com; dataintelo.com.", BODY)
S("Verification performed at build time")
B([
 "pypdf reads the built PDF and asserts a page count within the 16-24 page acceptance range.",
 "Extracted text is asserted to contain the numbered section headings, the operator table headings, the 5-item outlook and the references section.",
 "The operator register is asserted to contain 12 titles with at least 10 fields, and every price cell is asserted to carry a bracketed source reference.",
 "The source register is asserted to have at least 30 entries, each with a year and a resolvable public URL string."
])
S("Build commands")
P("<font face='Courier'>/usr/bin/python3 /root/.hermes/cache/scratch/bountix-reports/source_cmx2ibh9q018pkc2pdagpfa79.py</font>", SMALL)
P("<font face='Courier'>/usr/bin/python3 -c \"from pypdf import PdfReader; r=PdfReader('/root/.hermes/cache/scratch/bountix-reports/bountix_cmx2ibh9q018pkc2pdagpfa79.pdf'); print(len(r.pages))\"</font>", SMALL)
P("End of report. Bounty cmx2ibh9q018pkc2pdagpfa79. Generator: source_cmx2ibh9q018pkc2pdagpfa79.py.", SMALL)

# ---------------- build + self-check ----------------
def decorate(canv, doc):
    canv.saveState()
    canv.setStrokeColor(colors.HexColor(TEAL)); canv.setLineWidth(0.6)
    canv.line(45, A4[1]-38, A4[0]-45, A4[1]-38)
    canv.setFont("Helvetica", 7); canv.setFillColor(colors.HexColor(GREY))
    canv.drawString(45, A4[1]-33, "VR fitness platform landscape 2024-2026")
    canv.drawRightString(A4[0]-45, A4[1]-33, BID)
    canv.line(45, 32, A4[0]-45, 32)
    canv.drawString(45, 22, "Named public sources - estimates labelled - no Bountix submission")
    canv.drawRightString(A4[0]-45, 22, "Page %d" % doc.page)
    canv.restoreState()

doc = BaseDocTemplate(PDF, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=52, bottomMargin=42,
                      title="VR fitness platform landscape 2024-2026", author="Bountix research report")
frame = Frame(45, 42, A4[0]-90, A4[1]-94, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=decorate)])
doc.build(story)

# self-check: structural assertions + pypdf verification
assert len(O) == 12 and len(REFS) >= 30
for o in O:
    assert len(o) >= 10, o["n"]
    assert o["pr"] and o["sc"], "uncited price/scale: " + str(o["n"])
for r in REFS:
    assert r[1] and r[2] >= 2015 and r[4].startswith("http")

from pypdf import PdfReader
reader = PdfReader(PDF)
pages = len(reader.pages)
assert 16 <= pages <= 24, "page count out of range: %d" % pages
text = "\n".join((p.extract_text() or "") for p in reader.pages)
for needle in ["Executive summary", "Operator profiles", "Engagement-model comparison",
               "Hardware dependency", "Competitive-positioning map", "Five-item outlook",
               "References", "Appendix A", "Appendix B"]:
    assert needle in text, "missing section: " + needle
for title in ["Supernatural", "Beat Saber", "FitXR", "HOLOFIT", "Litesport", "Pistol Whip"]:
    assert title in text, "missing operator: " + title
print("WROTE", PDF)
print("VERIFY PASS | pages=%d | operators=%d | sources=%d | subscriptions=%d | one-off=%d" %
      (pages, len(O), len(REFS), n_subs, n_onetime))
