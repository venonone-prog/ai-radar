import unittest

from scripts.fetch_news import deduplicate, parse_feed


class FeedParserTests(unittest.TestCase):
    def test_parses_rss_entry(self):
        xml = b"""<?xml version="1.0"?>
        <rss version="2.0"><channel><item>
          <title>Quantum processor milestone</title>
          <link>https://example.org/story?id=1</link>
          <description><![CDATA[<p>A <b>new</b> quantum processor.</p>]]></description>
          <pubDate>Thu, 01 Jan 2026 10:00:00 GMT</pubDate>
        </item></channel></rss>"""
        items = parse_feed(xml, {"name": "Example", "category": "Quantum"})
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["category"], "Quantum")
        self.assertEqual(items[0]["title"]["en"], "Quantum processor milestone")
        self.assertEqual(items[0]["summary"]["en"], "A new quantum processor.")
        self.assertEqual(items[0]["date"], "2026-01-01")

    def test_parses_atom_entry(self):
        xml = b"""<?xml version="1.0"?>
        <feed xmlns="http://www.w3.org/2005/Atom"><entry>
          <title>AI research update</title>
          <link href="https://example.org/ai"/>
          <summary>Research summary</summary>
          <updated>2026-01-01T10:00:00Z</updated>
        </entry></feed>"""
        items = parse_feed(xml, {"name": "Atom source", "category": "AI"})
        self.assertEqual(items[0]["url"], "https://example.org/ai")
        self.assertEqual(items[0]["summary"]["en"], "Research summary")

    def test_deduplicates_by_url(self):
        item = {
            "id": "same",
            "category": "Quantum",
            "date": "2026-01-01",
            "source": "Test",
            "url": "https://example.org/story",
            "title": {"en": "Quantum story"},
            "summary": {"en": "Summary"}
        }
        self.assertEqual(len(deduplicate([item, item])), 1)


if __name__ == "__main__":
    unittest.main()
