"""PWA files jaanch — manifest, service worker, offline page, icons.

Koi network/deploy nahi; sirf taiyaar files ki jaanch.
"""
import json
import os
import re
import struct
import unittest

PWA_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "pwa",
)

PRIVATE_WORDS = [
    "login", "register", "dashboard", "admin", "panel", "payment",
    "checkout", "api", "market", "account", "subscription", "orders",
]


def read(name):
    with open(os.path.join(PWA_DIR, name), encoding="utf-8") as f:
        return f.read()


class ManifestTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads(read("manifest.webmanifest"))

    def test_manifest_sahi_json_aur_naam(self):
        self.assertEqual(self.manifest["name"], "Kabir One Bot")
        self.assertEqual(self.manifest["short_name"], "Kabir One Bot")

    def test_theme_deep_blue_gold_parivar(self):
        self.assertEqual(self.manifest["theme_color"], "#0a2a5e")
        self.assertEqual(self.manifest["background_color"], "#061a3a")

    def test_standalone_start_scope(self):
        self.assertEqual(self.manifest["display"], "standalone")
        self.assertEqual(self.manifest["start_url"], "/")
        self.assertEqual(self.manifest["scope"], "/")

    def test_icons_192_512_maskable(self):
        sizes = {(i["sizes"], i["purpose"]) for i in self.manifest["icons"]}
        self.assertIn(("192x192", "any"), sizes)
        self.assertIn(("512x512", "any"), sizes)
        self.assertIn(("512x512", "maskable"), sizes)

    def test_india_block_saaf_likha(self):
        self.assertIn("India access is blocked", self.manifest["description"])


class ServiceWorkerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sw = read("service-worker.js")
        m = re.search(r"STATIC_SHELL\s*=\s*\[(.*?)\]", cls.sw, re.S)
        cls.shell = re.findall(r"'([^']+)'", m.group(1)) if m else []
        m2 = re.search(r"NEVER_CACHE_PREFIXES\s*=\s*\[(.*?)\]", cls.sw, re.S)
        cls.never = re.findall(r"'([^']+)'", m2.group(1)) if m2 else []

    def test_shell_list_mili(self):
        self.assertIn("/offline.html", self.shell)
        self.assertIn("/manifest.webmanifest", self.shell)

    def test_private_raasta_shell_mein_nahi(self):
        for path in self.shell:
            for word in PRIVATE_WORDS:
                self.assertNotIn(
                    word, path,
                    f"private raasta cache list mein hai: {path}",
                )

    def test_never_cache_list_private_sab(self):
        joined = " ".join(self.never)
        for word in ["login", "payment", "dashboard", "api", "market"]:
            self.assertIn(word, joined)

    def test_private_network_only(self):
        self.assertIn("isNeverCache", self.sw)
        self.assertIn("fetch(request)", self.sw)

    def test_non_get_cache_nahi(self):
        self.assertIn("request.method !== 'GET'", self.sw)

    def test_offline_fallback(self):
        self.assertIn("OFFLINE_URL", self.sw)
        self.assertIn("/offline.html", self.sw)
        self.assertIn("navigate", self.sw)

    def test_purana_cache_saaf(self):
        self.assertIn("caches.delete", self.sw)


class OfflinePageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = read("offline.html")

    def test_offline_page_hai(self):
        self.assertIn("Kabir One Bot", self.html)
        self.assertIn("offline", self.html.lower())

    def test_try_again_button(self):
        self.assertIn("Try Again", self.html)
        self.assertIn("reload", self.html)

    def test_bahar_ka_link_nahi(self):
        self.assertNotIn("http://", self.html)
        self.assertNotIn("https://", self.html)

    def test_vaada_nahi(self):
        low = self.html.lower()
        for word in ["guaranteed profit", "buy now", "sell now", "100% profit"]:
            self.assertNotIn(word, low)


class IconTest(unittest.TestCase):
    def _png_size(self, name):
        path = os.path.join(PWA_DIR, "icons", name)
        with open(path, "rb") as f:
            head = f.read(24)
        self.assertEqual(head[:8], b"\x89PNG\r\n\x1a\n", f"{name} PNG nahi")
        w, h = struct.unpack(">II", head[16:24])
        return w, h

    def test_icon_192(self):
        self.assertEqual(self._png_size("icon-192.png"), (192, 192))

    def test_icon_512(self):
        self.assertEqual(self._png_size("icon-512.png"), (512, 512))

    def test_icon_maskable_512(self):
        self.assertEqual(self._png_size("icon-maskable-512.png"), (512, 512))


class RegisterSnippetTest(unittest.TestCase):
    def test_snippet_manifest_aur_sw_jodta(self):
        html = read("pwa-register.html")
        self.assertIn('rel="manifest"', html)
        self.assertIn("serviceWorker.register", html)
        self.assertIn("/service-worker.js", html)


if __name__ == "__main__":
    unittest.main()
