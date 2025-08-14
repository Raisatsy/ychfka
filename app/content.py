
import requests
from bs4 import BeautifulSoup
import logging
import re

from app.models.document import WebDocument

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


urls_st = [

"https://eora.ru/cases/promyshlennaya-bezopasnost",
"https://eora.ru/cases/lamoda-systema-segmentacii-i-poiska-po-pohozhey-odezhde",
"https://eora.ru/cases/navyki-dlya-golosovyh-assistentov/karas-golosovoy-assistent",
"https://eora.ru/cases/assistenty-dlya-gorodov",
"https://eora.ru/cases/avtomatizaciya-v-promyshlennosti/chemrar-raspoznovanie-molekul",
"https://eora.ru/cases/zeptolab-skazki-pro-amnyama-dlya-sberbox",
"https://eora.ru/cases/goosegaming-algoritm-dlya-ocenki-igrokov",
"https://eora.ru/cases/dodo-pizza-robot-analitik-otzyvov",
"https://eora.ru/cases/ifarm-nejroset-dlya-ferm",
"https://eora.ru/cases/zhivibezstraha-navyk-dlya-proverki-rodinok",
"https://eora.ru/cases/sportrecs-nejroset-operator-sportivnyh-translyacij",
"https://eora.ru/cases/avon-chat-bot-dlya-zhenshchin",
"https://eora.ru/cases/navyki-dlya-golosovyh-assistentov/navyk-dlya-proverki-loterejnyh-biletov",
"https://eora.ru/cases/computer-vision/iss-analiz-foto-avtomobilej",
"https://eora.ru/cases/purina-master-bot",
"https://eora.ru/cases/skinclub-algoritm-dlya-ocenki-veroyatnostej",
"https://eora.ru/cases/skolkovo-chat-bot-dlya-startapov-i-investorov",
"https://eora.ru/cases/purina-podbor-korma-dlya-sobaki",
"https://eora.ru/cases/purina-navyk-viktorina",
"https://eora.ru/cases/dodo-pizza-pilot-po-avtomatizacii-kontakt-centra",
"https://eora.ru/cases/dodo-pizza-avtomatizaciya-kontakt-centra",
"https://eora.ru/cases/icl-bot-sufler-dlya-kontakt-centra",
"https://eora.ru/cases/s7-navyk-dlya-podbora-aviabiletov",
"https://eora.ru/cases/workeat-whatsapp-bot",
"https://eora.ru/cases/absolyut-strahovanie-navyk-dlya-raschyota-strahovki",
"https://eora.ru/cases/kazanexpress-poisk-tovarov-po-foto",
"https://eora.ru/cases/kazanexpress-sistema-rekomendacij-na-sajte",
"https://eora.ru/cases/intels-proverka-logotipa-na-plagiat",
"https://eora.ru/cases/karcher-viktorina-s-voprosami-pro-uborku",
"https://eora.ru/cases/chat-boty/purina-friskies-chat-bot-na-sajte",
"https://eora.ru/cases/nejroset-segmentaciya-video",
"https://eora.ru/cases/chat-boty/essa-nejroset-dlya-generacii-rolikov",
"https://eora.ru/cases/qiwi-poisk-anomalij",
"https://eora.ru/cases/frisbi-nejroset-dlya-raspoznavaniya-pokazanij-schetchikov",
"https://eora.ru/cases/skazki-dlya-gugl-assistenta",
"https://eora.ru/cases/chat-boty/hr-bot-dlya-magnit-kotoriy-priglashaet-na-sobesedovanie"

]

def get_text_from_url(session, url: str):
    try:
        response = session.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        for element in soup(["script", "style", 'nav', 'footer', 'iframe', 'noscript']):
            element.decompose()
        text = soup.get_text(strip=True)
        text = re.sub(r'\[.*?\]', '', text)
        text = re.sub(r'\s{2,}', ' ', text)
        return text.strip()

    except Exception as e:
        logger.error(f"Неожиданная ошибка при обработке {url}: {str(e)}")

def collect_info(urls: list[str] | None = None) -> list[WebDocument]:
    if urls is None:
        urls = urls_st
    documents = []
    session = requests.Session()
    for url in urls:
        text = get_text_from_url(session, url)
        if text:
            documents.append(WebDocument(content=text, metadata={"source": url}))
    logger.info(f"Собрано документов: {len(documents)} из {len(urls)}")
    return documents

