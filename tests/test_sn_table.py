import unittest
from urllib.parse import parse_qs, urlsplit

from tools.sn_table import build_request, normalize_instance_url


class NormalizeInstanceUrlTests(unittest.TestCase):
    def test_normalizes_trailing_slash(self):
        self.assertEqual(
            normalize_instance_url("https://example.service-now.com/"),
            "https://example.service-now.com",
        )

    def test_rejects_non_origin_or_insecure_urls(self):
        for value in (
            "http://example.service-now.com",
            "https://user:pass@example.service-now.com",
            "https://example.service-now.com/path",
            "https://example.service-now.com?token=secret",
        ):
            with self.subTest(value=value), self.assertRaises(ValueError):
                normalize_instance_url(value)


class BuildRequestTests(unittest.TestCase):
    def test_builds_bounded_get_with_encoded_query_and_fields(self):
        request = build_request(
            "https://example.service-now.com",
            "api-user",
            "api-password",
            "incident",
            20,
            "active=true^short_descriptionLIKEa&b",
            ["number", "short_description"],
        )

        parsed = urlsplit(request.full_url)
        params = parse_qs(parsed.query)
        self.assertEqual(request.method, "GET")
        self.assertEqual(parsed.path, "/api/now/table/incident")
        self.assertEqual(params["sysparm_limit"], ["20"])
        self.assertEqual(params["sysparm_query"], ["active=true^short_descriptionLIKEa&b"])
        self.assertEqual(params["sysparm_fields"], ["number,short_description"])
        self.assertTrue(request.has_header("Authorization"))

    def test_rejects_invalid_table_limit_and_fields(self):
        common = ("https://example.service-now.com", "user", "password")
        for table, limit, fields in (
            ("incident?sysparm_limit=10000", 10, None),
            ("incident", 0, None),
            ("incident", 1001, None),
            ("incident", 10, ["number", ""]),
        ):
            with self.subTest(table=table, limit=limit, fields=fields):
                with self.assertRaises(ValueError):
                    build_request(*common, table, limit, fields=fields)


if __name__ == "__main__":
    unittest.main()
