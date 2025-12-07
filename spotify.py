from spotipy.oauth2 import SpotifyClientCredentials
import spotipy
import pandas as pd
import matplotlib.pyplot as plt
import re

# Set up the Client Credentials
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id = "35b9d8ab49bd4bcd9a5574fc9d503ddd",
    client_secret = "496bbf3c8ea54393a3a46c4b30fd6981"
))

# Track URL
track_url = "https://open.spotify.com/track/003vvx7Niy0yvhvHt4a68B"

# Extract track ID directly from URL using regex
track_id = re.search(r'track/([a-zA-z0-9]+)',track_url).group(1)

# Fetch track details
track = sp.track(track_id)
# print(track)

# Extract metadata
track_data = {
    'Tracker Name': track['name'],
    'Artist': track['artists'][0]['name'],
    'Album': track['album']['name'],
    'Popularity': track['popularity'],
    'Duration (minutes)': track['duration_ms'] / 6000
}

# Display Metadata
print(f"\nTrack Name: {track_data['Tracker Name']}")
print(f"\nArtist: {track_data['Artist']}")
print(f"\nAlbum: {track_data['Album']}")
print(f"\nPopularity: {track_data['Popularity']}")
print(f"\nDuration: {track_data['Duration (minutes)']:.2f} minutes")

# Print track data as dataframe using pandas
df = pd.DataFrame([track_data])
print("\nTracker Data as a DataFrame")
print(df)

# Save Metadata to csv
df.to_csv('spotify_tracker_data.csv', index=False)

# Visualize the track data
column = ['Popularity','Duration (minutes)']
data_values = [track_data['Popularity'],track_data['Duration (minutes)']]

plt.figure(figsize=(8,5))
plt.bar(column, data_values, color='skyblue', edgecolor='black')
plt.title(f"Track Metadata for '{track_data['Tracker Name']}'")
plt.ylabel('Values')
plt.show()
