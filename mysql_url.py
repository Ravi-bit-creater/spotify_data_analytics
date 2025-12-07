from spotipy.oauth2 import SpotifyClientCredentials
import spotipy
import pandas as pd
import matplotlib.pyplot as plt
import re
import pymysql

# Set up the Client Credentials
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id="35b9d8ab49bd4bcd9a5574fc9d503ddd",
    client_secret="496bbf3c8ea54393a3a46c4b30fd6981"
))

# MySQL database connection
db_config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'vscode',
    'password': 'RaviLeela@2027',
    'database': 'spotify_db'
}

# Connect to the database
connection = pymysql.connect(**db_config)
cursor = connection.cursor()

# Read Track URL from the file
file_path = "track_urls.txt"
with open(file_path, 'r') as file:
    track_urls = file.readlines()

# Process each URL
for track_url in track_urls:
    track_url = track_url.strip()

    try:

        # Extract Track ID
        track_id = re.search(r'track/([a-zA-Z0-9]+)', track_url).group(1)

        # Fetch track details
        track = sp.track(track_id)

        # Extract metadata
        track_data = {
            'Track Name': track['name'],
            'Artist': track['artists'][0]['name'],
            'Album': track['album']['name'],
            'Popularity': track['popularity'],
            'Duration (minutes)': track['duration_ms'] / 60000
        }

        # Insert data into MySQL
        insert_query = """
        INSERT INTO spotify_tracks(track_name, artist, album, popularity, duration_minutes)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(insert_query, (
            track_data['Track Name'],
            track_data['Artist'],
            track_data['Album'],
            track_data['Popularity'],
            track_data['Duration (minutes)']
        ))

        connection.commit()

        print(f"Track '{track_data['Track Name']}' by {track_data['Artist']} inserted into the database.")

    except Exception as e:
        print(f"Error processing URL: {track_url}, Error: {e}")

# Close the connection
cursor.close()
connection.close()

print("All the tracks has been processed and inserted into the database.")