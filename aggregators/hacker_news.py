import requests
from datetime import datetime
from typing import List, Dict


class HackerNewsAggregator:
    """Hacker News에서 최신 기술 뉴스를 수집합니다."""

    def __init__(self, api_url: str = "https://hacker-news.firebaseio.com/v0", max_items: int = 10):
        self.api_url = api_url
        self.max_items = max_items

    def fetch_stories(self) -> List[Dict]:
        """상위 스토리를 가져옵니다."""
        try:
            # Top stories 가져오기
            response = requests.get(f"{self.api_url}/topstories.json", timeout=10)
            response.raise_for_status()
            story_ids = response.json()[:self.max_items]

            stories = []
            for story_id in story_ids:
                story = self._fetch_story_details(story_id)
                if story:
                    stories.append(story)

            return stories
        except Exception as e:
            print(f"Hacker News 데이터 수집 실패: {e}")
            return []

    def _fetch_story_details(self, story_id: int) -> Dict:
        """개별 스토리의 세부 정보를 가져옵니다."""
        try:
            response = requests.get(f"{self.api_url}/item/{story_id}.json", timeout=10)
            response.raise_for_status()
            data = response.json()

            return {
                'title': data.get('title', ''),
                'url': data.get('url', f"https://news.ycombinator.com/item?id={story_id}"),
                'score': data.get('score', 0),
                'by': data.get('by', 'Unknown'),
                'time': datetime.fromtimestamp(data.get('time', 0)).strftime('%Y-%m-%d %H:%M:%S'),
                'comments': data.get('descendants', 0),
                'source': 'Hacker News'
            }
        except Exception as e:
            print(f"스토리 {story_id} 가져오기 실패: {e}")
            return None
