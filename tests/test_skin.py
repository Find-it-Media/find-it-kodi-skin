import struct
import tempfile
import unittest
import zipfile
from pathlib import Path
from xml.etree import ElementTree

from tools.build_zip import PACKAGE_NAME, build, validate


ROOT = Path(__file__).resolve().parents[1]


class SkinContractTests(unittest.TestCase):
    def test_visual_baselines_have_expected_dimensions(self):
        expected = {
            "1080p-home.png": (1920, 1080),
            "1080p-settings.png": (1920, 1080),
            "4k-home.png": (3840, 2160),
            "4k-settings.png": (3840, 2160),
        }
        root = ROOT / "docs" / "visual-baselines"
        for filename, dimensions in expected.items():
            data = (root / filename).read_bytes()
            self.assertEqual(b"\x89PNG\r\n\x1a\n", data[:8])
            self.assertEqual(dimensions, struct.unpack(">II", data[16:24]))

    def test_addon_identity_and_kodi_21_contract(self):
        root = ElementTree.parse(ROOT / "addon.xml").getroot()
        self.assertEqual(root.attrib["id"], "skin.findit")
        dependency = root.find("./requires/import[@addon='xbmc.gui']")
        self.assertIsNotNone(dependency)
        self.assertEqual(dependency.attrib["version"], "5.17.0")

    def test_all_skin_xml_is_well_formed(self):
        self.assertTrue(validate())

    def test_home_uses_the_briefed_top_navigation_and_sections(self):
        home = (ROOT / "xml" / "Home.xml").read_text(encoding="utf-8")
        self.assertIn("plugin://plugin.video.findit/", home)
        self.assertIn('<control type="fixedlist" id="9000">', home)
        root = ElementTree.parse(ROOT / "xml" / "Home.xml").getroot()
        menu = root.find(".//control[@type='fixedlist'][@id='9000']")
        self.assertIsNotNone(menu)
        ids = [item.find("property[@name='id']").text for item in menu.findall("./content/item")]
        self.assertEqual(ids, ["home", "shows", "movies", "lists", "livetv", "settings"])
        self.assertIn("ActivateWindow(TVGuide)", home)
        self.assertIn("addon_id=pvr.iptvsimple", home)
        for section in ids:
            self.assertIn("ListItem.Property(id),{})".format(section), home)
        self.assertIn("FIND IT", home)
        self.assertIn("findit-mark-v2.png", home)
        self.assertIn("action=search_menu", home)
        self.assertIn("ActivateWindow(shutdownmenu)", home)
        self.assertIn("icons/power.png", home)
        self.assertIn("<onleft>9100</onleft><onright>9000</onright>", home)
        self.assertIn('<onright condition="Container(9000).HasFocus(5)">9100</onright>', home)
        self.assertIn('<onleft condition="Container(9000).HasFocus(0)">9101</onleft>', home)
        self.assertIn("Control.HasFocus(9100)", home)
        self.assertIn("Control.HasFocus(9101)", home)

    def test_live_tv_is_channel_first_and_epg_aware(self):
        home = (ROOT / "xml" / "Home.xml").read_text(encoding="utf-8")
        start = home.index('<control type="group" id="8000">')
        end = home.index("<!-- SETTINGS:", start)
        live_tv = home[start:end]
        self.assertIn("RECENTLY WATCHED", live_tv)
        self.assertIn("ALL CHANNELS", live_tv)
        self.assertIn("pvr://channels/tv/*?view=lastplayed", live_tv)
        self.assertIn("pvr://channels/tv/*", live_tv)
        self.assertIn('target="tvchannels"', live_tv)
        self.assertIn("ListItem.ChannelName", live_tv)
        self.assertIn("ListItem.EpgEventTitle", live_tv)
        self.assertIn("ListItem.Progress", live_tv)
        self.assertIn("ActivateWindow(TVGuide)", live_tv)
        self.assertNotIn("TVRecordings", live_tv)
        self.assertNotIn("TVTimers", live_tv)
        self.assertNotIn("addon_id=script.trakt", live_tv)
        self.assertNotIn("addon_id=service.tvtunes", live_tv)
        self.assertNotIn("addon_id=plugin.video.tidb", live_tv)

    def test_home_uses_one_safe_area_and_settings_preview(self):
        home = (ROOT / "xml" / "Home.xml").read_text(encoding="utf-8")
        for group_id in ("3000", "4000", "5000", "6000"):
            marker = '<control type="group" id="{}">'.format(group_id)
            section = home[home.index(marker) : home.index(marker) + 180]
            self.assertIn("<left>72</left><top>124</top><right>72</right>", section)
        settings_marker = '<control type="group" id="7000">'
        settings = home[home.index(settings_marker) :]
        self.assertIn("<left>72</left><top>148</top><right>72</right>", settings)
        self.assertIn("LIVE STYLE PREVIEW", settings)
        self.assertIn("$VAR[FindItAccentShortNameVar]", settings)
        self.assertIn("$VAR[FindItCaptionFontVar]", settings)
        self.assertIn("Remote focus", settings)
        self.assertIn("Scale, soft halo + accent edge", settings)
        self.assertIn("Control.HasFocus(7100)", settings)
        self.assertIn("Clean artwork. Context below.", settings)
        self.assertNotIn("Find It Original", settings)
        self.assertNotIn('<width>520</width><height>520</height>', settings)

    def test_home_has_featured_hero_and_ten_reusable_shelves(self):
        root = ElementTree.parse(ROOT / "xml" / "Home.xml").getroot()
        home_group = root.find(".//control[@type='group'][@id='3000']")
        self.assertIsNotNone(home_group)
        hero = home_group.find(".//include[@content='FindItHero']")
        self.assertIsNotNone(hero)
        self.assertEqual(hero.find("param[@name='list_id']").attrib["value"], "3100")
        shelves = home_group.findall(".//include[@content='FindItPosterShelf']")
        shelves += home_group.findall(".//include[@content='FindItLandscapeShelf']")
        self.assertEqual(len(shelves), 10)
        components = (ROOT / "xml" / "Includes_FindIt.xml").read_text(encoding="utf-8")
        for include_name in ("FindItHero", "FindItPosterShelf", "FindItLandscapeShelf", "FindItDiscoveryShelf"):
            self.assertIn('include name="{}"'.format(include_name), components)
        self.assertIn("FEATURED PICKS", components)
        self.assertIn("LEFT / RIGHT TO BROWSE", components)
        self.assertIn("CurrentItem", components)
        self.assertIn("VIEW DETAILS", components)
        self.assertIn("Fade the final synopsis line", components)
        hero = ElementTree.parse(ROOT / "xml" / "Includes_FindIt.xml").getroot().find(
            "./include[@name='FindItHero']"
        )
        title = next(
            control
            for control in hero.findall(".//control[@type='textbox']")
            if control.findtext("font") == "$VAR[FindItHeroCompactFontVar]"
        )
        self.assertIsNone(title.find("scroll"))
        self.assertEqual(title.findtext("width"), "730")
        self.assertEqual(title.findtext("height"), "108")
        featured_panel = hero.find(".//control[@type='panel']")
        self.assertEqual(featured_panel.find("itemlayout").attrib["width"], "226")
        self.assertEqual(featured_panel.findtext("width"), "904")
        self.assertEqual(featured_panel.findtext("height"), "154")
        featured_title = featured_panel.find("itemlayout/control[@type='textbox']")
        self.assertEqual(featured_title.findtext("width"), "186")
        self.assertEqual(featured_title.findtext("height"), "52")

    def test_async_home_content_has_branded_loading_feedback(self):
        root = ElementTree.parse(ROOT / "xml" / "Includes_FindIt.xml").getroot()
        loading = root.find("./include[@name='FindItLoadingState']")
        self.assertIsNotNone(loading)
        visible = " ".join(node.text or "" for node in loading.findall(".//visible"))
        self.assertIn("IsUpdating", visible)
        self.assertIn("NumItems", visible)
        components = (ROOT / "xml" / "Includes_FindIt.xml").read_text(encoding="utf-8")
        self.assertGreaterEqual(components.count('include content="FindItLoadingState"'), 4)
        self.assertGreaterEqual(components.count("<preloaditems>2</preloaditems>"), 4)

    def test_home_widgets_follow_manifest_routes(self):
        home = (ROOT / "xml" / "Home.xml").read_text(encoding="utf-8")
        self.assertIn("action=home_continue", home)
        self.assertIn("action=home_recent&amp;type=movie", home)
        self.assertIn("action=home_recent&amp;type=series", home)
        for media_type in ("movie", "series", "anime"):
            self.assertIn("action=home_feed&amp;type={}".format(media_type), home)
        for feed in ("trending", "popular", "anticipated", "recommendations"):
            self.assertIn("feed={}".format(feed), home)

    def test_shows_movies_lists_and_settings_are_purposeful(self):
        home = (ROOT / "xml" / "Home.xml").read_text(encoding="utf-8")
        for group_id in ("4000", "5000", "6000", "7000"):
            self.assertIn('<control type="group" id="{}">'.format(group_id), home)
        for action in ("genres", "smart", "favourites", "providers"):
            self.assertIn("action={}".format(action), home)
        self.assertIn("Addon.OpenSettings(plugin.video.findit)", home)

    def test_discovery_destinations_use_permanently_labelled_cards(self):
        root = ElementTree.parse(ROOT / "xml" / "Home.xml").getroot()
        discovery = root.findall(".//include[@content='FindItDiscoveryShelf']")
        headers = {node.find("param[@name='header']").attrib["value"] for node in discovery}
        self.assertEqual(
            headers,
            {
                "Browse TV Collections",
                "Browse Movie Collections",
                "Movie Genres",
                "Show Genres",
                "Smart Picks",
                "Favourites",
                "Providers",
            },
        )
        components = (ROOT / "xml" / "Includes_FindIt.xml").read_text(encoding="utf-8")
        self.assertIn("FindItDiscoveryArtVar", components)
        include = ElementTree.parse(ROOT / "xml" / "Includes_FindIt.xml").getroot().find(
            "./include[@name='FindItDiscoveryShelf']"
        )
        self.assertIsNotNone(include)
        labels = include.findall(".//itemlayout//control[@type='label']")
        self.assertTrue(any(label.findtext("label") == "$INFO[ListItem.Label]" for label in labels))

    def test_wall_500_covers_find_it_content(self):
        wall = (ROOT / "xml" / "View_500_Wall.xml").read_text(encoding="utf-8")
        navigation = (ROOT / "xml" / "MyVideoNav.xml").read_text(encoding="utf-8")
        variables = (ROOT / "xml" / "Variables.xml").read_text(encoding="utf-8")
        self.assertIn('<control type="panel" id="500">', wall)
        for content in ("movies", "tvshows", "seasons", "episodes", "videos", "addons", "favourites"):
            self.assertIn("Container.Content({})".format(content), wall)
        self.assertIn('<left>72</left><top>124</top><width>1776</width>', wall)
        self.assertIn('diffuse="findit-poster-mask.png"', wall)
        self.assertIn('diffuse="findit-landscape-mask.png"', wall)
        self.assertIn('<control type="textbox"><left>8</left><top>404</top>', wall)
        self.assertIn("FindItDirectoryThumbVar", wall)
        self.assertIn("FindItDirectoryLabelVar", variables)
        self.assertIn("FindItWallPosterVar", variables)
        self.assertIn("FindItDirectoryHeadingVar", variables)
        self.assertIn("findit-back.png", variables)
        self.assertTrue((ROOT / "media" / "findit-back.png").is_file())
        self.assertIn("String.IsEqual(Container.PluginName,plugin.video.findit)", navigation)
        self.assertIn("Find It plugin directories retain the same identity", navigation)
        self.assertIn("Full navigation is deliberately reserved for Home", navigation)

    def test_details_actions_are_unambiguous(self):
        details = (ROOT / "xml" / "DialogVideoInfo.xml").read_text(encoding="utf-8")
        self.assertIn("<label>BACK</label>", details)
        self.assertNotIn("BACK TO CLOSE", details)
        self.assertIn("<label>MORE OPTIONS</label>", details)
        root = ElementTree.parse(ROOT / "xml" / "DialogVideoInfo.xml").getroot()
        more = root.find(".//control[@type='button'][@id='900']")
        self.assertGreaterEqual(int(more.findtext("width")), 320)

    def test_obsidian_crimson_palette(self):
        colors = ElementTree.parse(ROOT / "colors" / "defaults.xml").getroot()
        values = {node.attrib["name"]: (node.text or "").upper() for node in colors.findall("color")}
        self.assertEqual(values["background"], "FF141414")
        self.assertEqual(values["primary_background"], "FF101113")
        self.assertEqual(values["button_focus"], "FFE50914")
        self.assertEqual(values["findit_crimson"], "FFE50914")

    def test_media_shelves_use_restrained_focus_lines(self):
        root = ElementTree.parse(ROOT / "xml" / "Includes_FindIt.xml").getroot()
        expected = {"FindItPosterRail": ("$PARAM[art_width]", "3"), "FindItLandscapeShelf": ("326", "3")}
        for name, dimensions in expected.items():
            include = root.find("./include[@name='{}']".format(name))
            self.assertIsNotNone(include)
            accents = []
            for image in include.findall(".//focusedlayout//control[@type='image']"):
                texture = image.find("texture")
                if texture is not None and texture.attrib.get("colordiffuse") == "$VAR[FindItAccentColorVar]":
                    accents.append((image.findtext("width"), image.findtext("height")))
            self.assertEqual(accents, [dimensions])
        self.assertIn("ListItem.PercentPlayed", (ROOT / "xml" / "Includes_FindIt.xml").read_text(encoding="utf-8"))
        self.assertIn("FindItRailContinuation", (ROOT / "xml" / "Includes_FindIt.xml").read_text(encoding="utf-8"))
        self.assertIn("HasNext", (ROOT / "xml" / "Includes_FindIt.xml").read_text(encoding="utf-8"))

    def test_find_it_personalisation_is_exposed_and_focus_owned(self):
        components = (ROOT / "xml" / "Includes_FindIt.xml").read_text(encoding="utf-8")
        settings = (ROOT / "xml" / "SkinSettings.xml").read_text(encoding="utf-8")
        self.assertIn("Control.HasFocus($PARAM[list_id])", components)
        self.assertIn("findit-poster-mask.png", components)
        self.assertIn("findit-landscape-mask.png", components)
        for setting in (
            "findit_accent",
            "findit_square_cards",
            "findit_compact_posters",
            "findit_hide_focus_titles",
            "findit_reduce_motion",
            "findit_hide_hero_plot",
            "findit_large_text",
            "findit_enhanced_contrast",
        ):
            self.assertIn(setting, settings)

        variables = (ROOT / "xml" / "Variables.xml").read_text(encoding="utf-8")
        for variable in (
            "FindItMutedColorVar",
            "FindItCardColorVar",
            "FindItBrandFontVar",
            "FindItNavFontVar",
            "FindItHeroFontVar",
            "FindItHeroCompactFontVar",
            "FindItShelfFontVar",
            "FindItMetaFontVar",
        ):
            self.assertIn(variable, variables)

    def test_long_labels_and_focus_remain_remote_safe(self):
        components = (ROOT / "xml" / "Includes_FindIt.xml").read_text(encoding="utf-8")
        wall = (ROOT / "xml" / "View_500_Wall.xml").read_text(encoding="utf-8")
        details = (ROOT / "xml" / "DialogVideoInfo.xml").read_text(encoding="utf-8")

        self.assertIn('<control type="textbox">', components)
        self.assertIn("$INFO[Container($PARAM[list_id]).ListItem.Label]", components)
        self.assertIn("<scroll>true</scroll>", components)
        self.assertIn("Control.HasFocus($PARAM[list_id])", components)
        wall_root = ElementTree.parse(ROOT / "xml" / "View_500_Wall.xml").getroot()
        wall_panel = wall_root.find(".//control[@type='panel'][@id='500']")
        self.assertIsNotNone(wall_panel)
        self.assertGreaterEqual(len(wall_panel.findall("focusedlayout")), 3)
        details_root = ElementTree.parse(ROOT / "xml" / "DialogVideoInfo.xml").getroot()
        for control_id in ("8", "11", "10", "6"):
            control = details_root.find(".//control[@id='{}']".format(control_id))
            self.assertIsNotNone(control)
            self.assertIsNotNone(control.find("texturefocus"))

    def test_video_info_is_cinematic_and_preserves_native_actions(self):
        root = ElementTree.parse(ROOT / "xml" / "DialogVideoInfo.xml").getroot()
        dialog = (ROOT / "xml" / "DialogVideoInfo.xml").read_text(encoding="utf-8")
        self.assertIn("FIND IT  /  DETAILS", dialog)
        self.assertIn("CAST &amp; COLLECTION", dialog)
        self.assertIn("findit-poster-mask.png", dialog)
        for control_id in ("8", "11", "10", "6", "50"):
            self.assertIsNotNone(root.find(".//control[@id='{}']".format(control_id)))

    def test_package_has_one_root_and_no_development_files(self):
        with tempfile.TemporaryDirectory() as directory:
            output = build(Path(directory))
            with zipfile.ZipFile(output) as archive:
                names = archive.namelist()
            self.assertIn("skin.findit/addon.xml", names)
            self.assertIn("skin.findit/xml/Home.xml", names)
            self.assertIn("skin.findit/xml/Includes_FindIt.xml", names)
            self.assertIn("skin.findit/media/findit-hero-v2.png", names)
            self.assertIn("skin.findit/media/findit-mark-v2.png", names)
            self.assertIn("skin.findit/media/findit-poster-mask.png", names)
            self.assertIn("skin.findit/media/findit-landscape-mask.png", names)
            self.assertIn("skin.findit/media/Textures.xbt", names)
            self.assertIn("skin.findit/fonts/NotoSans-Regular.ttf", names)
            self.assertIn("skin.findit/fonts/Roboto-Thin.ttf", names)
            self.assertEqual({name.split("/", 1)[0] for name in names}, {PACKAGE_NAME})
            self.assertFalse(any("/tests/" in name or "/tools/" in name or "/.git/" in name for name in names))
            self.assertFalse(any("/docs/screenshots/" in name for name in names))


if __name__ == "__main__":
    unittest.main()
