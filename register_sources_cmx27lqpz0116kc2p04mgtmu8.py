import json, subprocess, sys
LEDGER = "/root/.hermes/cache/scratch/bountix-reports/citations_cmx27lqpz0116kc2p04mgtmu8.json"
S = "/root/.hermes/skills/research/grounded-citations/scripts/sources.py"
urls = [
"https://www.omnisend.com/latest-news/fake-product-reviews-are-surging-in-the-ai-era-yet-one-in-three-u-s-consumers-trust-them-more-than-ever/",
"https://blog.yelp.com/news/consumer-trust-survey-2024/",
"https://reputation.com/resources/press/new-survey-reveals-the-strong-influence-of-online-reviews-on-consumer-decision-making",
"https://reputation.com/resources/press/uk-consumers-rely-on-reviews-more-than-ever-despite-ai-concerns",
"https://yougov.com/en-us/articles/53808-american-trust-in-ai-for-retail-consumer-sentiment-in-2025",
"https://www.tvtechnology.com/news/survey-consumers-now-rank-ai-as-second-most-influential-shopping-source",
"https://prod.smassets.net/assets/content/sm/SurveyMonkey-Research-report-8-marketing-trends-in-2025.pdf",
"https://lazada-com.oss-ap-southeast-1.aliyuncs.com/210-press-release.pdf",
"https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-06/Ipsos-AI-Monitor-2025.pdf",
"https://www.prnewswire.co.uk/news-releases/trustpilot-removed-7-8-million-fake-reviews-in-2025-as-ai-raises-the-stakes-for-online-trust-302948156.html",
"https://www.edelman.com/sites/g/files/aatuss191/files/2025-11/2025%20Edelman%20Trust%20Barometer%20Flash%20Poll%20Trust%20and%20Artificial%20Intelligence%20at%20a%20Crossroads%201.pdf",
"https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials",
"https://www.federalregister.gov/documents/2024/08/22/2024-18519/trade-regulation-rule-on-the-use-of-consumer-reviews-and-testimonials",
"https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers",
"https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act",
"https://www.aboutamazon.ca/news/customer-trust/how-amazon-continues-to-improve-the-customer-reviews-experience-with-generative-ai",
"https://trustworthyshopping.aboutamazon.com/focus/trustworthy-reviews",
"https://help.shopee.sg/portal/4/article/185261-Shopee-AI-Terms-of-Service",
"https://seller.shopee.sg/edu/article/24882",
"https://help.shopee.sg/portal/10/article/201777-Shopee-Video-AI-Generated-Content-Guidelines",
"https://www.etsy.com/news/creativity-and-trust-in-the-age-of-ai",
"https://www.etsy.com/seller-handbook/article/1275449912004",
"https://www.mha.gov.sg/media-room/newsroom/enhanced-e-commerce-guidelines-to-safeguard-consumer-trust-and-foster-competitive-e-commerce-market/",
"https://www.twobirds.com/en/insights/2025/new-ai-content-labelling-rules-in-china-what-are-they-and-how-do-they-compare-to-the-eu-ai-act",
"https://www.scmp.com/tech/big-tech/article/3304151/alibabas-taobao-e-commerce-site-targets-fake-ai-generated-product-images-crackdown",
"https://en.cheaa.org/contents/468/13012.html",
"https://www.ftc.gov/system/files/ftc_gov/pdf/lee-when-ai-disclosure-backfires-the-economic-consequences-of-labeling-ai-generated-review-summaries.pdf",
"https://arxiv.org/html/2510.12049",
"https://aisel.aisnet.org/cgi/viewcontent.cgi?article=1015&context=pacis2025",
"https://business.adobe.com/blog/ai-driven-traffic-surges-across-industries",
]
subprocess.run([sys.executable, S, "--ledger", LEDGER, "reset"], check=True, stdout=subprocess.DEVNULL)
out = subprocess.run([sys.executable, S, "--ledger", LEDGER, "add", "--json", *urls], check=True, capture_output=True, text=True)
data = json.loads(out.stdout)
with open("/root/.hermes/cache/scratch/bountix-reports/source_map_cmx27lqpz0116kc2p04mgtmu8.json", "w") as f:
    json.dump(data, f, indent=2)
print(json.dumps(data, indent=2)[:6000])
