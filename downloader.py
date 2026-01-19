import instaloader
import json
import os

class InstaDownloader:
    def __init__(self, download_dir="downloads"):
        self.L = instaloader.Instaloader(
            dirname_pattern=download_dir,
            download_geotags=False,
            download_comments=False,
            save_metadata=False
        )
        self.download_dir = download_dir

    def get_post_data(self, url: str):
        try:
            shortcode = url.split("/")[-2]
            post = instaloader.Post.from_shortcode(self.L.context, shortcode)
            self.L.download_post(post, target=self.download_dir)
            self._save_json_metadata(post)
            return True
        except Exception as e:
            return str(e)

    def _save_json_metadata(self, post):
        metadata = {
            "shortcode": post.shortcode,
            "owner": post.owner_username,
            "caption": post.caption,
            "likes": post.likes,
            "comments_count": post.comments,
            "date_utc": post.date_utc.isoformat(),
            "is_video": post.is_video,
            "display_url": post.url
        }
        file_path = os.path.join(self.download_dir, f"{post.shortcode}.json")
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(metadata, f, ensure_ascii=False, indent=4)
