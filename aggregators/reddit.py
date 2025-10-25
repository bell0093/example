import requests
from typing import List, Dict


class RedditAggregator:
    """Reddit에서 기술 관련 인기 포스트를 수집합니다."""

    def __init__(self, subreddits: List[str] = None, max_items: int = 10):
        self.subreddits = subreddits or ['programming', 'technology', 'webdev']
        self.max_items = max_items
        self.base_url = "https://www.reddit.com"

    def fetch_posts(self) -> List[Dict]:
        """각 subreddit에서 인기 포스트를 가져옵니다."""
        all_posts = []

        for subreddit in self.subreddits:
            posts = self._fetch_subreddit_posts(subreddit)
            all_posts.extend(posts)

        # 점수순으로 정렬하고 상위 max_items만 반환
        all_posts.sort(key=lambda x: x['score'], reverse=True)
        return all_posts[:self.max_items]

    def _fetch_subreddit_posts(self, subreddit: str) -> List[Dict]:
        """특정 subreddit의 인기 포스트를 가져옵니다."""
        try:
            url = f"{self.base_url}/r/{subreddit}/hot.json"
            headers = {
                'User-Agent': 'TechTrendAggregator/1.0'
            }

            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            data = response.json()

            posts = []
            for child in data['data']['children'][:5]:  # 각 subreddit에서 5개씩
                post = child['data']
                posts.append({
                    'title': post.get('title', ''),
                    'url': post.get('url', ''),
                    'subreddit': f"r/{subreddit}",
                    'score': post.get('score', 0),
                    'author': post.get('author', 'Unknown'),
                    'comments': post.get('num_comments', 0),
                    'created': post.get('created_utc', 0),
                    'source': 'Reddit'
                })

            return posts
        except Exception as e:
            print(f"Reddit r/{subreddit} 데이터 수집 실패: {e}")
            return []
