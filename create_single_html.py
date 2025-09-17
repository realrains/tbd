#!/usr/bin/env python3
import os
import re
from bs4 import BeautifulSoup
from pathlib import Path

def create_single_html():
    public_dir = Path("public")

    # Read main index.html as base
    main_html_path = public_dir / "index.html"
    with open(main_html_path, 'r', encoding='utf-8') as f:
        main_content = f.read()

    soup = BeautifulSoup(main_content, 'html.parser')

    # Find the main content area
    main_article = soup.find('article', class_='article')
    if not main_article:
        main_article = soup.find('main')

    # Create a new container for all content
    all_content = soup.new_tag('div', **{'class': 'all-content'})

    # Add main page content first
    wrapper = main_article.find('div', class_='wrapper')
    if wrapper:
        main_content_div = soup.new_tag('section', id='main-content')
        main_content_div.append(wrapper.extract())
        all_content.append(main_content_div)

    # Process all other pages
    page_dirs = [
        "5-min-overview", "context", "deciding-factors", "vcs-features",
        "vcs-choices", "feature-flags", "branch-by-abstraction",
        "branch-for-release", "release-from-trunk", "styles",
        "continuous-integration", "committing-straight-to-the-trunk",
        "short-lived-feature-branches", "continuous-review",
        "continuous-delivery", "concurrent-development-of-consecutive-releases",
        "strangulation", "observed-habits", "youre-doing-it-wrong",
        "alternative-branching-models", "monorepos",
        "expanding-contracting-monorepos", "game-changers",
        "publications", "book", "key", "contributions"
    ]

    for page_dir in page_dirs:
        page_path = public_dir / page_dir / "index.html"
        if page_path.exists():
            with open(page_path, 'r', encoding='utf-8') as f:
                page_content = f.read()

            page_soup = BeautifulSoup(page_content, 'html.parser')
            page_article = page_soup.find('article', class_='article')

            if page_article:
                page_wrapper = page_article.find('div', class_='wrapper')
                if page_wrapper:
                    # Create section for this page
                    section = soup.new_tag('section', id=page_dir.replace('/', '-'))
                    section.append(page_wrapper.extract())
                    all_content.append(section)

    # Replace the original wrapper with all content
    if main_article:
        main_article.clear()
        main_article.append(all_content)

    # Make all links relative/internal
    for link in soup.find_all('a', href=True):
        href = link['href']
        if href.startswith('/') and not href.startswith('//'):
            # Convert internal links to anchors
            section_id = href.strip('/').replace('/', '-')
            if section_id:
                link['href'] = f'#{section_id}'
            else:
                link['href'] = '#main-content'

    # Add table of contents
    toc = soup.new_tag('nav', id='table-of-contents')
    toc_title = soup.new_tag('h2')
    toc_title.string = '목차 (Table of Contents)'
    toc.append(toc_title)

    toc_list = soup.new_tag('ul')

    # Add TOC entries
    toc_entries = [
        ("main-content", "소개"),
        ("5-min-overview", "5분 개요"),
        ("context", "배경"),
        ("deciding-factors", "결정 요인"),
        ("vcs-features", "버전 제어 시스템 기능"),
        ("vcs-choices", "버전 제어 시스템 선택"),
        ("feature-flags", "기능 플래그"),
        ("branch-by-abstraction", "추상화를 통한 브랜치"),
        ("branch-for-release", "릴리스를 위한 브랜치"),
        ("release-from-trunk", "트럽크에서 릴리스"),
        ("styles", "스타일과 트레이드오프"),
        ("continuous-integration", "지속적 통합 (CI)"),
        ("committing-straight-to-the-trunk", "트럽크에 직접 커밋"),
        ("short-lived-feature-branches", "단기 기능 브랜치"),
        ("continuous-review", "지속적 코드 리뷰"),
        ("continuous-delivery", "지속적 전달 (CD)"),
        ("concurrent-development-of-consecutive-releases", "연속 릴리스의 동시 개발"),
        ("strangulation", "애플리케이션 스트랭글레이션"),
        ("observed-habits", "관찰된 습관"),
        ("youre-doing-it-wrong", "잘못 하고 계십니다"),
        ("alternative-branching-models", "대안 브랜치 모델"),
        ("monorepos", "모노레포"),
        ("expanding-contracting-monorepos", "확장 축소 모노레포"),
        ("game-changers", "게임 체인저"),
        ("publications", "출판물"),
        ("book", "이 주제에 대한 책"),
        ("key", "브랜치 다이어그램 범례"),
        ("contributions", "기여")
    ]

    for section_id, title in toc_entries:
        li = soup.new_tag('li')
        a = soup.new_tag('a', href=f'#{section_id}')
        a.string = title
        li.append(a)
        toc_list.append(li)

    toc.append(toc_list)

    # Insert TOC at the beginning of content
    all_content.insert(0, toc)

    # Add some CSS for better styling
    style_tag = soup.new_tag('style')
    style_tag.string = """
    #table-of-contents {
        background: #f5f5f5;
        padding: 20px;
        margin: 20px 0;
        border-radius: 5px;
    }
    #table-of-contents ul {
        list-style-type: none;
        padding-left: 0;
    }
    #table-of-contents li {
        margin: 5px 0;
    }
    #table-of-contents a {
        text-decoration: none;
        color: #337ab7;
    }
    #table-of-contents a:hover {
        text-decoration: underline;
    }
    section {
        margin: 40px 0;
        padding: 20px 0;
        border-bottom: 1px solid #eee;
    }
    section:last-child {
        border-bottom: none;
    }
    """
    soup.head.append(style_tag)

    # Write the combined HTML file
    with open('combined_site.html', 'w', encoding='utf-8') as f:
        f.write(str(soup))

    print("Combined HTML file created: combined_site.html")

if __name__ == "__main__":
    create_single_html()