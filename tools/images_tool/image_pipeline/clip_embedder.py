import clip
import requests
from PIL import Image
from io import BytesIO
from typing import List, Tuple, Dict, Optional
import torch
import os
import shutil


class CLIPEmbedder:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        try:
            self.model, self.preprocess = clip.load("ViT-B/32", device=self.device)
        except RuntimeError as e:
            if "checksum" in str(e).lower():
                # Clear corrupted cache and retry
                cache_dir = os.path.expanduser("~/.cache/clip")
                if os.path.exists(cache_dir):
                    print(f"[WARNING] CLIP model cache corrupted. Clearing cache at {cache_dir}...")
                    try:
                        shutil.rmtree(cache_dir)
                        print("[INFO] Cache cleared. Re-downloading model...")
                    except Exception as cleanup_error:
                        print(f"[ERROR] Failed to clear cache: {cleanup_error}")
                # Retry loading after clearing cache
                self.model, self.preprocess = clip.load("ViT-B/32", device=self.device)
            else:
                raise
        self.model.eval()

    def _load_image_from_url(self, url: str) -> Optional[Image.Image]:
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return Image.open(BytesIO(response.content)).convert("RGB")
        except Exception as e:
            print(f"[ERROR] Failed to load image from {url}: {e}")
            return None

    def _load_images_from_urls(self, urls: List[str]) -> List[Optional[Image.Image]]:
        return [self._load_image_from_url(url) for url in urls]

    @staticmethod
    def _normalize(x: torch.Tensor) -> torch.Tensor:
        return x / (x.norm(dim=-1, keepdim=True) + 1e-8)

    def embed_images(self, images: List[Image.Image]) -> torch.Tensor:
        processed = torch.stack([self.preprocess(img) for img in images]).to(
            self.device
        )
        with torch.no_grad():
            feats = self.model.encode_image(processed)
        return self._normalize(feats)

    def embed_captions(self, captions: List[str]) -> torch.Tensor:
        tokens = clip.tokenize(captions).to(self.device)
        with torch.no_grad():
            feats = self.model.encode_text(tokens)
        return self._normalize(feats)

    def embed(
        self, captions_with_urls: Dict[str, str]
    ) -> Tuple[Optional[torch.Tensor], Optional[torch.Tensor], List[str], List[str]]:
        image_urls = list(captions_with_urls.keys())
        captions = list(captions_with_urls.values())
        images = self._load_images_from_urls(image_urls)

        valid_pairs = [
            (img, cap, url)
            for img, cap, url in zip(images, captions, image_urls)
            if img is not None
        ]
        if not valid_pairs:
            print("[ERROR] No valid images for embedding.")
            return None, None, [], []

        images_filtered, captions_filtered, urls_filtered = zip(*valid_pairs)

        image_embeddings = self.embed_images(list(images_filtered))
        caption_embeddings = self.embed_captions(list(captions_filtered))

        return (
            image_embeddings,
            caption_embeddings,
            list(urls_filtered),
            list(captions_filtered),
        )


embedder = CLIPEmbedder()
