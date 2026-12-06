/* Where the app finds its server. The web version is served next to the API; the Android and Windows apps call the Vercel project directly. */
window.IG_API = window.IG_API || (/^localhost|^127\./.test(location.hostname) ? "/api" : null) || (/^https?:$/.test(location.protocol) && !/appassets\.androidplatform\.net|ooz\.local/.test(location.host) ? '/api' : 'https://ooz-ig-server.vercel.app/api');
