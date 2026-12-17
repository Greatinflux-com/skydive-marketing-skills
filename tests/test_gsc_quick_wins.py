import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "plugins", "marketing", "skills", "skydive-marketing", "scripts", "gsc_quick_wins.py")


def run(text, *args):
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "Queries.csv")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return subprocess.run([sys.executable, SCRIPT, path, *args], capture_output=True, text=True, encoding="utf-8")


HEAD = "Top queries,Clicks,Impressions,CTR,Position\n"


class QuickWins(unittest.TestCase):
    def test_groups(self):
        peers = "".join(f"peer {i},100,1000,10%,3.{i}\n" for i in range(6))
        out = run(HEAD + peers + 'near one,5,"2,000",0.25%,11.2\nweak title,10,1000,1%,3.2\nsmall,0,20,0%,12\n').stdout
        near, low = out.split("## Low CTR")
        self.assertIn("near one | 2,000", near)
        self.assertNotIn("small", near)
        self.assertIn("weak title", low)
        self.assertNotIn("peer", low)

    def test_brand_matches_whole_words(self):
        out = run(HEAD + "acme login,5,500,1%,9\nacmeology course,5,500,1%,9\n", "--brand", "Acme").stdout
        self.assertNotIn("acme login", out)
        self.assertIn("acmeology", out)

    def test_bad_file(self):
        r = run("a,b\n1,2\n")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("need Clicks", r.stderr)


if __name__ == "__main__":
    unittest.main()
