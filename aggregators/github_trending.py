import requests
from bs4 import BeautifulSoup
from typing import List, Dict


class GitHubTrendingAggregator:
    """GitHub Trending 저장소를 수집합니다."""

    def __init__(self, base_url: str = "https://github.com/trending", max_items: int = 10):
        self.base_url = base_url
        self.max_items = max_items

    def fetch_repositories(self, language: str = "", time_range: str = "daily") -> List[Dict]:
        """트렌딩 저장소를 가져옵니다.

        Args:
            language: 프로그래밍 언어 (예: python, javascript)
            time_range: daily, weekly, monthly
        """
        try:
            url = f"{self.base_url}/{language}?since={time_range}"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }

            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, 'html.parser')
            repos = []

            # GitHub trending 페이지 파싱
            articles = soup.find_all('article', class_='Box-row')[:self.max_items]

            for article in articles:
                repo_info = self._parse_repository(article)
                if repo_info:
                    repos.append(repo_info)

            return repos
        except Exception as e:
            print(f"GitHub Trending 데이터 수집 실패: {e}")
            return []

    def _parse_repository(self, article) -> Dict:
        """저장소 정보를 파싱합니다."""
        try:
            # 저장소 이름
            h2 = article.find('h2', class_='h3')
            if not h2:
                return None

            repo_link = h2.find('a')
            repo_name = repo_link.get('href').strip('/') if repo_link else ''

            # 설명
            description_elem = article.find('p', class_='col-9')
            description = description_elem.text.strip() if description_elem else ''

            # 언어
            language_elem = article.find('span', {'itemprop': 'programmingLanguage'})
            language = language_elem.text.strip() if language_elem else 'Unknown'

            # Stars
            stars_elem = article.find('svg', class_='octicon-star')
            stars = '0'
            if stars_elem and stars_elem.parent:
                stars = stars_elem.parent.text.strip()

            # Forks
            forks_elem = article.find('svg', class_='octicon-repo-forked')
            forks = '0'
            if forks_elem and forks_elem.parent:
                forks = forks_elem.parent.text.strip()

            return {
                'name': repo_name,
                'url': f"https://github.com/{repo_name}",
                'description': description,
                'language': language,
                'stars': stars,
                'forks': forks,
                'source': 'GitHub Trending'
            }
        except Exception as e:
            print(f"저장소 파싱 실패: {e}")
            return None
