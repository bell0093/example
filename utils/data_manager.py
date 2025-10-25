import json
import os
from datetime import datetime
from typing import Dict, List


class DataManager:
    """데이터 저장 및 관리를 담당합니다."""

    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        self._ensure_data_directory()

    def _ensure_data_directory(self):
        """데이터 디렉토리가 존재하는지 확인하고 생성합니다."""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)

    def save_json(self, data: Dict, filename: str = None) -> str:
        """데이터를 JSON 파일로 저장합니다."""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"tech_trends_{timestamp}.json"

        filepath = os.path.join(self.data_dir, filename)

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        return filepath

    def load_json(self, filename: str) -> Dict:
        """JSON 파일에서 데이터를 로드합니다."""
        filepath = os.path.join(self.data_dir, filename)

        if not os.path.exists(filepath):
            raise FileNotFoundError(f"파일을 찾을 수 없습니다: {filepath}")

        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)

    def list_saved_data(self) -> List[str]:
        """저장된 데이터 파일 목록을 반환합니다."""
        if not os.path.exists(self.data_dir):
            return []

        files = [f for f in os.listdir(self.data_dir) if f.endswith('.json')]
        return sorted(files, reverse=True)

    def aggregate_data(self, hacker_news: List[Dict], github: List[Dict], reddit: List[Dict]) -> Dict:
        """모든 소스의 데이터를 하나로 통합합니다."""
        return {
            'timestamp': datetime.now().isoformat(),
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'sources': {
                'hacker_news': {
                    'count': len(hacker_news),
                    'items': hacker_news
                },
                'github_trending': {
                    'count': len(github),
                    'items': github
                },
                'reddit': {
                    'count': len(reddit),
                    'items': reddit
                }
            },
            'total_items': len(hacker_news) + len(github) + len(reddit)
        }
