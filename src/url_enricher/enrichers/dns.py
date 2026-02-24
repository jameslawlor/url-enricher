"""DNS enrichment: resolve hostname to A and AAAA records using stdlib."""

import socket
from url_enricher.enrichers.base import Enricher

class DNSEnricher(Enricher):
    def __init__(self, name: str = "DNSEnricher"):
        super().__init__()
        self.name = name

    def enrich(self, url: str) -> dict:
        """
        Resolve hostname to IPv4 (A) and IPv6 (AAAA) addresses.

        Uses socket.getaddrinfo (stdlib only). Returns a dict with "A" and "AAAA"
        keys, each a list of address strings. On resolution failure, returns
        {"error": "..."} instead.
        """
        if not url or not url.strip():
            return {"error": "empty hostname"}

        a_list: list[str] = []
        aaaa_list: list[str] = []

        try:
            # getaddrinfo with None as service returns all resolved addresses
            for res in socket.getaddrinfo(url, None):
                family, _, _, _, sockaddr = res
                ip = sockaddr[0]
                if family == socket.AF_INET:
                    if ip not in a_list:
                        a_list.append(ip)
                elif family == socket.AF_INET6:
                    if ip not in aaaa_list:
                        aaaa_list.append(ip)
        except socket.gaierror as e:
            return {"error": str(e)}

        return {
            "A": sorted(a_list),
            "AAAA": sorted(aaaa_list),
        }
