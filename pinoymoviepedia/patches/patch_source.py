#!/usr/bin/env python3
"""Apply the maintained PinoyMoviePedia playback compatibility patch."""
from pathlib import Path

root = Path("src/en/pinoymoviepedia")
kt = root / "src/eu/kanade/tachiyomi/animeextension/en/pinoymoviepedia/PinoyMoviePedia.kt"
gradle = root / "build.gradle"

source = kt.read_text(encoding="utf-8")
old = '''    override fun videoListParse(response: Response): List<Video> {
        val document = response.asJsoup()
        val players = document.select("ul#playeroptionsul li")
        return players.parallelFlatMapBlocking { player ->
            val name = player.selectFirst("span.title")!!.text()
            val url = getPlayerUrl(player)
                ?: return@parallelFlatMapBlocking emptyList<Video>()
            extractVideos(url, name)
        }
    }

    private fun extractVideos(url: String, lang: String): List<Video> {
        return when {
            "dood" in url -> doodExtractor.videosFromUrl(url, lang)
            "mixdrop" in url -> mixDropExtractor.videosFromUrl(url, lang)
            else -> null
        } ?: emptyList()
    }

    private fun getPlayerUrl(player: Element): String? {
        val body = FormBody.Builder()
            .add("action", "doo_player_ajax")
            .add("post", player.attr("data-post"))
            .add("nume", player.attr("data-nume"))
            .add("type", player.attr("data-type"))
            .build()

        return client.newCall(POST("$baseUrl/wp-admin/admin-ajax.php", headers, body))
            .execute().body.string()
            .substringAfter("\\"embed_url\\":\\"")
            .substringBefore("\\",")
            .replace("\\\\", "")
            .takeIf(String::isNotBlank)
    }
'''
new = '''    override fun videoListParse(response: Response): List<Video> {
        val document = response.asJsoup()
        val players = document.select("ul#playeroptionsul li")
        return players.parallelFlatMapBlocking { player ->
            val name = player.selectFirst("span.title")?.text()?.takeIf(String::isNotBlank)
                ?: "Server"
            val nume = player.attr("data-nume")

            // Newer DooPlay pages can render the iframe in the HTML instead of
            // returning it from doo_player_ajax. Prefer the rendered iframe.
            val iframeUrl = document.selectFirst("#source-player-$nume iframe")
                ?.let { iframe -> iframe.absUrl("src").ifBlank { iframe.attr("src") } }
                ?.takeIf(String::isNotBlank)

            val url = iframeUrl ?: getPlayerUrl(player)
            if (url.isNullOrBlank()) {
                emptyList()
            } else {
                extractVideos(url, name)
            }
        }
    }

    private fun extractVideos(url: String, lang: String): List<Video> {
        return when {
            "dood" in url || "playmogo" in url -> doodExtractor.videosFromUrl(url, lang)
            "mixdrop" in url -> mixDropExtractor.videosFromUrl(url, lang)
            else -> emptyList()
        }
    }

    private fun getPlayerUrl(player: Element): String? = runCatching {
        val body = FormBody.Builder()
            .add("action", "doo_player_ajax")
            .add("post", player.attr("data-post"))
            .add("nume", player.attr("data-nume"))
            .add("type", player.attr("data-type"))
            .build()

        client.newCall(POST("$baseUrl/wp-admin/admin-ajax.php", headers, body))
            .execute().use { response ->
                if (!response.isSuccessful) return@use null
                response.body.string()
                    .substringAfter("\\"embed_url\\":\\"")
                    .substringBefore("\\",")
                    .replace("\\\\", "")
                    .takeIf(String::isNotBlank)
            }
    }.getOrNull()
'''
if old not in source:
    raise SystemExit("Expected playback implementation not found; refusing to patch an unexpected upstream revision.")
kt.write_text(source.replace(old, new), encoding="utf-8")

gradle_text = gradle.read_text(encoding="utf-8")
if "overrideVersionCode = 3" in gradle_text:
    gradle.write_text(gradle_text.replace("overrideVersionCode = 3", "overrideVersionCode = 4"), encoding="utf-8")
elif "overrideVersionCode = 4" not in gradle_text:
    raise SystemExit("Unexpected overrideVersionCode; refusing to guess a version bump.")

print("Patched PinoyMoviePedia playback parsing and bumped extension version.")
