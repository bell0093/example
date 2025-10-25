# Tech Trend Aggregator

최신 기술 트렌드와 아이디어를 여러 개발 사이트와 엔지니어링 커뮤니티에서 자동으로 수집하고 정리하는 Python CLI 도구입니다.

## 주요 기능

- **다양한 소스 지원**: Hacker News, GitHub Trending, Reddit에서 정보 수집
- **자동화된 데이터 수집**: 최신 기술 뉴스, 트렌딩 프로젝트, 인기 포스트를 한 번에 수집
- **다중 출력 형식**: JSON 데이터 및 Markdown 리포트 생성
- **사용하기 쉬운 CLI**: 직관적인 명령어 인터페이스
- **설정 가능**: 각 소스를 개별적으로 활성화/비활성화 가능

## 설치

1. 저장소 클론:
```bash
git clone <repository-url>
cd example
```

2. 가상 환경 생성 (권장):
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 또는
venv\Scripts\activate  # Windows
```

3. 의존성 설치:
```bash
pip install -r requirements.txt
```

## 사용법

### 기본 사용

모든 소스에서 데이터 수집:
```bash
python main.py collect
```

### 명령어

**데이터 수집**:
```bash
python main.py collect [옵션]

옵션:
  --save-json / --no-save-json      JSON 파일로 저장 (기본: 활성화)
  --save-markdown / --no-save-markdown  Markdown 리포트 생성 (기본: 활성화)
  --max-items INTEGER               각 소스에서 가져올 최대 항목 수 (기본: 10)
```

**저장된 파일 목록 보기**:
```bash
python main.py list
```

**설정 관리**:
```bash
python main.py config [옵션]

옵션:
  --hn / --no-hn          Hacker News 활성화/비활성화
  --github / --no-github  GitHub Trending 활성화/비활성화
  --reddit / --no-reddit  Reddit 활성화/비활성화
```

**프로그램 정보**:
```bash
python main.py info
```

**도움말**:
```bash
python main.py --help
```

## 프로젝트 구조

```
example/
├── main.py                 # CLI 진입점
├── config.json             # 설정 파일
├── requirements.txt        # Python 의존성
├── aggregators/            # 데이터 수집 모듈
│   ├── hacker_news.py     # Hacker News 수집기
│   ├── github_trending.py # GitHub Trending 수집기
│   └── reddit.py          # Reddit 수집기
├── utils/                  # 유틸리티 모듈
│   ├── data_manager.py    # 데이터 저장 및 관리
│   └── report_generator.py # 리포트 생성
└── data/                   # 수집된 데이터 저장 디렉토리
```

## 설정

`config.json` 파일에서 각 소스의 설정을 변경할 수 있습니다:

```json
{
  "sources": {
    "hacker_news": {
      "enabled": true,
      "max_items": 10
    },
    "github_trending": {
      "enabled": true,
      "max_items": 10
    },
    "reddit": {
      "enabled": true,
      "subreddits": ["programming", "technology", "webdev"],
      "max_items": 10
    }
  },
  "output": {
    "format": "markdown",
    "directory": "data"
  }
}
```

## 출력 예시

수집된 데이터는 `data/` 디렉토리에 저장됩니다:
- JSON 형식: `tech_trends_20240101_120000.json`
- Markdown 리포트: `tech_trends_20240101_120000.md`

Markdown 리포트에는 다음이 포함됩니다:
- Hacker News 상위 스토리
- GitHub Trending 저장소
- Reddit 인기 포스트

## 요구사항

- Python 3.7+
- 인터넷 연결

## 라이선스

MIT License

## 기여

이슈 제출 및 풀 리퀘스트를 환영합니다!
