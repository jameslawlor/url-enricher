"""DNS enrichment: resolve hostname to A and AAAA records using stdlib."""

import dns.resolver
import dns.rdatatype
from url_enricher.enrichers.base import Enricher

class DNSV2Enricher(Enricher):

    def __init__(self, name: str = "DNSV2Enricher"):
        super().__init__()

        self.name = name

        self._dns_mapping = {
            "A": dns.rdatatype.A,
            "AAAA": dns.rdatatype.AAAA,
            "MX": dns.rdatatype.MX,
            "TXT": dns.rdatatype.TXT,
            "NS": dns.rdatatype.NS,
        }

    def enrich(self, url: str) -> dict:
        """
        Use dnspython to resolve hostname to records.
        """
        if not url or not url.strip():
            return {"error": "empty hostname"}

        result = {}
        for record_type, rdtype in self._dns_mapping.items():
            try:
                answers = dns.resolver.resolve(url, rdtype)
                result[record_type] = sorted([answer.to_text() for answer in answers])
            except:
                result[record_type] = []
        return result

