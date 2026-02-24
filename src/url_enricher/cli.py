"""CLI for url-enricher. Usage: ue-cli <command> [args]"""

import argparse
import json
from datetime import date, datetime
from urllib.parse import urlparse

from url_enricher.core import URLEnricher
from url_enricher.enrichers.dns import DNSEnricher
from url_enricher.enrichers.dns_v2 import DNSV2Enricher
from url_enricher.enrichers.whois import WhoisEnricher


def _json_default(obj):
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")


def cmd_enrich(args: argparse.Namespace) -> None:
    url = args.url
    parsed = urlparse(url)
    host = parsed.netloc or url

    enricher = URLEnricher(
        enrichers=[
            DNSEnricher(),
            DNSV2Enricher(),
            WhoisEnricher(),
        ]
    )
    result = enricher.enrich(host)
    print(json.dumps(result, indent=2, default=_json_default))


def main() -> None:
    parser = argparse.ArgumentParser(prog="ue-cli")
    subparsers = parser.add_subparsers(dest="command", required=True)

    enrich_parser = subparsers.add_parser("enrich", help="Enrich a single URL")
    enrich_parser.add_argument("url", help="URL to enrich")
    enrich_parser.set_defaults(func=cmd_enrich)

    args = parser.parse_args()
    args.func(args)
