from matplotlib.style.core import available

from tools.search_news import search_news
from tools.summarize_text import summarize_text

available_tools = {

    "search_news": search_news,
    "summarize_text": summarize_text
}