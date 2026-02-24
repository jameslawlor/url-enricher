from typing import Optional
from url_enricher.enrichers.dns import DNSEnricher
from url_enricher.enrichers.dns_v2 import DNSV2Enricher
from url_enricher.enrichers.whois import WhoisEnricher
from url_enricher.enrichers.base import Enricher

class URLEnricher:
    def __init__(self, enrichers=Optional[list[Enricher]]):
        self.enrichers = enrichers

    def add_enricher(self, enricher):
        self.enrichers.append(enricher)

    def enrich(self, url: str) -> dict:
        result = {}
        if not self.enrichers:
            self.enrichers = [DNSV2Enricher()]
        for enricher in self.enrichers:
            result[enricher.name] = enricher.enrich(url)
            if not result[enricher.name]:
                result[enricher.name] = {"error": "No results found"}
        return result