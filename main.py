#!/usr/bin/env python3
"""
Tech Trend Aggregator
최신 기술 트렌드를 여러 소스에서 수집하고 분석하는 도구
"""

import click
import json
import os
from colorama import init, Fore, Style

from aggregators import HackerNewsAggregator, GitHubTrendingAggregator, RedditAggregator
from utils import DataManager, ReportGenerator

# Colorama 초기화
init(autoreset=True)

CONFIG_FILE = 'config.json'


def load_config():
    """설정 파일을 로드합니다."""
    if not os.path.exists(CONFIG_FILE):
        click.echo(f"{Fore.RED}설정 파일을 찾을 수 없습니다: {CONFIG_FILE}")
        return None

    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


@click.group()
@click.version_option(version='1.0.0')
def cli():
    """기술 트렌드 애그리게이터 - 최신 기술 정보를 수집하고 분석합니다."""
    pass


@cli.command()
@click.option('--save-json/--no-save-json', default=True, help='JSON 파일로 저장')
@click.option('--save-markdown/--no-save-markdown', default=True, help='Markdown 리포트 생성')
@click.option('--max-items', default=10, help='각 소스에서 가져올 최대 항목 수')
def collect(save_json, save_markdown, max_items):
    """모든 소스에서 최신 기술 트렌드를 수집합니다."""
    click.echo(f"{Fore.CYAN}{'='*60}")
    click.echo(f"{Fore.CYAN}기술 트렌드 수집 시작...")
    click.echo(f"{Fore.CYAN}{'='*60}\n")

    config = load_config()
    if not config:
        return

    # 데이터 수집
    all_data = {
        'hacker_news': [],
        'github_trending': [],
        'reddit': []
    }

    # Hacker News
    if config['sources']['hacker_news']['enabled']:
        click.echo(f"{Fore.YELLOW}[1/3] Hacker News 수집 중...")
        hn_aggregator = HackerNewsAggregator(max_items=max_items)
        all_data['hacker_news'] = hn_aggregator.fetch_stories()
        click.echo(f"{Fore.GREEN}✓ {len(all_data['hacker_news'])}개 항목 수집 완료\n")

    # GitHub Trending
    if config['sources']['github_trending']['enabled']:
        click.echo(f"{Fore.YELLOW}[2/3] GitHub Trending 수집 중...")
        gh_aggregator = GitHubTrendingAggregator(max_items=max_items)
        all_data['github_trending'] = gh_aggregator.fetch_repositories()
        click.echo(f"{Fore.GREEN}✓ {len(all_data['github_trending'])}개 항목 수집 완료\n")

    # Reddit
    if config['sources']['reddit']['enabled']:
        click.echo(f"{Fore.YELLOW}[3/3] Reddit 수집 중...")
        reddit_aggregator = RedditAggregator(
            subreddits=config['sources']['reddit']['subreddits'],
            max_items=max_items
        )
        all_data['reddit'] = reddit_aggregator.fetch_posts()
        click.echo(f"{Fore.GREEN}✓ {len(all_data['reddit'])}개 항목 수집 완료\n")

    # 데이터 처리
    data_manager = DataManager(config['output']['directory'])
    aggregated_data = data_manager.aggregate_data(
        all_data['hacker_news'],
        all_data['github_trending'],
        all_data['reddit']
    )

    # 저장
    saved_files = []

    if save_json:
        json_path = data_manager.save_json(aggregated_data)
        saved_files.append(json_path)
        click.echo(f"{Fore.GREEN}✓ JSON 저장 완료: {json_path}")

    if save_markdown:
        report_gen = ReportGenerator(config['output']['directory'])
        md_path = report_gen.generate_markdown_report(aggregated_data)
        saved_files.append(md_path)
        click.echo(f"{Fore.GREEN}✓ Markdown 리포트 생성 완료: {md_path}")

    # 요약 출력
    report_gen = ReportGenerator()
    report_gen.print_summary(aggregated_data)


@cli.command()
def list():
    """저장된 데이터 파일 목록을 표시합니다."""
    config = load_config()
    if not config:
        return

    data_manager = DataManager(config['output']['directory'])
    files = data_manager.list_saved_data()

    if not files:
        click.echo(f"{Fore.YELLOW}저장된 데이터 파일이 없습니다.")
        return

    click.echo(f"\n{Fore.CYAN}저장된 데이터 파일 목록:\n")
    for i, file in enumerate(files, 1):
        click.echo(f"{i}. {file}")


@cli.command()
@click.option('--hn/--no-hn', default=True, help='Hacker News 활성화/비활성화')
@click.option('--github/--no-github', default=True, help='GitHub Trending 활성화/비활성화')
@click.option('--reddit/--no-reddit', default=True, help='Reddit 활성화/비활성화')
def config(hn, github, reddit):
    """설정을 확인하거나 수정합니다."""
    current_config = load_config()
    if not current_config:
        return

    click.echo(f"\n{Fore.CYAN}현재 설정:\n")
    click.echo(f"Hacker News: {Fore.GREEN if hn else Fore.RED}{'활성화' if hn else '비활성화'}")
    click.echo(f"GitHub Trending: {Fore.GREEN if github else Fore.RED}{'활성화' if github else '비활성화'}")
    click.echo(f"Reddit: {Fore.GREEN if reddit else Fore.RED}{'활성화' if reddit else '비활성화'}")

    # 설정 업데이트
    current_config['sources']['hacker_news']['enabled'] = hn
    current_config['sources']['github_trending']['enabled'] = github
    current_config['sources']['reddit']['enabled'] = reddit

    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(current_config, f, ensure_ascii=False, indent=2)

    click.echo(f"\n{Fore.GREEN}✓ 설정이 업데이트되었습니다.")


@cli.command()
def info():
    """프로그램 정보를 표시합니다."""
    click.echo(f"\n{Fore.CYAN}{'='*60}")
    click.echo(f"{Fore.CYAN}Tech Trend Aggregator v1.0.0")
    click.echo(f"{Fore.CYAN}{'='*60}\n")
    click.echo("최신 기술 트렌드를 다양한 소스에서 수집하고 분석하는 도구입니다.\n")
    click.echo(f"{Fore.YELLOW}지원하는 소스:")
    click.echo("  • Hacker News - 기술 뉴스 및 토론")
    click.echo("  • GitHub Trending - 인기 있는 오픈소스 프로젝트")
    click.echo("  • Reddit - 프로그래밍 및 기술 커뮤니티\n")
    click.echo(f"{Fore.YELLOW}사용 가능한 명령:")
    click.echo("  • collect - 데이터 수집")
    click.echo("  • list - 저장된 파일 목록")
    click.echo("  • config - 설정 관리")
    click.echo("  • info - 프로그램 정보\n")


if __name__ == '__main__':
    cli()
