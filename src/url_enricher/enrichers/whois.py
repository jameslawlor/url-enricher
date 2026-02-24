from url_enricher.enrichers.base import Enricher
import whois
class WhoisEnricher(Enricher):
    def __init__(self, name: str = "WhoisEnricher"):
        super().__init__()
        self.name = name

    def enrich(self, url: str) -> dict:
        """
        Use Whois to resolve hostname to Whois records.
        """
        return whois.whois(url)