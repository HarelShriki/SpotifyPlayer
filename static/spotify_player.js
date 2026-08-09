// static/spotify_player.js
let browserPlayer;

function initializeSpotifyPlayer(accessToken) {
    if (!accessToken || window.Spotify) return; // מונע טעינה כפולה

    const script = document.createElement('script');
    script.id = 'spotify-sdk';
    script.src = "https://sdk.scdn.co/spotify-player.js";
    script.async = true;
    document.head.appendChild(script);

    window.onSpotifyWebPlaybackSDKReady = () => {
        browserPlayer = new Spotify.Player({
            name: 'My Web Player',
            getOAuthToken: cb => { cb(accessToken); },
            volume: 0.5
        });

        browserPlayer.addListener('ready', ({ device_id }) => {
            console.log('Browser Player Ready! ID:', device_id);

        });

        browserPlayer.connect();
    };
}