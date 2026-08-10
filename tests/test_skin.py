import tempfile
import unittest
import zipfile
from pathlib import Path
from xml.etree import ElementTree

from tools.build_zip import PACKAGE_NAME, build, validate


ROOT = Path(__file__).resolve().parents[1]


class SkinContractTests(unittest.TestCase):
    def test_addon_identity_and_kodi_21_contract(self):
        root = ElementTree.parse(ROOT / "addon.xml").getroot()
        self.assertEqual(root.attrib["id"], "skin.findit")
        dependency = root.find("./requires/import[@addon='xbmc.gui']")
        self.assertIsNotNone(dependency)
        self.assertEqual(dependency.attrib["version"], "5.17.0")

    def test_all_skin_xml_is_well_formed(self):
        self.assertTrue(validate())

    def test_home_is_icon_only_and_integrates_find_it(self):
        home = (ROOT / "xml" / "Home.xml").read_text(encoding="utf-8")
        self.assertIn("plugin://plugin.video.findit/", home)
        self.assertIn('include content="WidgetListFindIt"', home)
        self.assertIn('<control type="fixedlist" id="9000">', home)
        root = ElementTree.parse(ROOT / "xml" / "Home.xml").getroot()
        menu = root.find(".//control[@type='fixedlist'][@id='9000']")
        self.assertIsNotNone(menu)
        self.assertEqual(menu.findall(".//control[@type='label']"), [])
        ids = [item.find("property[@name='id']").text for item in menu.findall("./content/item")]
        self.assertEqual(
            ids,
            [
                "movies",
                "tvshows",
                "livetv",
                "continue",
                "trending",
                "popular",
                "search",
            ],
        )
        for menu_id in ("continue", "trending", "popular"):
            self.assertIn("ListItem.Property(id),{})".format(menu_id), home)
        self.assertIn("action=media_root&amp;type=movie", home)
        self.assertIn("action=media_root&amp;type=series", home)
        self.assertIn("action=search_menu", home)

    def test_home_widgets_follow_manifest_routes(self):
        home = (ROOT / "xml" / "Home.xml").read_text(encoding="utf-8")
        self.assertIn("action=home_continue&amp;type=movie", home)
        self.assertIn("action=home_continue&amp;type=series", home)
        self.assertIn("action=home_recent&amp;type=movie", home)
        self.assertIn("action=home_recent&amp;type=series", home)
        for media_type in ("movie", "series", "anime"):
            self.assertIn("action=home_feed&amp;type={}".format(media_type), home)
        for feed in ("trending", "popular", "anticipated", "recommendations", "new"):
            self.assertIn("feed={}".format(feed), home)

    def test_wall_500_covers_find_it_content(self):
        wall = (ROOT / "xml" / "View_500_Wall.xml").read_text(encoding="utf-8")
        self.assertIn('<control type="panel" id="500">', wall)
        for content in ("movies", "tvshows", "seasons", "episodes", "videos", "addons", "favourites"):
            self.assertIn("Container.Content({})".format(content), wall)

    def test_black_flat_palette(self):
        colors = ElementTree.parse(ROOT / "colors" / "defaults.xml").getroot()
        values = {node.attrib["name"]: (node.text or "").upper() for node in colors.findall("color")}
        self.assertEqual(values["background"], "FF000000")
        self.assertEqual(values["primary_background"], "FF050608")
        self.assertEqual(values["button_focus"], "FF35D0E8")

    def test_package_has_one_root_and_no_development_files(self):
        with tempfile.TemporaryDirectory() as directory:
            output = build(Path(directory))
            with zipfile.ZipFile(output) as archive:
                names = archive.namelist()
            self.assertIn("skin.findit/addon.xml", names)
            self.assertIn("skin.findit/xml/Home.xml", names)
            self.assertIn("skin.findit/media/Textures.xbt", names)
            self.assertIn("skin.findit/fonts/NotoSans-Regular.ttf", names)
            self.assertIn("skin.findit/fonts/Roboto-Thin.ttf", names)
            self.assertEqual({name.split("/", 1)[0] for name in names}, {PACKAGE_NAME})
            self.assertFalse(any("/tests/" in name or "/tools/" in name or "/.git/" in name for name in names))


if __name__ == "__main__":
    unittest.main()
