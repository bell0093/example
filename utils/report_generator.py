import os
from datetime import datetime
from typing import Dict, List
from tabulate import tabulate


class ReportGenerator:
    """Markdown 리포트를 생성합니다."""

    def __init__(self, output_dir: str = "data"):
        self.output_dir = output_dir

    def generate_markdown_report(self, data: Dict, filename: str = None) -> str:
        """통합된 데이터에서 Markdown 리포트를 생성합니다."""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"tech_trends_{timestamp}.md"

        filepath = os.path.join(self.output_dir, filename)

        with open(filepath, 'w', encoding='utf-8') as f:
            # 헤더
            f.write(f"# 기술 트렌드 리포트\n\n")
            f.write(f"**생성 날짜:** {data.get('date', 'N/A')}\n\n")
            f.write(f"**총 항목 수:** {data.get('total_items', 0)}\n\n")
            f.write("---\n\n")

            # Hacker News 섹션
            self._write_hacker_news_section(f, data['sources']['hacker_news'])

            # GitHub Trending 섹션
            self._write_github_section(f, data['sources']['github_trending'])

            # Reddit 섹션
            self._write_reddit_section(f, data['sources']['reddit'])

            # 푸터
            f.write("\n---\n\n")
            f.write("*이 리포트는 Tech Trend Aggregator에 의해 자동 생성되었습니다.*\n")

        return filepath

    def _write_hacker_news_section(self, f, hn_data: Dict):
        """Hacker News 섹션을 작성합니다."""
        f.write(f"## Hacker News Top Stories ({hn_data['count']}개)\n\n")

        if not hn_data['items']:
            f.write("*데이터가 없습니다.*\n\n")
            return

        for i, item in enumerate(hn_data['items'], 1):
            f.write(f"### {i}. {item['title']}\n\n")
            f.write(f"- **링크:** [{item['url']}]({item['url']})\n")
            f.write(f"- **점수:** {item['score']} points\n")
            f.write(f"- **작성자:** {item['by']}\n")
            f.write(f"- **댓글:** {item['comments']}개\n")
            f.write(f"- **시간:** {item['time']}\n\n")

    def _write_github_section(self, f, gh_data: Dict):
        """GitHub Trending 섹션을 작성합니다."""
        f.write(f"## GitHub Trending Repositories ({gh_data['count']}개)\n\n")

        if not gh_data['items']:
            f.write("*데이터가 없습니다.*\n\n")
            return

        for i, item in enumerate(gh_data['items'], 1):
            f.write(f"### {i}. {item['name']}\n\n")
            f.write(f"- **링크:** [{item['url']}]({item['url']})\n")
            f.write(f"- **설명:** {item['description']}\n")
            f.write(f"- **언어:** {item['language']}\n")
            f.write(f"- **Stars:** {item['stars']}\n")
            f.write(f"- **Forks:** {item['forks']}\n\n")

    def _write_reddit_section(self, f, reddit_data: Dict):
        """Reddit 섹션을 작성합니다."""
        f.write(f"## Reddit Hot Posts ({reddit_data['count']}개)\n\n")

        if not reddit_data['items']:
            f.write("*데이터가 없습니다.*\n\n")
            return

        for i, item in enumerate(reddit_data['items'], 1):
            f.write(f"### {i}. {item['title']}\n\n")
            f.write(f"- **Subreddit:** {item['subreddit']}\n")
            f.write(f"- **링크:** [{item['url']}]({item['url']})\n")
            f.write(f"- **점수:** {item['score']} points\n")
            f.write(f"- **작성자:** {item['author']}\n")
            f.write(f"- **댓글:** {item['comments']}개\n\n")

    def print_summary(self, data: Dict):
        """터미널에 요약 정보를 출력합니다."""
        print("\n" + "="*60)
        print(f"기술 트렌드 수집 완료 - {data.get('date', 'N/A')}")
        print("="*60 + "\n")

        # 소스별 통계
        sources = data.get('sources', {})
        table_data = []

        for source_name, source_data in sources.items():
            display_name = {
                'hacker_news': 'Hacker News',
                'github_trending': 'GitHub Trending',
                'reddit': 'Reddit'
            }.get(source_name, source_name)

            table_data.append([display_name, source_data.get('count', 0)])

        print(tabulate(table_data, headers=['소스', '항목 수'], tablefmt='grid'))
        print(f"\n총 {data.get('total_items', 0)}개의 항목이 수집되었습니다.\n")
