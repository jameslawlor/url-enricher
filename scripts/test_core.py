#!/usr/bin/env python3
"""Quick script to exercise URLEnricher with google.com."""

import json
from datetime import date, datetime
from urllib.parse import urlparse

from url_enricher.core import URLEnricher
from url_enricher.enrichers.dns_v2 import DNSV2Enricher
from url_enricher.enrichers.dns import DNSEnricher
from url_enricher.enrichers.rdap import RDAPEnricher
from url_enricher.enrichers.whois import WhoisEnricher

def main() -> None:
    url = "https://google.com"
    parsed = urlparse(url)
    host = parsed.netloc or url  # fallback if URL has no scheme

    enricher = URLEnricher(
        enrichers=[
            DNSEnricher(),
            DNSV2Enricher(),
            WhoisEnricher(),
            # RDAPEnricher(),
        ]
        )
    result = enricher.enrich(host)

    def json_default(obj):
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")

    print(json.dumps(result, indent=2, default=json_default))


if __name__ == "__main__":
    main()
