#!/usr/bin/env python3
"""Minimal zero-dependency CLI to build advanced search queries for AI & SEO monitoring."""

import argparse


def build_search_query(
    topic: str = "",
    exact_phrases: list[str] | None = None,
    any_terms: list[str] | None = None,
    exclude_terms: list[str] | None = None,
    site: str = "",
    inurl: str = "",
    intitle: str = "",
    filetype: str = "",
    after: str = "",
) -> str:
    parts: list[str] = []

    if topic.strip():
        parts.append(topic.strip())

    for phrase in exact_phrases or []:
        cleaned = phrase.strip().strip('"')
        if cleaned:
            parts.append(f'"{cleaned}"')

    cleaned_any = [t.strip() for t in (any_terms or []) if t.strip()]
    if len(cleaned_any) == 1:
        parts.append(cleaned_any[0])
    elif len(cleaned_any) > 1:
        parts.append("(" + " OR ".join(cleaned_any) + ")")

    if site.strip():
        parts.append(f"site:{site.strip()}")
    if inurl.strip():
        parts.append(f"inurl:{inurl.strip()}")
    if intitle.strip():
        cleaned_title = intitle.strip()
        if " " in cleaned_title:
            parts.append(f'intitle:"{cleaned_title}"')
        else:
            parts.append(f"intitle:{cleaned_title}")
    if filetype.strip():
        parts.append(f"filetype:{filetype.strip().lstrip('.')}")
    if after.strip():
        parts.append(f"after:{after.strip()}")

    for term in exclude_terms or []:
        cleaned = term.strip().lstrip("-")
        if cleaned:
            if " " in cleaned:
                parts.append(f'-"{cleaned}"')
            else:
                parts.append(f"-{cleaned}")

    return " ".join(parts)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate advanced search queries for AI & SEO intelligence."
    )
    parser.add_argument("--topic", default="", help="Core topic or keywords")
    parser.add_argument("--exact", action="append", default=[], help="Exact match phrase (repeatable)")
    parser.add_argument("--any", dest="any_terms", action="append", default=[], help="OR group term (repeatable)")
    parser.add_argument("--exclude", action="append", default=[], help="Term to exclude (repeatable)")
    parser.add_argument("--site", default="", help="Restrict to domain (e.g., github.com)")
    parser.add_argument("--inurl", default="", help="Keyword required in URL")
    parser.add_argument("--intitle", default="", help="Keyword required in page title")
    parser.add_argument("--filetype", default="", help="File extension filter (e.g., pdf, md)")
    parser.add_argument("--after", default="", help="Date filter YYYY-MM-DD")
    args = parser.parse_args()

    query = build_search_query(
        topic=args.topic,
        exact_phrases=args.exact,
        any_terms=args.any_terms,
        exclude_terms=args.exclude,
        site=args.site,
        inurl=args.inurl,
        intitle=args.intitle,
        filetype=args.filetype,
        after=args.after,
    )

    if query:
        print(query)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
