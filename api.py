import os
import httpx

TMDB = "https://api.themoviedb.org/3"
TMDB_IMAGE = "https://image.tmdb.org/t/p/"

HEADERS = {
    "Authorization": f"Bearer {os.environ.get('TMDB_API')}",
    "accept": "application/json"
}

# ── helper ────────────────────────────────────────────────
def TMDB_poster_url(poster_path, size="w342"):
    if not poster_path:
        return None
    return f"{TMDB_IMAGE}{size}{poster_path}"


# ── Movies ────────────────────────────────────────────────
def get_genres():
    r = httpx.get(f"{TMDB}/genre/movie/list", headers=HEADERS)
    if r.status_code != 200:
        return {"error": f"Request failed with status {r.status_code}"}
    return r.json()

def TMDB_search(query: str, page: int = 1):
    r = httpx.get(f"{TMDB}/search/movie", headers=HEADERS,
                  params={"query": query, "page": page})
    if r.status_code != 200:
        return {"error": f"Request failed with status {r.status_code}"}
    return r.json()

def TMDB_popular(page: int = 1):
    r = httpx.get(f"{TMDB}/movie/popular", headers=HEADERS,
                  params={"page": page})
    if r.status_code != 200:
        return {"error": f"Request failed with status {r.status_code}"}
    return r.json()

def TMDB_by_id(movie_id):
    r = httpx.get(f"{TMDB}/movie/{movie_id}", headers=HEADERS)
    if r.status_code != 200:
        return {"error": "Movie not found"}
    return r.json()

def TMDB_search_first(title):
    r = httpx.get(f"{TMDB}/search/movie", headers=HEADERS,
                  params={"query": title, "page": 1})
    if r.status_code == 200:
        results = r.json().get("results")
        return results[0] if results else None
    return None


# ── TV Shows (new) ────────────────────────────────────────
def TMDB_tv_popular(page: int = 1):
    """Returns a page of popular TV shows from TMDB."""
    r = httpx.get(f"{TMDB}/tv/popular", headers=HEADERS,
                  params={"page": page})
    if r.status_code != 200:
        return {"error": f"Request failed with status {r.status_code}"}
    return r.json()

def TMDB_tv_search(query: str, page: int = 1):
    """Search TV shows by name."""
    r = httpx.get(f"{TMDB}/search/tv", headers=HEADERS,
                  params={"query": query, "page": page})
    if r.status_code != 200:
        return {"error": f"Request failed with status {r.status_code}"}
    return r.json()

def TMDB_tv_by_id(tv_id):
    """Get full details for a single TV show by its TMDB id."""
    r = httpx.get(f"{TMDB}/tv/{tv_id}", headers=HEADERS)
    if r.status_code != 200:
        return {"error": "TV show not found"}
    return r.json()
