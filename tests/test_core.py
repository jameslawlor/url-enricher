"""Simple tests for URLEnricher and enrichers."""

import pytest

from url_enricher.core import URLEnricher
from url_enricher.enrichers.dns import DNSEnricher
from url_enricher.enrichers.dns_v2 import DNSV2Enricher


class TestDNSEnricher:
    def test_empty_host_returns_error(self):
        enricher = DNSEnricher()
        result = enricher.enrich("")
        assert result == {"error": "empty hostname"}

    def test_whitespace_host_returns_error(self):
        enricher = DNSEnricher()
        result = enricher.enrich("   ")
        assert result == {"error": "empty hostname"}


class TestURLEnricher:
    def test_returns_dict_with_enricher_keys(self):
        enricher = URLEnricher(enrichers=[DNSEnricher(), DNSV2Enricher()])
        result = enricher.enrich("example.com")
        assert isinstance(result, dict)
        assert "DNSEnricher" in result
        assert "DNSV2Enricher" in result

    def test_dns_result_has_a_and_aaaa_keys(self):
        enricher = URLEnricher(enrichers=[DNSEnricher()])
        result = enricher.enrich("example.com")
        dns = result["DNSEnricher"]
        assert isinstance(dns, dict)
        if "error" in dns:
            pytest.skip("DNS resolution failed (no network?)")
        assert "A" in dns and "AAAA" in dns
        assert isinstance(dns["A"], list) and isinstance(dns["AAAA"], list)
