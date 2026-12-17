from ctypes.wintypes import RECTL
from bs4 import BeautifulSoup
import requests
import ytmusicapi
from ytmusicapi import YTMusic, OAuthCredentials

# This tool scrapes the top 100 tracks from a year of the user's choosing and creates a playlist using the spotify API

# This section asks the user to provide a date as input
hot_year = input("This is the hot100 time-machine. What year do you want to visit? "
                 "Type the date in this format: YYYY: ")

billboard_header = {
"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36"
}

def song_year(hot_year):
    URL = "https://www.billboard.com/charts/hot-100/" + hot_year
    response = requests.get(url=URL)
    response.raise_for_status()
    content = response.text
    # 
    soup = BeautifulSoup(content, "html.parser")
    # print(soup.prettify())

    song_tag_list = soup.select(selector=".chart-results-list .o-chart-results-list-row-container .o-chart-results-list-row")
    return song_tag_list


def list_songs(song_tag_list):
    """This function takes a song tag from beautiful soup and returns an itemized list of dictionaries containing the hottest 100 songs of that date, their respective artists"""
    hot_songs = []
    for song in song_tag_list:
        songs = {}
        song_index = song.select_one(selector=".o-chart-results-list__item .a-font-basic").get_text().strip("\n\n\t\n\t\n\t\t\n\t\t\t\t\t")
        artist_list = song.select_one(selector=".o-chart-results-list__item .a-no-trucate").get_text().strip("\n\n\t\n\t\n\t\t\n\t\t\t\t\t")
        song_title = song.select_one(selector=".o-chart-results-list__item #title-of-a-story").get_text().strip("\n\n\t\n\t\n\t\t\n\t\t\t\t\t")
        songs["index"] = song_index
        songs["artist"] = artist_list
        songs["title"] = song_title
        hot_songs.append(songs)
        print(f"The hot 100 songs for {hot_songs}")
    return hot_songs


    

# Authenticate the youtube music api
yt = YTMusic("browser.json")

# get current playlists
playlists = yt.get_library_playlists()

# print(f"found {len(playlists)} playlists in your library")
# print(playlists)
# [print(f"This playlist is titled {playlists[0]["title"]}") for playlist in playlists]

# create new playlist
# for playlist in playlists

# Adds a new playlist to the library
# playlist_titles = [playlist["title"] for playlist in playlists]
# print(playlist_titles)
#
# title = input("what is the title of the new playlist: ")
# if title == "":
#     pass
# elif title not in playlist_titles:
#     yt.create_playlist(title=title, description="billboard hot 100 tracks from specific dates",
#                        privacy_status="PRIVATE")
# else:
#     pass
#
# print(f"The {len(playlists)} playlists in the library are {playlists}")

# yt.create_playlist(title="hot100", description="billboard hot 100 tracks from specific dates", privacy_status="PRIVATE")
# print(f"playlist {playlists[1]["title"]} created")
# print(f"playlist created")