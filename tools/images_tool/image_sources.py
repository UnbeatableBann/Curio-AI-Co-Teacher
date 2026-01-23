import asyncio
import pickle
import random
import sys
from io import BytesIO
from pathlib import Path
from typing import Any, Dict, List, Union

import aiohttp
import clip
import faiss
import requests
import torch
from PIL import Image
from sentence_transformers import SentenceTransformer

# Add project root to path for imports
project_root = Path(__file__).parent.parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from config.settings import settings

from .image_pipeline.clip_embedder import CLIPEmbedder
from .image_pipeline.faiss_db import FAISSDatabase

# Load Models
sentence_model = SentenceTransformer("all-MiniLM-L6-v2")
device = "cuda" if torch.cuda.is_available() else "cpu"
model, preprocess = clip.load("ViT-B/32", device=device)

faiss_db: FAISSDatabase = FAISSDatabase()
clip_embedder: CLIPEmbedder = CLIPEmbedder()


async def fetch_json(session: aiohttp.ClientSession, url: str, headers=None, params=None):
    async with session.get(url, headers=headers, params=params) as resp:
        if resp.status != 200:
            raise Exception(f"HTTP Error {resp.status} for {url}")
        return await resp.json()


# -------------------------------
# External Sources
# -------------------------------

async def search_google(session: aiohttp.ClientSession, query: str, num: int = 5) -> List[Dict]:
    if not query.strip():
        print("⚠️ Empty query for Google search.")
        return []

    url = "https://www.googleapis.com/customsearch/v1"
    results = []

    try:
        start = random.randint(1, 90)
        params = {
            "q": query,
            "cx": settings.GOOGLE_CX,
            "searchType": "image",
            "key": settings.GOOGLE_SEARCH_API_KEY,
            "num": num,
            "start": start,
            "safe": "off",
        }

        data = await fetch_json(session, url, params=params)
        items = data.get("items", [])
        if not items:
            print("⚠️ No Google results found.")
            return []

        for item in items:
            results.append({
                "title": item.get("title"),
                "url": item.get("link"),
                "thumbnail": item.get("image", {}).get("thumbnailLink"),
                "source": "google",
                "license": "unknown",
            })

        return results
    except Exception as e:
        print(f"Google search failed: {e}")
        return []



async def search_unsplash(session: aiohttp.ClientSession, query: str, num: int = 5) -> List[Dict]:
    if not query.strip():
        print("⚠️ Empty query for Unsplash search.")
        return []

    url = "https://api.unsplash.com/search/photos"
    headers = {"Authorization": f"Client-ID {settings.UNSPLASH_ACCESS_KEY}"}
    params = {"query": query, "per_page": num}

    try:
        data = await fetch_json(session, url, headers=headers, params=params)
        results = [
            {
                "title": item.get("description") or item.get("alt_description"),
                "url": item["urls"]["full"],
                "thumbnail": item["urls"]["thumb"],
                "source": "unsplash",
                "license": "unsplash",
            }
            for item in data.get("results", [])
        ]
        return results
    except Exception as e:
        print(f"Unsplash search failed: {e}")
        return []



async def search_openverse(session: aiohttp.ClientSession, query: str, num: int = 5) -> List[Dict]:
    if not query.strip():
        print("⚠️ Empty query for Openverse search.")
        return []

    url = "https://api.openverse.engineering/v1/images"
    params = {"q": query, "page_size": num}

    try:
        data = await fetch_json(session, url, params=params)
        results = [
            {
                "title": item.get("title"),
                "url": item.get("url"),
                "thumbnail": item.get("thumbnail"),
                "source": "openverse",
                "license": item.get("license"),
            }
            for item in data.get("results", [])
        ]
        return results
    except Exception as e:
        print(f"Openverse search failed: {e}")
        return []


# -------------------------------
# FAISS Search
# -------------------------------
async def search_faiss_by_text(query: str) -> Union[Dict[str, Any], None]:
    if not query.strip():
        return None

    try:
        def _search():
            index = faiss.read_index(r"images_tool\image_pipeline\faiss_database\url_faiss_index.bin")
            with open(r"images_tool\image_pipeline\faiss_database\url_faiss_data.pkl", "rb") as f:
                df = pickle.load(f)

            query_vector = sentence_model.encode([query]).astype("float32")
            distances, best_match_index = index.search(query_vector, 5)
            results = []
            for idx, dist in zip(best_match_index[0], distances[0]):
                results.append({"url": df.iloc[idx]["photo_image_url"], "score": float(dist)})
            return results

        return await asyncio.to_thread(_search)
    except Exception as e:
        print(f"Error in FAISS text search: {e}")
        return None



async def multi_modal_faiss_search(query: Union[str, Any], top_k: int = 5) -> List[Dict[str, Any]]:
    if not query:
        return []

    try:
        query_embedding = await asyncio.to_thread(clip_embedder.embed_captions, [query])
        results = await asyncio.to_thread(faiss_db.search_images, query_embedding, top_k)

        detailed_results = []
        for item_id, distance in results:
            meta = faiss_db.metadata.get(item_id, {})
            detailed_results.append({
                "id": item_id,
                "distance": float(distance),
                **meta,
            })
        return detailed_results
    except Exception as e:
        print(f"Error in multi-modal FAISS search: {e}")
        return []


# -------------------------------
# CLIP Evaluation
# -------------------------------
async def evaluate_images_with_clip(
    query: str, image_urls: list, check: str,threshold: float = 0.28
):
    """
    Evaluate a list of images against a text query using CLIP similarity.
    Filters images below a similarity threshold.
    """
    print(f"\n🧪 Running CLIP evaluation for query: '{query}', {check}")
    print(f"📸 Number of candidate images: {len(image_urls)}")

    text_token = clip.tokenize([query]).to(device)
    with torch.no_grad():
        text_features = model.encode_text(text_token)

    scores = []
    for url in image_urls:
        print(f"   🔗 Processing image: {url}")
        try:
            response = requests.get(url, timeout=5)
            img = Image.open(BytesIO(response.content)).convert("RGB")
            img_tensor = preprocess(img).unsqueeze(0).to(device)
            with torch.no_grad():
                image_features = model.encode_image(img_tensor)
            similarity = torch.cosine_similarity(text_features, image_features).item()
            print(f"      ✅ Similarity score: {similarity:.4f}")
            scores.append((url, similarity))
        except Exception as e:
            print(f"      ❌ Error loading image: {e}")
            continue

    # Sort and filter by threshold
    scores.sort(key=lambda x: x[1], reverse=True)
    passed = [
        {"url": url, "score": score} for url, score in scores if score >= threshold
    ]

    print(f"\n🎯 CLIP evaluation finished. {len(passed)}/{len(scores)} images passed threshold {threshold}.")
    for p in passed[:3]:
        print(f"   ✅ {p['url']} | score={p['score']:.4f}")

    return passed
