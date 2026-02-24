from url_enricher.enrichers.base import Enricher
from url_enricher.util import load_rdap_data

class RDAPEnricher(Enricher):
    def __init__(self, name: str = "RDAPEnricher"):
        super().__init__()
        self.name = name
        self.rdap_data = load_rdap_data()

    def enrich(self, url: str) -> dict:
        """
        Use RDAP to resolve hostname to RDAP records.
        """
        raise NotImplementedError